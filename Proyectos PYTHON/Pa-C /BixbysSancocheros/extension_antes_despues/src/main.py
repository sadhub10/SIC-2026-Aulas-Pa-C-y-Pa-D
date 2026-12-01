"""
ALETHEIA ANALYTICS — La verdad detrás de los datos académicos
¿Cambió el rendimiento escolar con la llegada de la tecnología a los hogares?

Proyecto Final del Módulo Python · Samsung Innovation Campus 2026 · Equipo Bixbys Sancocheros
Uso:  python src/main.py
"""
import json
import os

import pandas as pd

from graficas import generar_todas
from modelos import ComparadorTecnologia

RUTAS = {2007: "data/maule_2007.csv", 2019: "data/maule_2019.csv", 2025: "data/maule_2025.csv"}
pd.set_option("display.width", 140)

MENU = """
==============================================================
   ALETHEIA ANALYTICS · Antes y después de la tecnología
==============================================================
 1. Resumen de cada año (2007, 2019 y 2025)
 2. ¿Qué cambió entre 2007 y 2019? (ordenado por tamaño del cambio)
 3. Reprobación según la asistencia, por año
 4. Reprobación por nivel, género o zona, por año
 5. Estadísticas descriptivas del promedio (describe)
 6. Conclusión
 7. Generar y mostrar gráficas
 8. Exportar el resumen a JSON
 0. Salir
"""


def main():
    print("Cargando los tres años escolares...")
    comp = ComparadorTecnologia(RUTAS)
    print(comp)
    while True:
        print(MENU)
        opcion = input("Elige una opción: ").strip()
        if opcion == "0":
            print("¡Hasta pronto!")
            break
        elif opcion == "1":
            print(comp.tabla_resumen())
        elif opcion == "2":
            for c in comp.cambios():
                signo = "+" if c["diferencia"] > 0 else ""
                print(f"  {c['indicador']:<28} 2007: {c[2007]:>6}   2019: {c[2019]:>6}   "
                      f"cambio: {signo}{c['diferencia']} ({signo}{c['cambio_%']} %)")
        elif opcion == "3":
            print(comp.tabla_tramos())
        elif opcion == "4":
            columnas = {"1": "nivel", "2": "genero", "3": "zona"}
            eleccion = input("Agrupar por: 1) nivel  2) género  3) zona → ").strip()
            if eleccion in columnas:
                print(comp.tabla_por(columnas[eleccion]))
            else:
                print("Opción no válida.")
        elif opcion == "5":
            for anio, periodo in comp.periodos.items():
                print(f"\n{anio}:")
                print(periodo.df["promedio"].describe().round(2))
        elif opcion == "6":
            for linea in comp.conclusion():
                print(" •", linea)
        elif opcion == "7":
            os.makedirs("reportes", exist_ok=True)
            for nombre in generar_todas(comp, "reportes", mostrar=True):
                print("  Gráfica guardada: reportes/" + nombre)
        elif opcion == "8":
            os.makedirs("reportes", exist_ok=True)
            datos = {str(a): p.resumen() for a, p in comp.periodos.items()}
            with open("reportes/comparacion.json", "w", encoding="utf-8") as f:
                json.dump(datos, f, ensure_ascii=False, indent=2, default=float)
            print("  Resumen guardado en reportes/comparacion.json")
        else:
            print("Opción no válida.")
        input("\nPresiona Enter para continuar...")


if __name__ == "__main__":
    main()
