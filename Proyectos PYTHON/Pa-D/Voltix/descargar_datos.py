"""Ejecuta la Sección 1. Correr desde la raíz del proyecto:
    python descargar_datos.py"""

from src.descarga import descargar_todas, guardar_csv

# Solo se ejecuta si corres este archivo directamente, no si lo importan
if __name__ == "__main__":
    df = descargar_todas()
    guardar_csv(df)