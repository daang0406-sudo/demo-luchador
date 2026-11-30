# Demo V3 — Monitor gerencial de Cecilia

## Qué se añadió

En **Resumen Ejecutivo (KPIs)**, debajo de los indicadores generales, aparece
**Monitoreo gerencial · Ausentismo y vencimientos**, con:

- Top 10 de días de **inasistencia registrada** por trabajador (no incluye automáticamente enfermedad ni ART).
- Tendencia mensual de días-persona, separada por tipo de incidencia.
- Días de inasistencia, horas estimadas con jornada conocida y equivalentes anuales (ETC).
- Libretas sanitarias vencidas, próximas a vencer (30 días) y vigentes.
- Tabla detallada de los documentos que requieren revisión.

## Botones

- **🧪 Cargar datos de demostración**: activa empleados **100 % ficticios**, con
  incidencias y seis libretas de ejemplo. No modifica hojas Excel, legajos,
  ausencias reales, certificados, solicitudes, sanciones ni documentos registrados.
- **↩️ Volver a datos reales**: desactiva la simulación y vuelve a los registros
  que existan en la sesión.

Mientras está activa, la misma muestra ficticia puede consultarse en:
- **Ausentismo y Novedades → Ranking y horas equivalentes**.
- **Vencimientos Sanitarios → Vencimientos y alertas**.

El resto de los formularios mantiene su comportamiento normal y **NO** guarda
información simulada. Se muestran advertencias claramente visibles de que los
datos analíticos son ficticios.

## Guion breve para grabar

1. Abrir el Resumen Ejecutivo y localizar «Monitoreo gerencial».
2. Pulsar «Cargar datos de demostración».
3. Mostrar el Top 10 y la tendencia mensual; explicar que el ranking de
   inasistencias no mezcla enfermedades ni ART.
4. Mostrar el cuadro de vencimientos, incluyendo documentos vencidos y próximos
   a vencer en 30 días.
5. Entrar al ranking de Ausentismo para enseñar el detalle.
6. Volver al Resumen Ejecutivo y pulsar «Volver a datos reales».

## Alcance y limitaciones

Las simulaciones son ficticias, reproducibles y locales a la sesión. Las horas
equivalentes se estiman únicamente para jornadas conocidas. El dato ETC es
orientativo, **no equivale a una necesidad de contratación ni a un motivo de
sanción o despido**.

Las alertas aparecen dentro de la app. **No existe envío automático de WhatsApp**,
ni historial persistente de estos nuevos registros, ni autenticación efectiva.
La exigibilidad de libretas sanitarias debe validarse para cada puesto y
jurisdicción. No grabar ni publicar datos personales reales en videos.

## Pruebas

```powershell
git pull origin demo-v3
python -m pytest tests -q
python -m streamlit run app.py
```

El código de la lógica fue verificado con **17 pruebas unitarias exitosas**.
La interfaz completa requiere comprobación visual en el entorno local.
