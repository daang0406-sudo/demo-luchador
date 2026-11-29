# -*- coding: utf-8 -*-
"""Validador de integridad de archivos sin imprimir datos personales."""

from pathlib import Path
import sys

from rrhh_integracion import leer_fuentes_contador

CARPETA = Path(__file__).resolve().parent / "data"


def main():
    print("Validación inicial de fuentes RR.HH. — El Luchador")
    print("Carpeta:", CARPETA)
    if not CARPETA.is_dir():
        print("ERROR: No existe la carpeta data/")
        return 1
    if not (CARPETA / "sueldos.xlsx").is_file():
        print("ERROR: Falta data/sueldos.xlsx, requerida por app.py")
        return 1
    info = leer_fuentes_contador(CARPETA)
    print("Archivos complementarios detectados:", len(info["archivos"]), "/ 5")
    for nombre in info["archivos"]:
        print("   -", nombre)
    for nombre, etiqueta in (
        ("legajos", "Legajos de origen"),
        ("legajos_borrador", "Legajos de borradores"),
        ("novedades", "Novedades mensuales"),
        ("liquidaciones", "Liquidaciones borrador"),
        ("faecys", "Referencias FAECYS"),
        ("escalas", "Escalas Comercio"),
        ("inconsistencias", "Alertas de conciliación"),
    ):
        print(f"{etiqueta}: {len(info[nombre])} registros")
    for warning in info["advertencias"]:
        print("ADVERTENCIA:", warning)
    if len(info["archivos"]) < 5 or any(info[x].empty for x in ("legajos", "novedades", "liquidaciones", "escalas")):
        print("REVISAR: Algunas fuentes no se cargaron o faltan archivos.")
        return 1
    print("VALIDACIÓN OK: lectura inicial de fuentes completada.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
