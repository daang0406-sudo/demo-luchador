from datetime import date
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from rrhh_demo_cecilia import construir_demostracion_rrhh, serie_mensual_rrhh
from rrhh_feedback_cecilia import (
    resumen_ausentismo_cuantitativo, ranking_inasistencias,
    evaluar_vencimientos_libreta,
)


def test_datos_solo_ficticios_y_ranking_correcto():
    p, r, d = construir_demostracion_rrhh(2026, date(2026, 11, 29), ["Entrada", "Ruta 26"])
    assert p["ID"].str.startswith("FICT-").all()
    assert p["Nombre"].str.contains("ficticio").all()
    assert all(x["Origen"] == "SIMULACIÓN FICTICIA" for x in r)
    tabla, resumen = resumen_ausentismo_cuantitativo(r, p, 2026)
    top = ranking_inasistencias(tabla)
    assert len(top) == 10
    assert top.iloc[0]["Días calendario"] == 12
    assert resumen["dias_inasistencia"] == 59
    assert resumen["horas_conocidas"] > 0
    assert (tabla["Tipo"] == "Enfermedad / Certificado").any()
    assert (tabla["Tipo"] == "ART / Accidente laboral").any()
    assert sum(x["Registro activo"] for x in d) == 6


def test_vencimientos_con_datos_ficticios_y_serie_mensual():
    hoy = date(2026, 11, 29)
    p, r, documentos = construir_demostracion_rrhh(2026, hoy, ["Entrada"])
    tabla = evaluar_vencimientos_libreta(documentos, hoy)
    assert int((tabla["Estado"] == "Vencida").sum()) == 2
    assert int((tabla["Estado"] == "Vence en 30 días").sum()) == 2
    assert int((tabla["Estado"] == "Vigente").sum()) == 2
    serie = serie_mensual_rrhh(r, 2026)
    assert int(serie.loc[serie["Tipo"] == "Inasistencia", "Días-persona"].sum()) == 59
    assert set(serie["Mes"]).issubset(set(range(1, 13)))


def test_no_hay_dobles_conteos_en_tendencia():
    r = [
        {"ID": "FICT-01", "Tipo": "Inasistencia",
         "Inicio": date(2026, 1, 2), "Fin": date(2026, 1, 3)},
        {"ID": "FICT-01", "Tipo": "Inasistencia",
         "Inicio": date(2026, 1, 3), "Fin": date(2026, 1, 3)},
    ]
    serie = serie_mensual_rrhh(r, 2026)
    assert int(serie["Días-persona"].sum()) == 2
