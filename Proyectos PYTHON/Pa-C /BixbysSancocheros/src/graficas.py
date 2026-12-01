"""Gráficas de Aletheia Analytics (matplotlib). Se guardan como PNG en reportes/."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

AZUL = "#1A4E8A"
COLORES_SEMAFORO = {"Rojo": "#D64545", "Amarillo": "#E8B931", "Verde": "#3BA55D"}


def _guardar(fig, carpeta, nombre):
    os.makedirs(carpeta, exist_ok=True)
    ruta = os.path.join(carpeta, nombre)
    fig.tight_layout()
    fig.savefig(ruta, dpi=150)
    plt.close(fig)
    return ruta


def histograma_promedios(analizador, carpeta):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.hist(analizador.df["promedio"].dropna(), bins=30, color=AZUL, edgecolor="white")
    ax.axvline(4.0, color=COLORES_SEMAFORO["Rojo"], linestyle="--", label="Nota mínima (4.0)")
    ax.set_title("Distribución del promedio general")
    ax.set_xlabel("Promedio (escala 1.0 – 7.0)")
    ax.set_ylabel("Estudiantes")
    ax.legend()
    return _guardar(fig, carpeta, "01_histograma_promedios.png")


def reprobacion_por_asistencia(analizador, carpeta):
    tabla = analizador.tramos_asistencia()
    fig, ax = plt.subplots(figsize=(8, 4.5))
    barras = ax.bar(tabla.index.astype(str), tabla["reprobacion_%"], color=AZUL)
    ax.bar_label(barras, fmt="%.1f %%", padding=3)
    ax.set_title("Reprobación según tramo de asistencia")
    ax.set_xlabel("Asistencia anual")
    ax.set_ylabel("% de reprobados")
    return _guardar(fig, carpeta, "02_reprobacion_por_asistencia.png")


def semaforo(analizador, carpeta):
    conteo = analizador.conteo_semaforo()
    fig, ax = plt.subplots(figsize=(6, 4.5))
    barras = ax.bar(conteo.keys(), conteo.values(), color=[COLORES_SEMAFORO[k] for k in conteo])
    ax.bar_label(barras, labels=[f"{v:,}" for v in conteo.values()], padding=3)
    ax.set_title("Estudiantes por nivel de riesgo")
    ax.set_ylabel("Estudiantes")
    return _guardar(fig, carpeta, "03_semaforo_riesgo.png")


def dispersion_asistencia_promedio(analizador, carpeta):
    df = analizador.df.dropna(subset=["promedio", "asistencia"])
    muestra = df.sample(min(len(df), 5000), random_state=42)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for s, color in COLORES_SEMAFORO.items():
        parte = muestra[muestra["semaforo"] == s]
        ax.scatter(parte["asistencia"], parte["promedio"], s=6, alpha=0.4, color=color, label=s)
    ax.set_title(f"Asistencia vs. promedio (correlación r = {analizador.correlacion()})")
    ax.set_xlabel("Asistencia anual (%)")
    ax.set_ylabel("Promedio")
    ax.legend(markerscale=3)
    return _guardar(fig, carpeta, "04_asistencia_vs_promedio.png")


def reprobacion_por_dependencia(analizador, carpeta):
    tabla = analizador.tasas_por("dependencia")
    fig, ax = plt.subplots(figsize=(8, 4.5))
    barras = ax.barh(tabla.index, tabla["reprobacion_%"], color=AZUL)
    ax.bar_label(barras, fmt="%.1f %%", padding=3)
    ax.invert_yaxis()
    ax.set_title("Reprobación por tipo de establecimiento")
    ax.set_xlabel("% de reprobados")
    return _guardar(fig, carpeta, "05_reprobacion_por_dependencia.png")


def generar_todas(analizador, carpeta="reportes"):
    return [f(analizador, carpeta) for f in (histograma_promedios, reprobacion_por_asistencia,
                                             semaforo, dispersion_asistencia_promedio,
                                             reprobacion_por_dependencia)]
