# -*- coding: utf-8 -*-
"""Gráficos ejecutivos RR. HH.: estilo oscuro, colores de marca y ejes legibles."""
import pandas as pd
import plotly.express as px

AZUL="#2F6BFF"
NARANJA="#FF7A1A"
TEXTO="#F5F7FF"
SUAVE="#B9C5D9"
MALLA="rgba(255,255,255,.10)"
COLORES_SUC={"Colectora":"#FF7A1A","Ruta 26":"#FFC080","Entrada":"#2F6BFF","Savio":"#85B0FF"}
COLORES_TIPO={"Inasistencia":"#FF7A1A","Enfermedad / Certificado":"#8FCBFF","ART / Accidente laboral":"#2F6BFF","Otra licencia":"#C3A7FF"}
COLORES_DOC={"Vencida":"#F87171","Vence en 30 días":"#FF7A1A","Vigente":"#2F6BFF","Sin fecha":"#8592A6"}
MESES=["Ene","Feb","Mar","Abr","May","Jun","Jul","Ago","Sep","Oct","Nov","Dic"]


def _estilo(fig, alto=380, izquierda=30, abajo=100):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=TEXTO,family="Arial, sans-serif",size=13),
        height=alto,margin=dict(l=izquierda,r=22,t=18,b=abajo),
        hoverlabel=dict(bgcolor="#111827",font_color=TEXTO,bordercolor=AZUL),
        legend=dict(orientation="h",x=0,y=-.23,title_text="",font=dict(color=SUAVE,size=11)),
    )
    fig.update_xaxes(tickfont=dict(color=SUAVE),title_font=dict(color=TEXTO),
                     gridcolor=MALLA,zeroline=False)
    fig.update_yaxes(tickfont=dict(color=SUAVE),title_font=dict(color=TEXTO),
                     gridcolor=MALLA,zeroline=False)
    return fig


def grafico_ranking_inasistencias(ranking):
    if ranking.empty:
        return None
    df=ranking.sort_values("Días calendario").copy()
    locales=sorted(df["Sucursal"].dropna().unique().tolist())
    alternos=[AZUL,NARANJA,"#8FCBFF","#FFC080","#B49EFF"]
    colores={l:COLORES_SUC.get(l,alternos[i%len(alternos)]) for i,l in enumerate(locales)}
    fig=px.bar(df,x="Días calendario",y="Nombre",color="Sucursal",
               orientation="h",text="Días calendario",color_discrete_map=colores,
               custom_data=["Sucursal","Horas de ausencia estimadas"])
    fig.update_traces(marker_line_width=0,cliponaxis=False,textposition="outside",
                      textfont=dict(color=TEXTO,size=12),
                      hovertemplate="<b>%{y}</b><br>%{x} días<br>Sucursal: %{customdata[0]}"
                                    "<br>Horas estimadas: %{customdata[1]:.1f}<extra></extra>")
    _estilo(fig,alto=max(370,len(df)*30+130),izquierda=155,abajo=108)
    fig.update_xaxes(title_text="Días registrados",dtick=1,
                     range=[0,max(2,float(df["Días calendario"].max())*1.22)])
    fig.update_yaxes(title_text="",showgrid=False,automargin=True,
                     categoryorder="array",categoryarray=df["Nombre"].tolist(),
                     tickfont=dict(color=TEXTO,size=11))
    return fig


def grafico_tendencia_ausentismo(serie):
    if serie.empty:
        return None
    mensual=serie.pivot_table(index="Mes",columns="Tipo",values="Días-persona",
                               aggfunc="sum",fill_value=0).reindex(range(1,13),fill_value=0)
    mensual.index.name="Mes"
    df=mensual.reset_index().melt(id_vars="Mes",var_name="Tipo",value_name="Días-persona")
    df["Mes"]=df["Mes"].map(lambda n: MESES[int(n)-1])
    fig=px.line(df,x="Mes",y="Días-persona",color="Tipo",markers=True,
                color_discrete_map=COLORES_TIPO,category_orders={"Mes":MESES})
    fig.update_traces(line=dict(width=3),marker=dict(size=7))
    _estilo(fig,alto=400,abajo=118)
    fig.update_layout(hovermode="x unified")
    fig.update_xaxes(title_text="",showgrid=False)
    fig.update_yaxes(title_text="Días-persona",rangemode="tozero",dtick=1)
    return fig


def grafico_vencimientos(documentos):
    if documentos.empty:
        return None
    orden=["Vencida","Vence en 30 días","Vigente","Sin fecha"]
    df=pd.DataFrame({"Estado":orden,"Documentos":[int((documentos["Estado"]==e).sum()) for e in orden]})
    df=df.loc[df["Documentos"]>0]
    if df.empty:
        return None
    fig=px.pie(df,names="Estado",values="Documentos",color="Estado",hole=.60,
               color_discrete_map=COLORES_DOC,category_orders={"Estado":orden})
    fig.update_traces(textinfo="percent",textposition="inside",
                      marker=dict(line=dict(color="#090A10",width=3)),
                      hovertemplate="%{label}: %{value} documentos (%{percent})<extra></extra>")
    _estilo(fig,alto=310,izquierda=6,abajo=80)
    fig.update_layout(annotations=[dict(text=f"<b>{int(df['Documentos'].sum())}</b><br>libretas",
                                        x=.5,y=.5,xref="paper",yref="paper",
                                        showarrow=False,font=dict(color=TEXTO,size=16))],
                      legend=dict(orientation="h",x=0,y=-.12,title_text="",
                                  font=dict(color=SUAVE,size=11)))
    return fig
