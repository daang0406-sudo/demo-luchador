# El Luchador — RR. HH. · Integración del feedback de Cecilia

Versión de demostración basada en las reuniones transcriptas en `11-11-26.pdf` y `18-11-26.pdf` (no se utilizó `Módulo.pdf`).

## Cambios principales

| Área | Implementación |
|---|---|
| Ausentismo | Incidencias diarias con fechas, tipo, documento y descripción administrativa; resumen mensual por sucursal/tipo y consulta individual. Sigue separada la hoja `NOVEDADES` del contador, que no informa los días exactos. |
| Legajos | Historial de incidencias con fechas, horas extras, constancias de uniforme (tipo, cantidad, fecha), y antecedentes administrativos por persona. |
| Calendario | Las incidencias manuales aparecen sobre los turnos; faltas de horarios permanecen como `Sin registro`. La simulación es opcional. |
| Cobertura mínima | Mínimos editables por sucursal, área y franja; si no están definidos, o faltan jornadas, no se afirma una cobertura suficiente. **No se verifica asistencia real**. |
| Horas extras | Nueva sección de solicitud, costo indicativo con tarifa expresamente informada, aprobación/rechazo, auditoría y horas-persona equivalentes. No genera remuneraciones legales. |
| Vacaciones | Vista mensual previa + vista **anual de 365/366 días** por trabajador, serie mensual aprobada y aviso de solapamientos por sucursal/área. Aprobación de solapes requiere revisión manual. |
| Alertas y dashboard | Solicitudes de horas extras pendientes, ausencia sin respaldo y mínimos operativos no configurados. KPI sin declarar 100 % de cobertura de manera ficticia. |
| UI | Regla de contraste: fondo #090A10; blanco en superficies oscuras; azul #2F6BFF en foco/soporte; naranja #FF7A1A solo CTA o atención importante (texto oscuro). |

## Archivos del paquete

```text
demo/
├── app.py                    # Interfaz principal actualizada
├── rrhh_integracion.py       # Lectura del contador y conciliación existente
├── rrhh_paneles.py           # Vistas auxiliares, ausentismo, horas extras
├── rrhh_operaciones.py       # Reglas operativas puras y matriz anual
├── validar_fuentes.py        # Prueba de lectura de los Excel
├── requirements.txt
├── .gitignore
└── tests/
    └── test_rrhh_operaciones.py
```

Los **Excel de personal NO se incluyen** en el ZIP. Mantenerlos localmente en `data/` (seis en total: `sueldos.xlsx` y los cinco adicionales del contador/escalas).

## Instalar / actualizar en Windows PowerShell

**Antes:** cerrar la aplicación Streamlit actual (Ctrl+C en su terminal) y conservar un respaldo de `app.py`:

```powershell
cd "D:\Proyectos\El Luchador\demo"
Copy-Item .\app.py .\app.py.antes-feedback.bak -Force
```

Descargar el paquete ZIP a Descargas y extraerlo en la carpeta `demo`:

```powershell
Expand-Archive "$env:USERPROFILE\Downloads\el_luchador_rrhh_feedback.zip" -DestinationPath . -Force
python -m pip install -r requirements.txt
python validar_fuentes.py
python -m streamlit run app.py
```

Si ya clonaste el proyecto desde GitHub, usa una rama de desarrollo para estos cambios:

```powershell
git switch -c mejoras-rrhh-cecilia
```

Para comprobar solamente la lógica sin abrir la interfaz (si tienes `pytest` instalado):

```powershell
python -m pip install pytest
python -m pytest tests -q
```

## Prueba manual sugerida

1. Abrir **Ausentismo** → registrar una inasistencia en un día elegido. Comprobar que aparece en **Historial**, el **legajo** de la persona y el **Calendario semanal** para esa fecha.
2. Ir a **Calendario y Turnos → Control de Cobertura Diaria**. Sin mínimos guardados, observar “No configurado”. Guardar un mínimo por sucursal, área y franja. El estado pasa a “No verificable” si faltan horarios; nunca presume presencia.
3. Abrir **Horas Extras** → crear una solicitud con y sin tarifa estimada. Aprobar una; comprobar indicadores y alerta de solicitudes pendientes.
4. Abrir **Vacaciones → Vista Aprobador → Anual** y navegar horizontalmente por los 365/366 días. Generar dos solicitudes superpuestas para una misma área: deben aparecer las advertencias y requerir confirmación manual en la aprobación.
5. Consultar **Legajos → Documentos** para registrar una entrega de uniforme y ver su historial.
6. Cambiar filtros de sucursal/empresa y volver a comprobar las tablas.

## Límites de la demo y seguridad

- El menú de roles **simula** perfiles; **no hay autenticación real**, restricciones de acceso verificadas, ni base de datos persistente.
- `st.session_state` conserva las incidencias, aprobaciones, archivos adjuntos y entregas solo durante la sesión; el servidor puede conservar temporalmente estos bytes en memoria. **No publicar con información médica ni datos personales reales en un hosting público.**
- Las cifras de presentismo dependen de **jornadas planificadas**, no de fichadas verificadas. Los mínimos deben ser validados por Cristian y pueden depender del rol/turno.
- Tasas de cargas patronales, ART y cálculos de vacaciones del código previo son **estimaciones de prueba**: consultar al contador o asesor laboral antes de una liquidación real. El reparto de días de ART no prueba reembolso efectivo.
- El módulo de productividad POS sigue sin datos individuales vinculados; no se fabricaron puntajes ni se usaron licencias médicas para evaluaciones disciplinarias.
- WhatsApp y firma de recibos siguen siendo simulaciones o requerimientos futuros; no hay envío real, firma digital ni integraciones con el proveedor.
- Los Excel confidenciales deben quedar excluidos de Git. **`.gitignore` no elimina archivos que ya se subieron a GitHub**. Ejecutar `git ls-files data` y resolver datos publicados e historial antes de hacer otro push.

## Verificaciones efectuadas en la generación del paquete

- Sintaxis compilada de los archivos Python.
- Ocho pruebas unitarias de días cruzados, duplicados, vacaciones, estados, dotación y horas extras.
- Lectura de los cinco archivos del contador/escalas: 23 legajos de origen, 24 novedades y 19 liquidaciones de octubre (borradores).
- Integración con `sueldos.xlsx`: 32 registros operativos, 12 cruces estrictos. Los no conciliados continúan pendientes.
- **Limitación de las pruebas:** en el entorno de generación no estaba instalado Streamlit y no fue posible instalarlo, por lo que la interfaz web no se probó visualmente aquí.
