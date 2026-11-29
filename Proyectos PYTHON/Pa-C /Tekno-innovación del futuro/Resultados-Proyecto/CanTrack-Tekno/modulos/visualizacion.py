from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def _guardar(fig, ruta):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(ruta, dpi=160, bbox_inches="tight")
    plt.close(fig)


def generar_graficas(resultados_canasta, resultados_salarios, comparacion, directorio_salida):
    salida = Path(directorio_salida)
    salida.mkdir(parents=True, exist_ok=True)

    mensual = resultados_canasta["variaciones_mensuales"]
    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(mensual["fecha"], mensual["costo_balboas"], marker="o", linewidth=1.7)
    ax.set(title="Evolución mensual del costo total de la canasta básica",
           xlabel="Mes", ylabel="Costo (B/.)")
    ax.grid(True, alpha=0.25)
    _guardar(fig, salida / "01_evolucion_mensual_canasta.png")

    anual = resultados_canasta["resumen_anual"]
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(anual["año"].astype(str), anual["costo_promedio"])
    ax.set(title="Costo mensual promedio de la canasta por año",
           xlabel="Año", ylabel="Costo promedio (B/.)")
    ax.grid(axis="y", alpha=0.25)
    _guardar(fig, salida / "02_promedio_anual_canasta.png")

    categorias = resultados_canasta["categorias_mensuales"]
    if not categorias.empty:
        pivote = categorias.pivot_table(
            index="fecha", columns="categoria", values="costo_balboas", aggfunc="mean"
        )
        fig, ax = plt.subplots(figsize=(12, 6))
        for categoria in pivote.columns:
            ax.plot(pivote.index, pivote[categoria], linewidth=1.3, label=categoria)
        ax.set(title="Evolución mensual del costo por categoría",
               xlabel="Mes", ylabel="Costo registrado (B/.)")
        ax.grid(True, alpha=0.25)
        ax.legend(loc="center left", bbox_to_anchor=(1.01, 0.5), fontsize=8)
        _guardar(fig, salida / "03_evolucion_por_categoria.png")

    salarios = resultados_salarios["resumen_sector"]
    if not salarios.empty and "sueldo_medio_mensual" in salarios.columns:
        pivote = salarios.pivot_table(
            index="año", columns="sector", values="sueldo_medio_mensual"
        )
        fig, ax = plt.subplots(figsize=(11, 6))
        for sector in pivote.columns:
            ax.plot(pivote.index, pivote[sector], marker="o", linewidth=1.4, label=sector)
        ax.set(title="Evolución del sueldo medio mensual por sector",
               xlabel="Año", ylabel="Sueldo medio mensual (valor de la fuente)")
        ax.grid(True, alpha=0.25)
        ax.legend(loc="center left", bbox_to_anchor=(1.01, 0.5), fontsize=8)
        _guardar(fig, salida / "04_evolucion_salarios_por_sector.png")

    if not comparacion.empty:
        ultimo = int(comparacion["año"].max())
        datos = comparacion[comparacion["año"] == ultimo].sort_values(
            "porcentaje_salario_destinado_canasta", ascending=True
        )
        fig, ax = plt.subplots(figsize=(10, 6))
        ax.barh(datos["sector"], datos["porcentaje_salario_destinado_canasta"])
        ax.set(title=f"Porcentaje del sueldo medio destinado a la canasta ({ultimo})",
               xlabel="Porcentaje (%)", ylabel="Sector")
        ax.grid(axis="x", alpha=0.25)
        _guardar(fig, salida / "05_porcentaje_salario_canasta.png")
