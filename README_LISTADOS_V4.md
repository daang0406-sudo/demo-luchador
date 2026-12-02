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
Los nuevos listados aportan nombres y puestos para los cruces y un uso privado opcional, pero no
establecen sucursales ni jornadas de manera suficiente. El número de registros
en el Resumen Ejecutivo no debe interpretarse como los 20 sin baja informada
del nuevo listado; son **universos distintos**.

Los permisos RBAC siguen simulados y las incidencias nuevas se guardan en
`st.session_state` durante la sesión. No existe integración real para enviar
WhatsApp, verificar asistencia, aprobar licencias o realizar liquidaciones.
Evita mostrar datos identificables durante la grabación.


## Nombres reales en la simulación (uso privado)

1. Copia los dos listados originales a `data/`.
2. En `Resumen Ejecutivo (KPIs)`, pulsa `Cargar datos de demostración`.
3. Los nombres de los listados se muestran **automáticamente** en los gráficos y escenarios V4. En la barra lateral, sección `Presentación V4`, puedes desactivar `Usar nombres originales de los Excel en las simulaciones` si necesitas ocultarlos.
4. Las etiquetas del ranking muestran nombres y apellidos reales, obtenidos solo de los Excel locales. **Todas las inasistencias, enfermedades, horas y vencimientos que aparecen en ese modo son hipotéticos**, no hechos de los trabajadores.
5. Desactiva la opción antes de compartir pantalla públicamente. El modo por defecto usa alias ficticios.

No existen cifras de inasistencia real en estos dos listados de empleados. Las novedades mensuales del contador son fuentes separadas: no se convierten automáticamente en eventos diarios ni se atribuyen valores inventados a los legajos. El repositorio público **no contiene los Excel nuevos**.

## Comportamiento actualizado del Resumen Ejecutivo

Al pulsar **Cargar datos de demostración**, y si ambos archivos Excel V4 están
disponibles en la carpeta local `data/`, el **Top 10 de ejemplo utiliza por defecto
el nombre y apellido originales** de los trabajadores sin baja informada,
en lugar de `Empleado ficticio V4-01`. La misma configuración rige las vistas
de ranking, vencimientos y simulaciones de turnos, vacaciones y horas extra.

**ADVERTENCIA OBLIGATORIA:** los nombres y la estructura de puestos proceden
de los listados reales; la cantidad de inasistencias, enfermedades, horas,
vacaciones y fechas de vencimiento de la simulación son **inventadas**.
No deben utilizarse para evaluar o sancionar a un trabajador. Los avisos
identifican claramente la naturaleza hipotética de esos gráficos.

El selector `Usar nombres originales de los Excel en las simulaciones`
aparece en el menú lateral dentro de `Presentación V4`, activado por
defecto. Puede apagarse para volver a etiquetas ficticias. No requiere
editar el programa ni hacer un segundo `git pull`.

Los archivos con nombres y CUIL permanecen exclusivamente en la PC.
No publiques grabaciones o enlaces públicos que relacionen trabajadores
con inasistencias hipotéticas sin una explicación explícita y visible.


## Razones sociales por nombre del archivo (actualización)

La razón social la determina **el nombre del archivo Excel**, no la sucursal:

| Archivo local | Empresa asignada en el código | Color Top 10 |
| --- | --- | --- |
| `MISION Listado de empleados.xlsx` | **Misión** | Azul eléctrico |
| `IL COMENDATORI Listado de empleados.xlsx` | **Il Comendatori** | Naranja |

La asignación se conserva en `Razón social V4`, `Razón social` de la plantilla de simulación,
en los eventos hipotéticos y en el resumen del dashboard. El **Top 10** agrupa y colorea por
empresa (no por sucursal), muestra la razón social en la tabla y permite filtrar por empresa.
El módulo `Ausentismo y Novedades → Ranking` también incluye filtro por razón social.

El archivo de Misión y el de Il Comendatori pueden contener bajas históricas: el resumen de
fuentes incluye todas las filas recibidas, pero **las simulaciones de dotación de referencia
excluyen las bajas con fecha anterior a la fecha consultada**. No afirmar que un legajo sin
baja informada equivale a un trabajador activo confirmado. Todos los eventos simulados
siguen siendo **hipotéticos** aunque se use el nombre original de una persona.
