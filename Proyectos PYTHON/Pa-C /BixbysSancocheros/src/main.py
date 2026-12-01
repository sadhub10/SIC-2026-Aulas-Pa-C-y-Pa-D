"""
ALETHEIA ANALYTICS — La verdad detrás de los datos académicos
Sistema de análisis y alerta temprana del rendimiento académico.

Proyecto Final del Módulo Python · Samsung Innovation Campus 2026 · Equipo Bixbys Sancocheros

Uso:
    python src/main.py                         (usa data/rendimiento_estudiantes.csv)
    python src/main.py ruta/a/otro_archivo.csv
"""
import os
import sys

import pandas as pd

from estructuras import PilaHistorial
from graficas import generar_todas
from modelos import AnalizadorRendimiento

RUTA_POR_DEFECTO = os.path.join("data", "rendimiento_estudiantes.csv")
CARPETA_REPORTES = "reportes"

pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 10)

MENU = """
========================================================
        ALETHEIA ANALYTICS · Rendimiento académico
========================================================
 1. Resumen general del grupo
 2. Estadísticas descriptivas (describe)
 3. Reprobación por tramo de asistencia
 4. Reprobación por dependencia, género, zona o nivel
 5. Semáforo de riesgo y validación de la alerta
 6. Top 10 estudiantes con mayor riesgo
 7. Buscar estudiante por ID
 8. Atender la siguiente alerta (cola)
 9. Establecimientos con más alertas
10. Generar gráficas
11. Exportar alertas (CSV) y reporte (JSON)
12. Ver últimas acciones
 0. Salir
"""


def pedir_opcion():
    try:
        return int(input("Elige una opción: "))
    except ValueError:
        return -1


def imprimir_dict(d):
    for clave, valor in d.items():
        print(f"  {clave.replace('_', ' ').capitalize():<32} {valor}")


def main():
    ruta = sys.argv[1] if len(sys.argv) > 1 else RUTA_POR_DEFECTO
    if not os.path.exists(ruta):
        print(f"No se encontró {ruta}. Prepara el dataset con src/preparar_datos.py")
        return
    print("Cargando datos y clasificando estudiantes...")
    analizador = AnalizadorRendimiento(ruta)
    historial = PilaHistorial()
    print(analizador)

    while True:
        print(MENU)
        op = pedir_opcion()
        if op == 0:
            print("¡Hasta pronto!")
            break
        elif op == 1:
            imprimir_dict(analizador.resumen_general())
        elif op == 2:
            print(analizador.describir())
        elif op == 3:
            print(analizador.tramos_asistencia())
        elif op == 4:
            opciones = {"1": "dependencia", "2": "genero", "3": "zona", "4": "nivel"}
            eleccion = input("Agrupar por: 1) dependencia 2) género 3) zona 4) nivel → ")
            columna = opciones.get(eleccion.strip())
            if columna:
                print(analizador.tasas_por(columna))
            else:
                print("Opción no válida.")
        elif op == 5:
            print("Semáforo:")
            imprimir_dict(analizador.conteo_semaforo())
            print("\n¿La asistencia avisa a tiempo? (asistencia < 90 %)")
            imprimir_dict(analizador.validar_alerta_asistencia())
        elif op == 6:
            for i, e in enumerate(analizador.top_riesgo(10), start=1):
                print(f"{i:>2}. {e}")
        elif op == 7:
            id_buscado = input("ID del estudiante: ")
            if analizador.existe(id_buscado):
                print(analizador.buscar(id_buscado))
            else:
                print("No existe un estudiante con ese ID.")
        elif op == 8:
            e = analizador.atender_siguiente_alerta()
            print(e if e else "No quedan alertas pendientes.")
            print(analizador.cola_alertas)
        elif op == 9:
            for nombre, total, pct in analizador.ranking_establecimientos():
                print(f"  {pct:>5.1f} % en rojo · {total:>5} estudiantes · {nombre}")
        elif op == 10:
            for ruta_png in generar_todas(analizador, CARPETA_REPORTES):
                print("  Gráfica guardada:", ruta_png)
        elif op == 11:
            os.makedirs(CARPETA_REPORTES, exist_ok=True)
            n = analizador.exportar_alertas(os.path.join(CARPETA_REPORTES, "alertas_estudiantes.csv"))
            analizador.exportar_reporte_json(os.path.join(CARPETA_REPORTES, "reporte_resumen.json"))
            print(f"  {n:,} alertas exportadas y reporte JSON guardado en {CARPETA_REPORTES}/")
        elif op == 12:
            print("  Últimas acciones (de la más reciente a la más antigua):", historial.listar() or "ninguna")
        else:
            print("Opción no válida.")
            continue
        historial.push(op)
        input("\nPresiona Enter para continuar...")


if __name__ == "__main__":
    main()
