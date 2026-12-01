"""
Gráficas de resultados para la presentación (en español, formato numérico de Panamá:
punto decimal y coma de miles). Paleta validada para daltonismo: azul #3A5BD9 y naranja #D2601F.

Uso:  python src/graficas_resultados.py [ruta_csv] [carpeta_salida]
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Patch
from matplotlib.ticker import FuncFormatter, MaxNLocator

from modelos import AnalizadorRendimiento

AZUL, NARANJA = "#3A5BD9", "#D2601F"
SEMAFORO = ["#C93C3C", "#E0A526", "#2E9150"]
plt.rcParams.update({"font.family": ["Arial", "Liberation Sans", "DejaVu Sans"], "font.size": 15,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#BFBFBF",
                     "axes.labelcolor": "#404040", "xtick.color": "#404040", "ytick.color": "#404040"})


def pct(v):
    return f"{v:.1f} %"


def tasa_reprobacion(serie):
    return (serie == "Reprobado").mean() * 100


def g1_asistencia(df, salida):
    # Los retirados no tienen asistencia comparable: se dejan fuera de esta gráfica.
    d = df[df.situacion_final != "Retirado"].copy()
    etiquetas = ["Menos de 70 %", "70–79 %", "80–84 %", "85–89 %", "90–94 %", "95–100 %"]
    d["tramo"] = pd.cut(d.asistencia, bins=[0, 70, 80, 85, 90, 95, 100.1], labels=etiquetas, right=False)
    t = d.groupby("tramo", observed=False).situacion_final.apply(tasa_reprobacion)
    fig, ax = plt.subplots(figsize=(9, 4.1))
    barras = ax.bar(etiquetas, t.values, color=[NARANJA] * 3 + [AZUL] * 3, width=0.62)
    for b, v in zip(barras, t.values):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.4, pct(v), ha="center", va="bottom", color="#222222")
    ax.set_ylabel("Estudiantes que reprobaron (%)")
    ax.set_xlabel("Asistencia anual")
    ax.set_ylim(0, t.max() * 1.18)
    ax.yaxis.grid(True, color="#E5E5E5")
    ax.set_axisbelow(True)
    ax.legend(handles=[Patch(color=NARANJA, label="Bajo el mínimo de 85 %"), Patch(color=AZUL, label="85 % o más")],
              frameon=False, loc="upper center")
    fig.tight_layout()
    fig.savefig(os.path.join(salida, "g1_reprobacion_asistencia.png"), dpi=200, facecolor="white")
    plt.close(fig)
    return t


def g2_semaforo(analizador, salida):
    c = analizador.conteo_semaforo()
    total = sum(c.values())
    etiquetas = ["Rojo: riesgo alto", "Amarillo: riesgo medio", "Verde: sin alerta"]
    valores = [c["Rojo"], c["Amarillo"], c["Verde"]]
    fig, ax = plt.subplots(figsize=(9, 4.1))
    barras = ax.barh(etiquetas[::-1], valores[::-1], color=SEMAFORO[::-1], height=0.62)
    for b, v in zip(barras, valores[::-1]):
        ax.text(v + total * 0.01, b.get_y() + b.get_height() / 2, f"{v:,}  ({pct(100 * v / total)})", va="center", color="#222222")
    ax.set_xlim(0, max(valores) * 1.32)
    ax.set_xlabel("Número de estudiantes")
    ax.xaxis.grid(True, color="#E5E5E5")
    ax.set_axisbelow(True)
    ax.xaxis.set_major_locator(MaxNLocator(5))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, p: f"{int(x):,}"))
    fig.tight_layout()
    fig.savefig(os.path.join(salida, "g2_semaforo.png"), dpi=200, facecolor="white")
    plt.close(fig)
    return c


def g3_nivel_dependencia(df, salida):
    nivel = df.groupby("nivel").situacion_final.apply(tasa_reprobacion).sort_values()
    dependencia = df.groupby("dependencia").situacion_final.apply(tasa_reprobacion).sort_values()
    nombres = {"Media técnico-profesional": "Media técnico-\nprofesional", "Media científico-humanista": "Media científico-\nhumanista",
               "Particular subvencionado": "Particular\nsubvencionado", "Servicio Local (SLEP)": "Servicio Local\n(SLEP)",
               "Adm. delegada": "Administración\ndelegada", "Particular pagado": "Particular\npagado"}
    fig, ejes = plt.subplots(1, 2, figsize=(9.6, 4.3), gridspec_kw={"width_ratios": [1, 1.25]})
    for ax, s, titulo in [(ejes[0], nivel, "Por nivel de enseñanza"), (ejes[1], dependencia, "Por tipo de establecimiento")]:
        colores = [NARANJA if i == len(s) - 1 else AZUL for i in range(len(s))]
        barras = ax.barh([nombres.get(k, k) for k in s.index], s.values, color=colores, height=0.6)
        for b, v in zip(barras, s.values):
            ax.text(v + s.max() * 0.03, b.get_y() + b.get_height() / 2, pct(v), va="center", fontsize=14, color="#222222")
        ax.set_xlim(0, s.max() * 1.35)
        ax.set_title(titulo, fontsize=16, color="#222222", loc="left")
        ax.set_xlabel("Reprobación (%)")
        ax.tick_params(axis="y", labelsize=13.5)
    fig.tight_layout()
    fig.savefig(os.path.join(salida, "g3_nivel_dependencia.png"), dpi=200, facecolor="white")
    plt.close(fig)
    return nivel, dependencia


if __name__ == "__main__":
    ruta = sys.argv[1] if len(sys.argv) > 1 else os.path.join("data", "rendimiento_estudiantes.csv")
    salida = sys.argv[2] if len(sys.argv) > 2 else "reportes"
    os.makedirs(salida, exist_ok=True)
    analizador = AnalizadorRendimiento(ruta)
    print(g1_asistencia(analizador.df, salida))
    print(g2_semaforo(analizador, salida))
    print(g3_nivel_dependencia(analizador.df, salida))
