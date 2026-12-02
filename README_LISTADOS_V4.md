# El Luchador — Demo V4 · Listados laborales y simulaciones

Esta rama se creó desde `demo-v3`. **No contiene los Excel nuevos ni datos
personales extraídos de ellos.** El repositorio todavía es público, por lo que
NO se deben subir listados con nombres, CUIL, altas, bajas o remuneraciones.

## Archivos de origen que se usan SOLO en tu PC

Coloca estos archivos originales dentro de `data/`, además de `sueldos.xlsx`
y los cinco archivos anteriores del contador (si los tienes):

```text
data/
  MISION Listado de empleados.xlsx
  IL COMENDATORI Listado de empleados.xlsx
```

Con los dos listados recibidos el 02/12/2026 se verificaron **24 legajos**:
12 de Misión, 12 de Il Comendatori. Hay **4 fechas de baja** informadas,
**20 sin fecha de baja** y coincidencias exactas por DNI + sociedad que la aplicación calcula
según los registros operativos cargados. Estos conteos pueden variar si sustituyes archivos.

## Qué se actualiza de forma segura

- Coincidencia **inequívoca** por DNI derivado del CUIL y razón social.
- Nombre y apellido, CUIL, categoría, obra social, legajo, convenio,
  modalidad de contratación, puesto declarado, fechas de alta y baja.
- Las diferencias de fecha de ingreso se **señalan** y se conserva la
  anterior hasta verificar. No se sobrescriben salarios, horarios, sucursales
  ni identificadores operativos con datos que el archivo nuevo no acredita.
- Los registros que aparecen solo en V4 se muestran en la página de revisión,
  pero **no se agregan automáticamente** a la plantilla activa.
- Las remuneraciones cero se consideran **no informadas**, no salarios reales.
- Un trabajador sin baja informada **no queda automáticamente confirmado activo**.

## Qué se puede simular con los nuevos listados

La nueva página `🗃️ Actualización V4 (Listados)` contiene:
1. Revisión de fuentes laborales y fechas de baja.
2. Conciliación de empleados con la planilla anterior.
3. **Simulaciones basadas en V4** con nombres ficticios y distribución de
   puestos, empresas y categorías de los listados.

Dentro de la simulación se generan únicamente para presentar:
- Inasistencias, enfermedades y ART, por separado, con ranking y tendencias.
- Cuadrante semanal de turnos de ejemplo. **8 h lunes a viernes es un
  supuesto** cuando falta jornada verificada.
- Dotación agrupada por empresa/área, nunca cobertura confirmada por sucursal.
- Solicitudes de vacaciones y horas extras ficticias, **sin cálculos salariales**.
- Libretas de prueba con fechas ficticias de vencimiento.

También, al activar el botón de datos de demostración del **Resumen Ejecutivo**,
el ranking de ausentismo y los vencimientos utilizan esta misma distribución V4.
No se añaden incidentes ni documentos simulados a los legajos reales.

## Instalar desde tu carpeta de V3

Si no tienes cambios locales pendientes:

```powershell
git fetch origin
git switch --track origin/demo-v4
python -m pip install -r requirements.txt
python validar_fuentes.py
python -m pytest tests -q
python -m streamlit run app.py
```

Si ya creaste una rama local `demo-v4`, usa `git switch demo-v4`
seguido de `git pull origin demo-v4`. Si `git status` muestra cambios
locales, haz un respaldo antes de cambiar de rama.

## Consideraciones importantes

La nómina operativa anterior todavía procede de `sueldos.xlsx`.
Los nuevos listados aportan datos para los matches y la simulación, pero no
establecen sucursales ni jornadas de manera suficiente. El número de registros
en el Resumen Ejecutivo no debe interpretarse como los 20 sin baja informada
del nuevo listado; son **universos distintos**.

Los permisos RBAC siguen simulados y las incidencias nuevas se guardan en
`st.session_state` durante la sesión. No existe integración real para enviar
WhatsApp, verificar asistencia, aprobar licencias o realizar liquidaciones.
Evita mostrar datos identificables durante la grabación.
