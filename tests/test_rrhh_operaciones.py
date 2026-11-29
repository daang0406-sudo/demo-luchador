from datetime import date
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import pandas as pd
from rrhh_operaciones import (
    estado_turno, incidencia_en_fecha, solapamientos_vacaciones,
    evaluar_dotacion_configurada, totales_ausencias, tendencia_vacaciones,
    matriz_anual_vacaciones, resumen_horas_extras,
)


EMP = pd.DataFrame([
    {"ID":"01","Nombre":"Persona A","Local":"Entrada","Unidad de Negocio":"Carnicería"},
    {"ID":"02","Nombre":"Persona B","Local":"Entrada","Unidad de Negocio":"Carnicería"},
    {"ID":"03","Nombre":"Persona C","Local":"Ruta 26","Unidad de Negocio":"Carnicería"},
])


def test_estado_turno_no_confunde_planificacion_con_asistencia():
    assert estado_turno("Sin registro") == "sin_datos"
    assert estado_turno("Sim. Apertura (07:00-15:00)") == "simulado"
    assert estado_turno("Descanso") == "descanso"
    assert estado_turno("Inasistencia") == "ausente"
    assert estado_turno("Laborable") == "programado"


def test_incidencia_activa_sin_duplicados_ni_anulada():
    registros = [dict(ID="01", Tipo="Inasistencia", Inicio=date(2026,11,21), Fin=date(2026,11,23), Estado="Registrada")]
    assert incidencia_en_fecha(registros,"01",date(2026,11,22))["Tipo"] == "Inasistencia"
    assert incidencia_en_fecha(registros,"01",date(2026,11,24)) is None
    registros[0]["Estado"] = "Anulada"
    assert incidencia_en_fecha(registros,"01",date(2026,11,22)) is None


def test_cobertura_sin_minimos_no_afirma_exito():
    f=lambda uid,d:"Sin registro"
    df=evaluar_dotacion_configurada(EMP,"Entrada",date(2026,11,28),{},f)
    assert df.empty
    df=evaluar_dotacion_configurada(EMP,"Entrada",date(2026,11,28),{("Entrada","Carnicería","General"):2},f)
    assert df.loc[0,"Estado"] == "No verificable"
    assert df.loc[0,"Sin información suficiente"] == 2


def test_cobertura_confirma_deficit_o_planificacion():
    cfg={("Entrada","Carnicería","General"):2}
    turns={"01":"Apertura", "02":"Enfermedad / Certificado"}
    f=lambda uid,d:turns.get(uid,"Sin registro")
    df=evaluar_dotacion_configurada(EMP,"Entrada",date(2026,11,28),cfg,f)
    assert df.loc[0,"Estado"] == "Déficit de planificación"
    turns["02"]="Cierre"
    df=evaluar_dotacion_configurada(EMP,"Entrada",date(2026,11,28),cfg,f)
    assert df.loc[0,"Estado"] == "Planificación suficiente*"


def test_solapamiento_por_sucursal_y_area():
    s=[{"ID":"02","Estado":"Aprobada","Tipo":"Vacaciones LCT","Local":"Entrada","Área":"Carnicería", "Inicio":date(2026,12,20), "Fin":date(2027,1,5)},
       {"ID":"03","Estado":"Aprobada","Tipo":"Vacaciones LCT","Local":"Ruta 26","Área":"Carnicería", "Inicio":date(2026,12,20),"Fin":date(2027,1,5)}]
    r=solapamientos_vacaciones(s,"01","Entrada","Carnicería",date(2026,12,29),date(2027,1,10))
    assert len(r)==1 and r[0]["ID"]=="02"


def test_ausencias_cruzan_mes_y_no_duplican_dias():
    regs=[{"ID":"01","Nombre":"Persona A","Sucursal":"Entrada","Tipo":"Inasistencia","Inicio":date(2026,11,30),"Fin":date(2026,12,2)},
          {"ID":"01","Nombre":"Persona A","Sucursal":"Entrada","Tipo":"Inasistencia","Inicio":date(2026,12,1),"Fin":date(2026,12,1)}]
    df=totales_ausencias(regs,2026)
    assert df["Días registrados"].sum()==3
    assert set(df["Mes"])=={11,12}


def test_tendencia_y_matriz_anual_sin_datos_sensibles():
    sols=[{"ID":"01","Local":"Entrada","Tipo":"Vacaciones LCT","Estado":"Aprobada","Inicio":date(2026,12,30),"Fin":date(2027,1,2)}]
    trend=tendencia_vacaciones(sols,2026)
    assert trend["Días aprobados"].sum()==2
    a=matriz_anual_vacaciones(EMP,sols,2026)
    assert a.count('class="aprobada"')==2
    assert "Persona A" in a
    assert "colspan=\"31\"" in a


def test_horas_extras_solo_aprobadas_y_tarifas_conocidas():
    regs=[{"Estado":"Aprobada","Fecha":date(2026,11,28),"Horas":12,"Costo estimado ARS":None},
          {"Estado":"Aprobada","Fecha":date(2026,11,29),"Horas":6,"Costo estimado ARS":30000},
          {"Estado":"Pendiente","Fecha":date(2026,11,29),"Horas":20,"Costo estimado ARS":50000}]
    r=resumen_horas_extras(regs,2026,48)
    assert r["horas"]==18
    assert r["solicitudes"]==2
    assert r["costos_pendientes"]==1
    assert r["costo_conocido"]==30000
    assert abs(r["semanas_persona_equivalentes"]-0.375)<1e-9
