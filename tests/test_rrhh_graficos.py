"""Pruebas unitarias de los gráficos ejecutivos; no requieren Streamlit."""
import pandas as pd
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rrhh_graficos import (
    grafico_ranking_inasistencias,
    grafico_tendencia_ausentismo,
    grafico_vencimientos,
)


def test_ranking_tema_oscuro_y_nombres():
    datos = pd.DataFrame([
        {"Nombre": "Empleado ficticio 01", "Sucursal": "Entrada",
         "Días calendario": 12, "Horas de ausencia estimadas": 96},
        {"Nombre": "Empleado ficticio 02", "Sucursal": "Colectora",
         "Días calendario": 3, "Horas de ausencia estimadas": 24},
    ])
    fig = grafico_ranking_inasistencias(datos)
    assert fig is not None
    assert fig.layout.paper_bgcolor == "rgba(0,0,0,0)"
    assert any("Empleado ficticio 01" in list(trace.y) for trace in fig.data)


def test_tendencia_mensual_usa_plotly_y_meses():
    datos = pd.DataFrame([
        {"Mes": 1, "Tipo": "Inasistencia", "Días-persona": 4},
        {"Mes": 7, "Tipo": "Enfermedad / Certificado", "Días-persona": 2},
    ])
    fig = grafico_tendencia_ausentismo(datos)
    assert fig is not None
    assert len(fig.data) == 2
    assert fig.layout.plot_bgcolor == "rgba(0,0,0,0)"


def test_semaforo_con_colores_diferenciados():
    datos = pd.DataFrame([
        {"Estado": "Vencida"}, {"Estado": "Vence en 30 días"},
        {"Estado": "Vigente"}, {"Estado": "Vigente"},
    ])
    fig = grafico_vencimientos(datos)
    assert fig is not None
    assert fig.data[0].hole == 0.60
    assert sum(fig.data[0].values) == 4


def test_graficos_vacios():
    assert grafico_ranking_inasistencias(pd.DataFrame()) is None
    assert grafico_tendencia_ausentismo(pd.DataFrame()) is None
    assert grafico_vencimientos(pd.DataFrame()) is None
