# Actualización modular RR.HH. — El Luchador

## Qué contiene

- `app.py`: demo original de Streamlit con menú extendido, legajos enriquecidos y calendario con simulación opcional.
- `rrhh_integracion.py`: importadores de los cinco Excel complementarios, conciliación por DNI y razón social, alertas de inconsistencias y vinculación de NOVEDADES.
- `rrhh_paneles.py`: pantallas de conciliación, ausentismo, liquidaciones de octubre y escalas salariales.
- `validar_fuentes.py`: revisión de la existencia y lectura de datos de origen. No imprime nombres, DNI, CUIL ni sueldos.
- `requirements.txt`: dependencias Python.
- `.gitignore`: evita agregar accidentalmente archivos personales de `data/` a futuros commits.

## Instalación (Windows PowerShell)

Ubícate en `D:\Proyectos\El Luchador\demo`:

```powershell
# Conservar un respaldo local del archivo anterior:
Copy-Item .\app.py .\app.py.antes-integracion.bak -Force

# Descomprimir el ZIP descargado en la raíz del repositorio.
# Ajusta la ubicación del ZIP si tu navegador lo guardó en otra carpeta:
Expand-Archive "$env:USERPROFILE\Downloads\el_luchador_rrhh_modular.zip" -DestinationPath . -Force

# Instalar dependencias con el intérprete activo:
python -m pip install -r requirements.txt

# Verificar que estén las hojas esperadas y que se puedan leer:
python validar_fuentes.py

# Ejecutar la demo:
python -m streamlit run app.py
```

El ZIP no incluye los Excel confidenciales. Consérvalos localmente en `data/`:

```text
demo/
  app.py
  rrhh_integracion.py
  rrhh_paneles.py
  validar_fuentes.py
  requirements.txt
  .gitignore
  data/
    sueldos.xlsx
    2026.00.Legajos y Categorias (IL COMMENDATORE).xlsx
    2026.00.Legajos y Categorias (MISION).xlsx
    2026.10 - Sueldos IL COMMENDATORI (BORRADOR).xlsx
    2026.10 - Sueldos MISION (BORRADOR).xlsx
    Comercio - Categoría.xlsx
```

## Qué datos sí utiliza

| Origen | Hoja | Uso |
|---|---|---|
| Legajos origen (Misión/Il Commendatore) | `Legajos` | CUIL, DNI, fecha de alta/baja, categoría, contrato y obra social |
| Sueldos borrador por empresa | `NOVEDADES` | Cantidades de enfermedad, ausencias, feriados, vacaciones y horas extra, **sin días específicos** |
| Sueldos borrador por empresa | `Liq_Mes` | Neto, descuentos y componentes de la liquidación de **octubre de 2026**, sin recalcular |
| Sueldos borrador por empresa | `FAECYS` | Categorías y escalas mensuales de referencia |
| Comercio - Categoría | `Categorías y remuneraciones` | Tabla mensual complementaria de categorías |

**No se importan automáticamente** hojas ocultas de asistencia o `Importes Pagar` ni auxiliares `DATOS-BAJAS`, debido a su carácter histórico, su estructura particular y errores de referencia detectados previamente.

## Reglas de calidad y limitaciones

- Las identidades se relacionan **solamente por DNI + razón social**, y únicamente cuando existe un match único. No se fusionan por nombres.
- Las fechas de ingreso se completan únicamente en coincidencias verificadas y si faltaban en la planilla operativa. Fechas discrepantes requieren revisión, no sobrescritura.
- Los trabajadores del contador que no estén en `sueldos.xlsx` **no se suman** al total operativo.
- El estado «sin baja informada» no equivale a empleo activo confirmado.
- `Central` se interpreta provisionalmente como `Entrada` y `R26` como `Ruta 26`. Las diferencias se muestran para validación.
- Las novedades mensuales **no se insertan en el calendario como fechas diarias** porque los Excel solo aportan cantidades.
- Se habilita registro manual de enfermedad, inasistencia, ART y otras licencias con fechas y control de documento; los registros permanecen solo en la sesión.
- El calendario **no simula horarios de forma predeterminada**: presenta «Sin registro» hasta que un responsable confirme jornadas. Se puede habilitar una simulación opcional.
- Las liquidaciones se muestran como **borradores**, con fórmulas almacenadas en origen que no han sido auditadas. No se emite un recibo ni se determina cumplimiento legal o deuda fiscal.
- El selector de rol de la demo **no implementa autenticación** y los datos de `st.session_state` no son una base segura persistente. No poner la demo con nóminas reales en un servidor público.

## Seguridad de GitHub

En un repositorio **público**, no subir los Excel de trabajadores, nóminas, DNI o CUIL. El `.gitignore` solo protege archivos que **todavía no estén bajo seguimiento de Git**. Ejecuta:

```powershell
git ls-files data
```

Si los Excel ya aparecen como controlados por Git, retíralos del índice antes de un commit (sin borrarlos del disco local):

```powershell
git rm --cached -- "data/sueldos.xlsx"
```

Repite el comando por cada archivo privado que figure en `git ls-files data`. Si ya se publicaron archivos privados en commits anteriores, **retirarlos del último commit no borra el historial**: cambia la visibilidad del repositorio y gestiona la eliminación del historial y las copias públicas con un procedimiento específico.

### Sobre el PDF salarial

`info de sueldos en argentina.pdf` es material de consulta sobre noviembre de 2026. Se mantiene fuera de la importación automática porque no es una liquidación individual ni acredita por sí mismo las escalas vigentes de cada categoría. Antes de implementar cálculos legales de remuneración o ART, confirmar el convenio, acuerdos y reglas aplicables.
