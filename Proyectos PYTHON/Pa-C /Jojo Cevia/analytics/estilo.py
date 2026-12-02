"""Estilo comun de las graficas y utilidades de formato.

Usa los mismos colores y la misma forma de generar imagenes que
services/analisis_service.py, para que todas las graficas de la aplicacion
se vean iguales.
"""
import io
import math

import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.figure import Figure

# ----------------------------------------------------------------------
# Paleta de la identidad visual de GUMMY ERP (tonos del logo)
# ----------------------------------------------------------------------
NARANJA = "#FF6B00"
ROJO = "#D72638"
MORADO = "#7137C8"
DORADO = "#F2A900"
VERDE = "#2A9D8F"
GRIS = "#6B7280"
GRIS_CLARO = "#C7CBD1"
PALETA = [NARANJA, MORADO, ROJO, DORADO, VERDE, "#E76F51", "#8E7DBE", "#9CA3AF"]

# Escala de blanco a naranja para los mapas de calor
MAPA_NARANJA = LinearSegmentedColormap.from_list("gummy", ["#FFFFFF", "#FFD3B0", NARANJA, "#B34A00"])

MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
DIAS = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]


# ----------------------------------------------------------------------
# Figuras
# ----------------------------------------------------------------------
def nueva_figura(ancho: float = 7.0, alto: float = 3.6):
    """Crea una figura con un solo eje y el estilo de la aplicacion.

    Se usa Figure directamente (sin pyplot) porque pyplot guarda estado global
    y no es seguro cuando Flet atiende varias sesiones en el servidor web.
    """
    fig = Figure(figsize=(ancho, alto), dpi=110)
    ax = fig.add_subplot()
    aplicar_estilo(ax)
    return fig, ax


def aplicar_estilo(ax) -> None:
    """Quita bordes innecesarios y deja una cuadricula horizontal suave."""
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#D1D5DB")
    ax.tick_params(colors=GRIS, labelsize=8)
    ax.grid(axis="y", color="#EEEEEE")
    ax.set_axisbelow(True)


def a_png(fig) -> bytes:
    """Convierte la figura en bytes PNG; la vista los muestra con ft.Image(src=...)."""
    buffer = io.BytesIO()
    fig.tight_layout()
    fig.savefig(buffer, format="png", facecolor="white")
    return buffer.getvalue()


# ----------------------------------------------------------------------
# Formatos
# ----------------------------------------------------------------------
def formato_moneda(ax, eje: str = "y") -> None:
    """Muestra los valores de un eje como $1,234."""
    eje_obj = ax.yaxis if eje == "y" else ax.xaxis
    eje_obj.set_major_formatter(lambda v, _: f"${v:,.0f}")


def formato_valor(valor: float, columna: str) -> str:
    """Texto corto para etiquetas: moneda si la columna es de dinero."""
    if columna in ("ingresos", "ticket_promedio", "valor_inventario"):
        return f"${valor:,.0f}"
    return f"{valor:,.0f}"


def etiqueta_periodo(periodo: pd.Period) -> str:
    """Texto legible para un periodo de Pandas.

    Dia -> 25/09/17 · Semana -> Sem 25/09/17 · Mes -> Sep 2017
    Trimestre -> T3 2017 · Anio -> 2017
    """
    tipo = periodo.freqstr[0]  # "D", "W", "M", "Q" o "Y"
    if tipo == "D":
        return periodo.strftime("%d/%m/%y")
    if tipo == "W":
        return "Sem " + periodo.start_time.strftime("%d/%m/%y")
    if tipo == "M":
        return f"{MESES[periodo.month - 1]} {periodo.year}"
    if tipo == "Q":
        return f"T{periodo.quarter} {periodo.year}"
    return str(periodo.year)


def ejes_de_periodo(ax, etiquetas: list[str], max_etiquetas: int = 12) -> None:
    """Pone las etiquetas de periodo en el eje X sin que se encimen.

    Si hay mas de max_etiquetas periodos, solo se escribe una de cada k.
    """
    n = len(etiquetas)
    paso = max(1, math.ceil(n / max_etiquetas))
    ax.set_xticks(range(n))
    ax.set_xticklabels([e if i % paso == 0 else "" for i, e in enumerate(etiquetas)])
    if n > 6:
        ax.tick_params(axis="x", rotation=45)
