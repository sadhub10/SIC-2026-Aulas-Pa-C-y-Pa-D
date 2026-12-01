"""
Gráficas de la comparación (matplotlib + seaborn, como en el capítulo 4).
Se usan gráficas de líneas: plt.figure, plt.plot, plt.title, plt.xlabel, plt.ylabel,
plt.legend y plt.show. Con plt.savefig se guardan como imagen para la presentación.
"""
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
AZUL, NARANJA, VERDE = "#3A5BD9", "#D2601F", "#2E9150"
COLORES_ANIO = {2007: NARANJA, 2019: AZUL, 2025: VERDE}


def _terminar(nombre, carpeta, mostrar):
    plt.tight_layout()
    plt.savefig(f"{carpeta}/{nombre}", dpi=200, facecolor="white")
    if mostrar:
        plt.show()
    plt.close()


def evolucion(comparador, carpeta="reportes", mostrar=False):
    anios = list(comparador.periodos.keys())
    reprob = [comparador.periodos[a].resumen()["Reprobación (%)"] for a in anios]
    cronica = [comparador.periodos[a].resumen()["Inasistencia crónica (%)"] for a in anios]
    plt.figure(figsize=(9, 4.6))
    plt.plot(anios, reprob, marker="o", linewidth=3, color=NARANJA, label="Reprobación")
    plt.plot(anios, cronica, marker="o", linewidth=3, color=AZUL, label="Inasistencia crónica (menos de 90 %)")
    for x, y in zip(anios, reprob):
        plt.text(x, y + 1, f"{y:.1f} %", ha="center", fontsize=12)
    for x, y in zip(anios, cronica):
        plt.text(x, y + 1, f"{y:.1f} %", ha="center", fontsize=12)
    plt.xticks(anios, ["2007\nAntes", "2019\nDespués", "2025\nHoy"])
    plt.ylim(0, max(cronica) * 1.25)
    plt.title("Antes y después de la tecnología en los hogares")
    plt.xlabel("Año escolar")
    plt.ylabel("Porcentaje de estudiantes (%)")
    plt.legend()
    _terminar("c1_evolucion.png", carpeta, mostrar)


def tramos(comparador, carpeta="reportes", mostrar=False):
    tabla = comparador.tabla_tramos()
    etiquetas = ["Menos de 70 %", "70 a 84 %", "85 a 89 %", "90 a 94 %", "95 a 100 %"]
    plt.figure(figsize=(9, 4.6))
    for anio in tabla.columns:
        plt.plot(etiquetas, tabla[anio].values, marker="o", linewidth=3,
                 color=COLORES_ANIO[anio], label=f"{anio}")
    plt.title("Reprobación según la asistencia, en cada año")
    plt.xlabel("Asistencia anual")
    plt.ylabel("Estudiantes que reprobaron (%)")
    plt.legend(title="Año")
    _terminar("c2_reprobacion_por_asistencia.png", carpeta, mostrar)


def niveles(comparador, carpeta="reportes", mostrar=False):
    tabla = comparador.tabla_por("nivel")
    anios = list(tabla.columns)
    colores = [AZUL, NARANJA, VERDE]
    plt.figure(figsize=(9, 4.6))
    for i, nivel in enumerate(tabla.index):
        plt.plot(anios, tabla.loc[nivel].values, marker="o", linewidth=3,
                 color=colores[i], label=nivel)
    plt.xticks(anios, ["2007\nAntes", "2019\nDespués", "2025\nHoy"])
    plt.title("Reprobación por nivel de enseñanza")
    plt.xlabel("Año escolar")
    plt.ylabel("Estudiantes que reprobaron (%)")
    plt.legend()
    _terminar("c3_reprobacion_por_nivel.png", carpeta, mostrar)


def generar_todas(comparador, carpeta="reportes", mostrar=False):
    evolucion(comparador, carpeta, mostrar)
    tramos(comparador, carpeta, mostrar)
    niveles(comparador, carpeta, mostrar)
    return ["c1_evolucion.png", "c2_reprobacion_por_asistencia.png", "c3_reprobacion_por_nivel.png"]
