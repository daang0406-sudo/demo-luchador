# -*- coding: utf-8 -*-
"""Atribución empresarial por archivo de origen con nombres exclusivamente ficticios."""
from datetime import date
from pathlib import Path
import sys

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from rrhh_listados_v4 import preparar_listado_v4, plantilla_simulacion_v4
from rrhh_simulacion_v4 import generar_demo_v4
from rrhh_metricas import resumen_ausentismo_cuantitativo, ranking_inasistencias
from rrhh_graficos import vincular_empresa_ranking, grafico_ranking_inasistencias


def _raw(cuil, nombre):
    return pd.DataFrame([{
        "Legajo": 1, "Nombre": nombre, "Apellido": "FICTICIO",
        "CUIL": cuil, "Fecha de alta": date(2024, 1, 1), "Fecha de baja": None,
        "Categoría": "Empleado A", "Puesto": "Cajero",
    }])


def test_empresa_se_asigna_por_nombre_de_archivo_y_no_sucursal():
    mi = preparar_listado_v4(
        _raw("20333000119", "PERSONA DE MISION"), "Misión",
        "MISION Listado de empleados.xlsx")
    il = preparar_listado_v4(
        _raw("20444000228", "PERSONA DE IL"), "Il Comendatori",
        "IL COMENDATORI Listado de empleados.xlsx")
    assert mi.iloc[0]["Razón social V4"] == "Misión"
    assert il.iloc[0]["Razón social V4"] == "Il Comendatori"
    assert mi.iloc[0]["Origen V4"] == "MISION Listado de empleados.xlsx"
    assert il.iloc[0]["Origen V4"] == "IL COMENDATORI Listado de empleados.xlsx"
    operativo = pd.DataFrame(columns=["DNI", "Razón social"])
    plantilla = plantilla_simulacion_v4(pd.concat([mi, il], ignore_index=True),
                                       operativo, date(2026, 12, 2))
    assert len(plantilla) == 2
    assert set(plantilla["Razón social"]) == {"Misión", "Il Comendatori"}
    assert set(plantilla["Sucursal informada"]) == {"Sucursal sin verificar"}
    assert set(plantilla["Archivo de origen"]) == {
        "MISION Listado de empleados.xlsx", "IL COMENDATORI Listado de empleados.xlsx",
    }

    personas, incidencias, _, _, _ = generar_demo_v4(
        plantilla, 2026, date(2026, 12, 2), mostrar_nombres_reales=True)
    assert len(personas) == 2
    assert set(personas["Razón social"]) == {"Misión", "Il Comendatori"}
    assert set(personas["Nombre"]) == {
        "PERSONA DE MISION FICTICIO", "PERSONA DE IL FICTICIO"}
    for evento in incidencias:
        persona = personas.loc[personas["ID"] == evento["ID"]].iloc[0]
        assert evento["Razón social"] == persona["Razón social"]
        assert evento["Origen"] == "SIMULACIÓN (no ocurrido)"

    tabla, _ = resumen_ausentismo_cuantitativo(incidencias, personas, 2026)
    ranking = vincular_empresa_ranking(ranking_inasistencias(tabla), personas)
    assert set(ranking["Razón social"]) == {"Misión", "Il Comendatori"}
    grafico = grafico_ranking_inasistencias(ranking)
    assert {serie.name for serie in grafico.data} == {"MISIÓN", "IL COMENDATORI"}


def test_prohibe_asignacion_empresa_erronea_si_origen_es_conocido():
    with pytest.raises(ValueError, match="razón social"):
        preparar_listado_v4(_raw("20333000119", "PERSONA"), "Misión",
                            "IL COMENDATORI Listado de empleados.xlsx")
