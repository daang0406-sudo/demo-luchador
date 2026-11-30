from datetime import date
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import pandas as pd
from rrhh_feedback_cecilia import (dias_laborables_declarados, resumen_ausentismo_cuantitativo,
    ranking_inasistencias, candidatos_misma_razon_social, evaluar_vencimientos_libreta)

PERSONAS=pd.DataFrame([
  {"ID":"1","Nombre":"A","Local":"Entrada","Razón social":"Misión","Unidad de Negocio":"Carnicería","Horas diarias":8,"Días laborables":"Lunes a Viernes"},
  {"ID":"2","Nombre":"B","Local":"Savio","Razón social":"Misión","Unidad de Negocio":"Carnicería","Horas diarias":8,"Días laborables":"Lunes a Viernes"},
  {"ID":"3","Nombre":"C","Local":"Ruta 26","Razón social":"Il Comendatori","Unidad de Negocio":"Carnicería","Horas diarias":8,"Días laborables":"Lunes a Viernes"},
  {"ID":"4","Nombre":"D","Local":"Entrada","Razón social":"Misión","Unidad de Negocio":"Carnicería","Horas diarias":None,"Días laborables":None},
])

def test_dias_declarados():
    assert dias_laborables_declarados("Lunes a viernes") == {0,1,2,3,4}
    assert dias_laborables_declarados("Martes, Jueves") == {1,3}
    assert dias_laborables_declarados("Sin registro") is None


def test_ranking_dias_unicos_separado_de_enfermedad_y_art():
    registros=[
        {"ID":"1","Tipo":"Inasistencia","Inicio":date(2026,11,26),"Fin":date(2026,11,29)},
        {"ID":"1","Tipo":"Inasistencia","Inicio":date(2026,11,27),"Fin":date(2026,11,27)},
        {"ID":"2","Tipo":"Enfermedad / Certificado","Inicio":date(2026,11,23),"Fin":date(2026,11,25)},
    ]
    tabla,stats=resumen_ausentismo_cuantitativo(registros,PERSONAS,2026)
    # 26 jueves y 27 viernes: el sábado y domingo no se convierten en horas perdidas.
    assert stats["registros_persona_dia"] == 7
    assert stats["dias_inasistencia"] == 4
    assert stats["horas_conocidas"] == 40
    assert abs(stats["semanas_persona"]-40/48)<1e-6
    assert abs(stats["equivalentes_anuales"]-40/(48*52))<1e-6
    ranking=ranking_inasistencias(tabla)
    assert len(ranking)==1 and ranking.iloc[0]["Nombre"]=="A"


def test_dias_horas_desconocidos_no_inventados():
    regs=[{"ID":"4","Tipo":"Inasistencia","Inicio":date(2026,11,20),"Fin":date(2026,11,21)}]
    _,stats=resumen_ausentismo_cuantitativo(regs,PERSONAS,2026)
    assert stats["horas_conocidas"]==0
    assert stats["dias_no_verificables"]==2


def test_periodo_cruza_anios_y_anulados():
    regs=[{"ID":"1","Tipo":"Inasistencia","Inicio":date(2026,12,31),"Fin":date(2027,1,2)},
          {"ID":"2","Tipo":"Inasistencia","Inicio":date(2026,12,31),"Fin":date(2026,12,31),"Estado":"Anulada"}]
    _,s=resumen_ausentismo_cuantitativo(regs,PERSONAS,2026)
    assert s["registros_persona_dia"]==1


def test_reemplazos_no_cruzan_razon_social():
    c=candidatos_misma_razon_social(PERSONAS,"1")
    assert set(c["ID"])=={"2","4"}
    assert "3" not in c["ID"].tolist()
    assert candidatos_misma_razon_social(PERSONAS,"inexistente").empty


def test_libreta_alerta_a_30_dias_y_vencida():
    docs=[{"ID":"1","Nombre":"A","Sucursal":"Entrada","Código":"XX","Inicio vigencia":date(2026,1,1),"Vencimiento":date(2026,12,29),"Respaldo":"Pendiente"},
          {"ID":"2","Nombre":"B","Sucursal":"Savio","Código":"YY","Inicio vigencia":date(2026,1,1),"Vencimiento":date(2026,11,28),"Respaldo":"Pendiente"}]
    t=evaluar_vencimientos_libreta(docs,date(2026,11,29))
    assert t.loc[0,"Estado"]=="Vence en 30 días"
    assert t.loc[1,"Estado"]=="Vencida"
    assert t.loc[0,"Días restantes"]==30
