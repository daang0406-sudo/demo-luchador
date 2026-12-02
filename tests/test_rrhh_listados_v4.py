# -*- coding: utf-8 -*-
"""Listados V4: solo datos artificiales para probar conciliación y simulación."""
from datetime import date

import pandas as pd

from rrhh_listados_v4 import (
    preparar_listado_v4, conciliar_listados_v4, plantilla_simulacion_v4
)
from rrhh_simulacion_v4 import generar_demo_v4


def _tabla():
    return pd.DataFrame([
        {"Legajo": 1, "Nombre": "NOMBRE NUEVO", "Apellido": "PRUEBA",
         "CUIL": 20333444554, "Fecha de alta": "01/03/2024", "Fecha de baja": None,
         "Categoría": "Cajeros A", "Puesto": "Cajeros y expendedores de billetes",
         "Convenio Colectivo": "Comercio", "Modalidad de contratación": "Parcial",
         "Obra Social": "Obra social de prueba", "Centro de Costo": None},
        {"Legajo": 2, "Nombre": "NOMBRE BAJA", "Apellido": "FICTICIO",
         "CUIL": 27222333449, "Fecha de alta": "01/01/2023", "Fecha de baja": "09/10/2025",
         "Categoría": "Vendedores A", "Puesto": "Vendedores y demostradores de tiendas",
         "Convenio Colectivo": "Comercio", "Modalidad de contratación": "Indeterminado",
         "Obra Social": "Obra social de prueba", "Centro de Costo": None},
    ])


def _operativo():
    return pd.DataFrame([{
        "ID": "S1-E01", "Nombre": "ANTIGUO NOMBRE", "Nombre Excel": "ANTIGUO",
        "Apellido": "NOMBRE", "DNI": "33344455", "CUIL": "Sin registrar",
        "Razón social": "Misión", "Local": "Entrada", "Rol": "Cajero",
        "Fecha Ingreso": None, "Categoria Convenio": "Sin registrar",
        "Obra Social": "Sin registrar", "Estado Laboral": "Sin registrar",
        "Identidad completa": True, "Horas diarias": 8.0,
        "Días laborables": "Lunes a viernes",
    }])


def test_parsing_y_bajas():
    nuevo = preparar_listado_v4(_tabla(), "Misión", "local.xlsx")
    assert len(nuevo) == 2
    assert nuevo.iloc[0]["DNI clave"] == "33344455"
    assert nuevo.iloc[0]["Fecha alta V4"] == date(2024, 3, 1)
    assert nuevo["Fecha baja V4"].notna().sum() == 1
    assert "Remuneración" not in nuevo.columns


def test_conciliacion_conserva_sucursal_y_sin_altas_automaticas():
    nuevo = preparar_listado_v4(_tabla(), "Misión", "local.xlsx")
    editado, resumen = conciliar_listados_v4(_operativo(), nuevo)
    assert len(editado) == 1
    assert editado.iloc[0]["Local"] == "Entrada"
    assert editado.iloc[0]["CUIL"] == "20333444554"
    assert editado.iloc[0]["Nombre"] == "NOMBRE NUEVO PRUEBA"
    assert editado.iloc[0]["Fecha Ingreso"] == date(2024, 3, 1)
    assert int((resumen["Estado"] == "Solo en listado V4 (no se agregó a dotación)").sum()) == 1


def test_no_mezclar_razones_sociales():
    nuevo = preparar_listado_v4(_tabla(), "Il Comendatori", "local.xlsx")
    editado, resumen = conciliar_listados_v4(_operativo(), nuevo)
    assert editado.iloc[0]["Estado conciliación V4"] == "Sin coincidencia exacta"
    assert int((resumen["Estado"] == "Coincidencia exacta").sum()) == 0


def test_escenarios_son_anonimos_y_excluyen_bajas():
    nuevo = preparar_listado_v4(_tabla(), "Misión", "local.xlsx")
    roster = plantilla_simulacion_v4(nuevo, _operativo(), date(2026, 12, 2))
    assert len(roster) == 1
    assert "CUIL" not in " ".join(roster.columns)
    assert roster.iloc[0]["Nombre trabajador (local)"] == "NOMBRE NUEVO PRUEBA"
    # Por defecto se usan alias ficticios: no publicar nombres sin activar la opción.
    p, incidencias, documentos, vacaciones, extras = generar_demo_v4(
        roster, 2026, date(2026, 12, 2))
    assert len(p) == 1
    assert p.iloc[0]["Nombre"].startswith("Empleado ficticio")
    assert p.iloc[0]["Razón social"] == "Misión"
    assert all(r["Origen"].startswith("SIMULACIÓN") for r in incidencias)
    assert "33344455" not in str((p.to_dict(), incidencias))
    # En un entorno autorizado pueden usarse nombres de los Excel, pero las
    # incidencias CONTINÚAN siendo hipotéticas y no acreditan faltas reales.
    p_con_nombres, incidencias_privadas, _, _, _ = generar_demo_v4(
        roster, 2026, date(2026, 12, 2), mostrar_nombres_reales=True)
    assert p_con_nombres.iloc[0]["Nombre"] == "NOMBRE NUEVO PRUEBA"
    assert p_con_nombres.iloc[0]["Datos de identidad"] == "Nombre de listado V4"
    assert all(ev["Origen"] == "SIMULACIÓN (no ocurrido)" for ev in incidencias_privadas)
    assert all(ev["Nombre"] == "NOMBRE NUEVO PRUEBA" for ev in incidencias_privadas)
