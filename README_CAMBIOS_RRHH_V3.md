# Demo V3 — Feedback de Cecilia (nueva iteración)

## Qué se agregó

1. **Ausentismo**: pestaña «Ranking y horas equivalentes» con top 10 de *inasistencias* registradas, cifras por tipo, horas estimadas solo cuando se conocen horas diarias y días laborables, semanas-persona y equivalente anual. Las licencias por enfermedad o ART nunca se usan automáticamente como inasistencias injustificadas.
2. **Libreta sanitaria**: página «Vencimientos Sanitarios», código, emisor, inicio/fin de vigencia, renovación, copia opcional de documento y alertas 30 días antes o al vencer. Los documentos anteriores quedan en historial como inactivos; no activan alertas tras su renovación. La exigibilidad depende de puesto/jurisdicción y debe validarse.
3. **Actuaciones disciplinarias**: en «Legajos Digitales → Historial», registro de tipo, fecha, resumen, estado de firma y documento de respaldo. No se presumen causas de despido.
4. **Reemplazos**: los candidatos por área se limitan a la **misma razón social** del trabajador a cubrir. Aplica al «Control de Cobertura Diaria» y a los candidatos de las simulaciones de vacaciones. Aun así se requiere validación humana de descansos, jornada y cobertura de origen.
5. **Indicadores ejecutivos y alertas**: nuevos KPIs de días de inasistencia, horas conocidas de ausencia y libretas vencidas/por vencer, más avisos en el «Centro de Alertas & WhatsApp» (solo simulación, sin envío real).

## Método de cálculo

- `Días calendario`: fechas distintas por empleado, contabilizadas una sola vez incluso si las incidencias se solapan.
- `Horas estimadas`: únicamente los días coincidentes con `Días laborables` declarados, multiplicados por `Horas diarias` cuando son válidas.
- `Días sin horario verificable`: eventos con falta de días laborables o de horas diarias en el Excel.
- `Semanas-persona equivalentes`: horas estimadas / horas semanales de referencia (por defecto 48; parámetro de simulación, **no norma legal**).
- `Empleados equivalentes anuales (ETC)`: horas estimadas / (horas semanales de referencia × 52). **400 horas no equivalen automáticamente a contratar a un empleado**.
- Novedades agregadas del contador (`NOVEDADES`) no se suman ni se asignan a días exactos, para evitar duplicaciones e inventar fechas.

## Avisos de privacidad y alcance

- No hay autenticación real, permisos efectivos ni base de datos. Todo registro nuevo, documento o sanción se guarda en `st.session_state` **solo durante la sesión**.
- **No subir certificados médicos, documentos firmados ni planillas con datos personales reales** a una demo pública o grabación. Usar datos ficticios.
- El sistema no emite sanciones, liquidaciones, multas ni decisiones de despido automáticas; requiere validación legal en Argentina.
- Los recordatorios se muestran en la app; WhatsApp es solo simulador.

## Pruebas

Ejecuta `python -m pytest tests -q` y `python -m streamlit run app.py` desde la carpeta del proyecto. Configura localmente los Excel `data/` según el README anterior.
