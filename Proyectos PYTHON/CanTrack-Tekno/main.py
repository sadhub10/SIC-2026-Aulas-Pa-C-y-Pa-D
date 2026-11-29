from pathlib import Path
import pandas as pd

from modulos.carga_datos import cargar_datos
from modulos.limpieza_datos import (
    limpiar_canasta_detallada, limpiar_totales_canasta, transformar_salarios
)
from modulos.analisis_canasta import analizar_canasta
from modulos.analisis_salarios import analizar_salarios, comparar_canasta_salarios
from modulos.visualizacion import generar_graficas

BASE_DIR = Path(__file__).resolve().parent
DATOS_DIR = BASE_DIR / "datos"
RESULTADOS_DIR = BASE_DIR / "resultados"


def guardar_csv(df, ruta):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(ruta, index=False, encoding="utf-8-sig")


def crear_informe(canasta, salarios, comparacion, ruta):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    anual = canasta["resumen_anual"].sort_values("año")
    lineas = [
        "RESUMEN DE EJECUCIÓN",
        "Proyecto: Canasta básica y salarios",
        "",
        "CANASTA BÁSICA",
    ]

    if not anual.empty:
        primero, ultimo = anual.iloc[0], anual.iloc[-1]
        lineas.extend([
            f"Período: {int(primero['año'])} a {int(ultimo['año'])}",
            f"Costo mensual promedio en {int(primero['año'])}: B/. {primero['costo_promedio']:.2f}",
            f"Costo mensual promedio en {int(ultimo['año'])}: B/. {ultimo['costo_promedio']:.2f}",
        ])
        if pd.notna(ultimo["variacion_anual_pct"]):
            lineas.append(
                f"Variación del promedio anual frente al año anterior: "
                f"{ultimo['variacion_anual_pct']:.2f}%"
            )
        lineas.append("")

    lineas.extend([
        "SALARIOS",
        "La fuente salarial contiene cantidad de empleados, monto mensual de sueldos",
        "y sueldo medio mensual anual por sector.",
        "",
        "COMPARACIÓN",
    ])
    if not comparacion.empty:
        anio = int(comparacion["año"].max())
        comp = comparacion[comparacion["año"] == anio]
        menor = comp.sort_values("porcentaje_salario_destinado_canasta").iloc[0]
        mayor = comp.sort_values("porcentaje_salario_destinado_canasta").iloc[-1]
        lineas.extend([
            f"Año más reciente coincidente: {anio}",
            f"Menor proporción del sueldo medio destinada a la canasta: "
            f"{menor['sector']} ({menor['porcentaje_salario_destinado_canasta']:.2f}%).",
            f"Mayor proporción del sueldo medio destinada a la canasta: "
            f"{mayor['sector']} ({mayor['porcentaje_salario_destinado_canasta']:.2f}%).",
            "La comparación es descriptiva: no representa por sí sola el presupuesto",
            "ni la capacidad adquisitiva de todos los hogares.",
            "",
        ])

    rec = canasta["reconciliacion"]
    lineas.extend([
        "CONTROL DE CALIDAD",
        f"Meses revisados: {len(rec)}",
        f"Meses con diferencias categoría-total superiores a B/. 0.05: "
        f"{int(rec['alerta_diferencia_categoria_total'].sum())}",
        f"Meses con categorías ausentes respecto al catálogo observado: "
        f"{int(rec['alerta_categorias_ausentes'].sum())}",
        "Las discrepancias se conservan como alertas y no se corrigen automáticamente.",
    ])
    ruta.write_text("\n".join(lineas), encoding="utf-8")


def main():
    print("=" * 68)
    print("ANÁLISIS DE LA CANASTA BÁSICA Y LOS SALARIOS")
    print("=" * 68)

    datos = cargar_datos(DATOS_DIR)

    detalle = limpiar_canasta_detallada(datos["dataset_analisis"])
    totales = limpiar_totales_canasta(datos["total"])
    salarios_largos = transformar_salarios(datos["salarios"])

    canasta = analizar_canasta(detalle, totales)
    salarios = analizar_salarios(salarios_largos)
    comparacion = comparar_canasta_salarios(
        canasta["resumen_anual"], salarios["resumen_sector"]
    )

    tablas = RESULTADOS_DIR / "tablas"
    guardar_csv(canasta["variaciones_mensuales"], tablas / "variaciones_mensuales_canasta.csv")
    guardar_csv(canasta["resumen_anual"], tablas / "resumen_anual_canasta.csv")
    guardar_csv(canasta["categorias_mensuales"], tablas / "costos_mensuales_por_categoria.csv")
    guardar_csv(canasta["resumen_productos"], tablas / "resumen_costos_por_producto.csv")
    guardar_csv(canasta["reconciliacion"], tablas / "control_calidad_canasta.csv")
    guardar_csv(salarios_largos, tablas / "salarios_formato_largo.csv")
    guardar_csv(salarios["resumen_sector"], tablas / "resumen_salarios_por_sector.csv")
    guardar_csv(comparacion, tablas / "comparacion_canasta_salario.csv")

    generar_graficas(canasta, salarios, comparacion, RESULTADOS_DIR / "graficas")
    crear_informe(
        canasta, salarios, comparacion,
        RESULTADOS_DIR / "informes" / "resumen_ejecucion.txt"
    )

    print(f"Registros de canasta detallada: {len(detalle):,}")
    print(f"Registros de costo total mensual: {len(totales):,}")
    print(f"Registros salariales (formato largo): {len(salarios_largos):,}")
    print(f"Resultados guardados en: {RESULTADOS_DIR}")
    print("Proceso finalizado.")


if __name__ == "__main__":
    main()
