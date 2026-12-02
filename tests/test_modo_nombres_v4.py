# -*- coding: utf-8 -*-
"""Escenarios V4: nombres locales opcionales, pero eventos siempre hipotéticos."""
from datetime import date
from pathlib import Path
import sys
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from rrhh_datos_demo import construir_demostracion_rrhh


def _plantilla():
    # Solamente datos artificiales; nunca reproducir identidades reales en tests.
    return pd.DataFrame([
        {"Nombre trabajador (local)": "TRABAJADOR DE PRUEBA",
         "Razón social": "Misión", "Puesto": "Cajero",
         "Categoría": "A", "Sucursal informada": "Entrada",
         "Horas diarias de referencia": 8.0, "Días laborables de referencia": "Lunes a viernes"},
        {"Nombre trabajador (local)": "SEGUNDA PERSONA DE PRUEBA",
         "Razón social": "Il Comendatori", "Puesto": "Vendedor",
         "Categoría": "B", "Sucursal informada": "Colectora",
         "Horas diarias de referencia": None, "Días laborables de referencia": ""},
    ])


def test_muestra_nombres_del_listado_con_flag_activo():
    personal, incidencias, libretas = construir_demostracion_rrhh(
        2026, date(2026, 12, 2), plantilla_v4=_plantilla(), mostrar_nombres_reales=True
    )
    assert set(personal["Nombre"]) == {
        "TRABAJADOR DE PRUEBA", "SEGUNDA PERSONA DE PRUEBA"}
    assert all(inc["Origen"] == "SIMULACIÓN (no ocurrido)" for inc in incidencias)
    assert all(inc["Nombre"] in set(personal["Nombre"]) for inc in incidencias)
    assert len(libretas) > 0


def test_puede_ocultar_nombres_sin_cambiar_numeros():
    a, aus_a, _ = construir_demostracion_rrhh(
        2026, date(2026, 12, 2), plantilla_v4=_plantilla(), mostrar_nombres_reales=True
    )
    b, aus_b, _ = construir_demostracion_rrhh(
        2026, date(2026, 12, 2), plantilla_v4=_plantilla(), mostrar_nombres_reales=False
    )
    assert b["Nombre"].str.startswith("Empleado ficticio").all()
    assert [x["Inicio"] for x in aus_a] == [x["Inicio"] for x in aus_b]
    assert len(aus_a) == len(aus_b)
