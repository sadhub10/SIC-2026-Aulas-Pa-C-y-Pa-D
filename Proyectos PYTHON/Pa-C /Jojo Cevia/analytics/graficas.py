"""Graficas de Matplotlib listas para mostrarse en las vistas de Flet.

Cada funcion devuelve los bytes de una imagen PNG, o None si no hay datos.
En la vista se muestran con el componente que ya existe:

    from views.componentes import imagen_grafica
    imagen_grafica(grafica_tendencia("Mes"))   # None -> mensaje "Aún no hay datos..."

Graficas de lineas de tiempo (comparaciones):
    grafica_tendencia            valor real + media movil + recta de tendencia
    grafica_comparacion_grupos   una linea por categoria / producto / estado...
    grafica_comparacion_anual    una linea por anio sobre los 12 meses
    grafica_variacion            barras verdes/rojas del cambio contra el periodo anterior
    grafica_acumulada            avance acumulado
    grafica_entradas_salidas     entradas vs salidas de inventario
    grafica_evolucion_stock      stock de un producto vs su stock minimo
    grafica_clientes_nuevos      clientes nuevos vs recurrentes

Otras:
    grafica_pareto               analisis ABC (barras + % acumulado)
    grafica_mapa_calor           ventas por dia de la semana y hora
    grafica_dia_semana           promedio por dia de la semana
    grafica_distribucion_tickets histograma del importe por venta
    grafica_top_clientes / grafica_ubicacion / grafica_vendedores   barras horizontales
"""
import pandas as pd

from analytics import clientes as an_clientes
from analytics import patrones
from analytics import productos as an_productos
from analytics import series_tiempo as st
from analytics.estilo import (DORADO, GRIS, GRIS_CLARO, MAPA_NARANJA, MORADO, NARANJA, PALETA, ROJO, VERDE,
                              a_png, ejes_de_periodo, formato_moneda, formato_valor, nueva_figura)

# Texto del eje Y segun la columna analizada
TITULOS_EJE = {"ingresos": "Ingresos ($)", "ventas": "Número de ventas", "unidades": "Unidades vendidas",
               "ticket_promedio": "Ticket promedio ($)"}

# Nombre del periodo en singular y plural, por codigo de Pandas
NOMBRES_PERIODO = {"D": ("día", "días"), "W": ("semana", "semanas"), "M": ("mes", "meses"),
                   "Q": ("trimestre", "trimestres"), "Y": ("año", "años")}


def _eje_y(ax, columna: str) -> None:
    """Pone el titulo del eje Y y el formato de moneda cuando corresponde."""
    ax.set_ylabel(TITULOS_EJE.get(columna, columna), color=GRIS, fontsize=8)
    if columna in ("ingresos", "ticket_promedio"):
        formato_moneda(ax)


def _leyenda(ax, **kwargs) -> None:
    ax.legend(frameon=False, fontsize=8, **kwargs)


# ======================================================================
# Lineas de tiempo
# ======================================================================
def grafica_tendencia(periodo: str = "Mes", columna: str = "ingresos", ventana: int = 3,
                      desde=None, hasta=None):
    """Valor real, media movil y recta de tendencia en la misma linea de tiempo.

    - Linea solida: lo que realmente se vendio en cada periodo.
    - Linea discontinua: media movil de 'ventana' periodos (quita el "ruido").
    - Linea punteada: tendencia lineal; la leyenda indica cuanto sube/baja por periodo.
    """
    tabla = st.serie_ventas(periodo, desde, hasta)
    if tabla.empty:
        return None
    tabla = st.agregar_media_movil(tabla, columna, ventana)
    tabla, pendiente = st.agregar_tendencia(tabla, columna)

    singular, plural = NOMBRES_PERIODO[st.codigo_periodo(periodo)]
    fig, ax = nueva_figura(7.5, 3.6)
    x = range(len(tabla))
    ax.plot(x, tabla[columna], color=NARANJA, marker="o", markersize=4, linewidth=2, label="Real")
    ax.fill_between(x, tabla[columna], color=NARANJA, alpha=0.08)
    ax.plot(x, tabla["media_movil"], color=MORADO, linestyle="--", linewidth=1.8,
            label=f"Media móvil ({ventana} {plural if ventana > 1 else singular})")
    signo = "+" if pendiente >= 0 else "−"
    ax.plot(x, tabla["tendencia"], color=GRIS, linestyle=":", linewidth=1.5,
            label=f"Tendencia ({signo}{formato_valor(abs(pendiente), columna)} por {singular})")
    ejes_de_periodo(ax, list(tabla["etiqueta"]))
    _eje_y(ax, columna)
    _leyenda(ax, loc="upper left")
    return a_png(fig)


def grafica_comparacion_grupos(grupo: str = "categoria", periodo: str = "Mes", columna: str = "ingresos",
                               top: int = 5, desde=None, hasta=None):
    """Una linea por grupo para comparar como evoluciona cada uno en el tiempo.

    grupo: "categoria", "producto", "cliente", "ciudad", "estado" o "vendedor".
    Solo se dibujan los 'top' grupos mas grandes; el resto va en "Otros" (gris).
    """
    tabla = st.serie_por_grupo(grupo, periodo, columna, top, desde, hasta)
    grupos = [c for c in tabla.columns if c not in ("periodo", "etiqueta")]
    if tabla.empty or not grupos:
        return None

    fig, ax = nueva_figura(7.5, 3.8)
    x = range(len(tabla))
    for i, nombre in enumerate(grupos):
        color = GRIS_CLARO if nombre == "Otros" else PALETA[i % len(PALETA)]
        ax.plot(x, tabla[nombre], color=color, marker="o", markersize=3, linewidth=1.8, label=nombre)
    ejes_de_periodo(ax, list(tabla["etiqueta"]))
    _eje_y(ax, columna)
    # Leyenda a la derecha para no tapar las lineas
    _leyenda(ax, loc="center left", bbox_to_anchor=(1, 0.5))
    return a_png(fig)


def grafica_comparacion_anual(columna: str = "ingresos"):
    """Una linea por anio sobre los meses Ene..Dic (comparacion anio contra anio).

    Permite ver si, por ejemplo, marzo de 2018 vendio mas que marzo de 2017.
    Los meses sin datos de un anio no se dibujan (no se fuerzan a 0).
    """
    tabla = st.comparar_anios(columna)
    anios = [c for c in tabla.columns if c != "mes"]
    if tabla.empty or not anios:
        return None

    fig, ax = nueva_figura(7.5, 3.6)
    for i, anio in enumerate(anios):
        ax.plot(range(12), tabla[anio], color=PALETA[i % len(PALETA)], marker="o", markersize=4,
                linewidth=2, label=str(anio))
    ax.set_xticks(range(12))
    ax.set_xticklabels(tabla["mes"])
    _eje_y(ax, columna)
    _leyenda(ax, loc="upper left")
    return a_png(fig)


def grafica_variacion(periodo: str = "Mes", columna: str = "ingresos", desde=None, hasta=None):
    """Barras con el cambio % contra el periodo anterior: verde si sube, rojo si baja.

    El primer periodo (sin anterior) y los que vienen de 0 no tienen barra.
    """
    tabla = st.variacion_entre_periodos(periodo, columna, desde, hasta)
    if tabla.empty or tabla["variacion_pct"].isna().all():
        return None

    fig, ax = nueva_figura(7.5, 3.4)
    valores = tabla["variacion_pct"].fillna(0)
    colores = [VERDE if v >= 0 else ROJO for v in valores]
    ax.bar(range(len(tabla)), valores, color=colores, width=0.65)
    ax.axhline(0, color=GRIS, linewidth=0.8)
    # Etiqueta con el % encima (o debajo) de cada barra que tenga dato
    for i, v in enumerate(tabla["variacion_pct"]):
        if pd.notna(v):
            ax.text(i, v, f"{v:+.0f}%", ha="center", va="bottom" if v >= 0 else "top", fontsize=7, color=GRIS)
    ejes_de_periodo(ax, list(tabla["etiqueta"]))
    ax.set_ylabel(f"Variación de {columna} (%)", color=GRIS, fontsize=8)
    ax.yaxis.set_major_formatter(lambda v, _: f"{v:+.0f}%")
    return a_png(fig)


def grafica_acumulada(periodo: str = "Mes", columna: str = "ingresos", desde=None, hasta=None):
    """Area con el total acumulado: muestra el avance y en que periodos se acelera."""
    tabla = st.serie_acumulada(periodo, columna, desde, hasta)
    if tabla.empty:
        return None
    fig, ax = nueva_figura(7.5, 3.4)
    x = range(len(tabla))
    ax.plot(x, tabla["acumulado"], color=MORADO, linewidth=2)
    ax.fill_between(x, tabla["acumulado"], color=MORADO, alpha=0.12)
    ejes_de_periodo(ax, list(tabla["etiqueta"]))
    _eje_y(ax, columna)
    return a_png(fig)


def grafica_entradas_salidas(periodo: str = "Mes", desde=None, hasta=None, producto_id=None):
    """Barras de entradas y salidas de inventario lado a lado, con la linea del neto."""
    tabla = an_productos.entradas_vs_salidas(periodo, desde, hasta, producto_id)
    if tabla.empty:
        return None
    fig, ax = nueva_figura(7.5, 3.6)
    x = pd.Series(range(len(tabla)))
    ancho = 0.4
    ax.bar(x - ancho / 2, tabla["entradas"], width=ancho, color=VERDE, label="Entradas")
    ax.bar(x + ancho / 2, tabla["salidas"], width=ancho, color=ROJO, label="Salidas")
    ax.plot(x, tabla["neto"], color=GRIS, marker="o", markersize=3, linewidth=1.2, label="Neto")
    ax.axhline(0, color=GRIS, linewidth=0.6)
    ejes_de_periodo(ax, list(tabla["etiqueta"]))
    ax.set_ylabel("Unidades", color=GRIS, fontsize=8)
    _leyenda(ax, loc="upper right")
    return a_png(fig)


def grafica_evolucion_stock(producto_id: int, desde=None, hasta=None):
    """Stock diario de un producto (escalonado) y la linea de su stock minimo.

    Las zonas por debajo del minimo se sombrean en rojo.
    """
    tabla = an_productos.evolucion_stock(producto_id, desde, hasta)
    if tabla.empty:
        return None
    fig, ax = nueva_figura(7.5, 3.4)
    ax.step(tabla["fecha"], tabla["stock"], where="post", color=NARANJA, linewidth=2, label="Stock")
    minimo = tabla["stock_minimo"].iloc[0]
    ax.axhline(minimo, color=ROJO, linestyle="--", linewidth=1.2, label=f"Stock mínimo ({minimo})")
    ax.fill_between(tabla["fecha"], tabla["stock"], minimo, where=tabla["stock"] <= minimo,
                    step="post", color=ROJO, alpha=0.12)
    ax.set_ylabel("Unidades", color=GRIS, fontsize=8)
    ax.tick_params(axis="x", rotation=45)
    fig.autofmt_xdate()
    _leyenda(ax, loc="upper right")
    return a_png(fig)


def grafica_clientes_nuevos(periodo: str = "Mes", desde=None, hasta=None):
    """Barras apiladas: clientes nuevos (abajo) y recurrentes (arriba) por periodo."""
    tabla = an_clientes.clientes_nuevos_vs_recurrentes(periodo, desde, hasta)
    if tabla.empty:
        return None
    fig, ax = nueva_figura(7.5, 3.4)
    x = range(len(tabla))
    ax.bar(x, tabla["nuevos"], color=NARANJA, width=0.65, label="Nuevos")
    ax.bar(x, tabla["recurrentes"], bottom=tabla["nuevos"], color=MORADO, width=0.65, label="Recurrentes")
    ejes_de_periodo(ax, list(tabla["etiqueta"]))
    ax.set_ylabel("Clientes", color=GRIS, fontsize=8)
    _leyenda(ax, loc="upper left")
    return a_png(fig)


# ======================================================================
# Productos y patrones
# ======================================================================
def grafica_pareto(criterio: str = "ingresos", top: int = 20, desde=None, hasta=None):
    """Diagrama de Pareto del analisis ABC.

    - Barras (eje izquierdo): aporte de cada producto, coloreadas por clase
      (A naranja, B dorado, C gris).
    - Linea (eje derecho): porcentaje acumulado, con la marca del 80 %.
    Se muestran solo los 'top' primeros para que los nombres se lean.
    """
    tabla = an_productos.analisis_abc(criterio, desde, hasta)
    tabla = tabla[tabla["valor"] > 0].head(top)
    if tabla.empty:
        return None

    fig, ax = nueva_figura(8, 4)
    colores = {"A": NARANJA, "B": DORADO, "C": GRIS_CLARO}
    x = range(len(tabla))
    ax.bar(x, tabla["valor"], color=[colores[c] for c in tabla["clase"]], width=0.7)
    ax.set_xticks(list(x))
    ax.set_xticklabels(tabla["producto"], rotation=60, ha="right", fontsize=7)
    _eje_y(ax, criterio)

    # Segundo eje Y (derecha) para el porcentaje acumulado
    ax2 = ax.twinx()
    ax2.plot(x, tabla["acumulado"], color=MORADO, marker="o", markersize=3, linewidth=1.8)
    ax2.axhline(80, color=MORADO, linestyle="--", linewidth=0.8, alpha=0.6)
    ax2.set_ylim(0, 105)
    ax2.yaxis.set_major_formatter(lambda v, _: f"{v:.0f}%")
    ax2.tick_params(colors=GRIS, labelsize=8)
    ax2.spines[["top"]].set_visible(False)

    # Leyenda manual de las clases presentes
    for clase in ("A", "B", "C"):
        if (tabla["clase"] == clase).any():
            ax.bar([0], [0], color=colores[clase], label=f"Clase {clase}")
    _leyenda(ax, loc="center right")
    return a_png(fig)


def grafica_mapa_calor(columna: str = "ventas", desde=None, hasta=None):
    """Mapa de calor dia de la semana x hora: los cuadros mas oscuros son las horas pico."""
    tabla = patrones.mapa_calor_dia_hora(columna, desde, hasta)
    if tabla.to_numpy().sum() == 0:
        return None
    fig, ax = nueva_figura(8, 3.2)
    ax.grid(False)
    imagen = ax.imshow(tabla.to_numpy(dtype=float), aspect="auto", cmap=MAPA_NARANJA)
    ax.set_yticks(range(7))
    ax.set_yticklabels(tabla.index)
    ax.set_xticks(range(0, 24, 2))
    ax.set_xticklabels([f"{h}h" for h in range(0, 24, 2)])
    barra = fig.colorbar(imagen, ax=ax, pad=0.01)
    barra.ax.tick_params(labelsize=7, colors=GRIS)
    barra.set_label(TITULOS_EJE.get(columna, columna), fontsize=8, color=GRIS)
    return a_png(fig)


def grafica_dia_semana(columna: str = "ingresos", desde=None, hasta=None):
    """Promedio por dia de la semana (barras); el dia con mas actividad se resalta."""
    tabla = patrones.ventas_por_dia_semana(columna, desde, hasta)
    if tabla["total"].sum() == 0:
        return None
    fig, ax = nueva_figura(6.4, 3.2)
    maximo = tabla["promedio"].max()
    colores = [NARANJA if v == maximo else GRIS_CLARO for v in tabla["promedio"]]
    ax.bar(tabla["dia"], tabla["promedio"], color=colores, width=0.65)
    _eje_y(ax, columna)
    ax.set_ylabel(f"Promedio diario de {columna}", color=GRIS, fontsize=8)
    return a_png(fig)


def grafica_distribucion_tickets(intervalos: int = 8, desde=None, hasta=None):
    """Histograma del importe por venta con lineas de media y mediana."""
    tabla = patrones.distribucion_tickets(intervalos, desde, hasta)
    if tabla.empty:
        return None
    stats = patrones.estadisticas_tickets(desde, hasta)
    fig, ax = nueva_figura(7, 3.4)
    anchos = tabla["hasta"] - tabla["desde"]
    ax.bar(tabla["desde"], tabla["ventas"], width=anchos, align="edge", color=NARANJA,
           edgecolor="white", alpha=0.9)
    ax.axvline(stats["media"], color=MORADO, linestyle="--", linewidth=1.5, label=f"Media ${stats['media']:,.0f}")
    ax.axvline(stats["mediana"], color=VERDE, linestyle=":", linewidth=1.5,
               label=f"Mediana ${stats['mediana']:,.0f}")
    formato_moneda(ax, "x")
    ax.set_xlabel("Importe de la venta", color=GRIS, fontsize=8)
    ax.set_ylabel("Número de ventas", color=GRIS, fontsize=8)
    _leyenda(ax, loc="upper right")
    return a_png(fig)


# ======================================================================
# Rankings (barras horizontales)
# ======================================================================
def _barras_horizontales(etiquetas, valores, columna: str, color: str):
    """Ranking horizontal con el mayor arriba y el valor escrito al final de cada barra."""
    etiquetas, valores = list(etiquetas)[::-1], list(valores)[::-1]
    fig, ax = nueva_figura(6.4, max(2.4, 0.35 * len(etiquetas) + 0.8))
    ax.barh(etiquetas, valores, color=color, height=0.6)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", color="#EEEEEE")
    if columna in ("ingresos", "ticket_promedio"):
        formato_moneda(ax, "x")
    for i, v in enumerate(valores):
        ax.text(v, i, " " + formato_valor(v, columna), va="center", fontsize=7, color=GRIS)
    return a_png(fig)


def grafica_top_clientes(n: int = 10, columna: str = "ingresos", desde=None, hasta=None):
    tabla = an_clientes.top_clientes(n, desde, hasta)
    if tabla.empty:
        return None
    tabla = tabla.sort_values(columna, ascending=False)
    return _barras_horizontales(tabla["cliente"], tabla[columna], columna, MORADO)


def grafica_ubicacion(nivel: str = "estado", columna: str = "ingresos", top: int = 10, desde=None, hasta=None):
    tabla = an_clientes.ventas_por_ubicacion(nivel, desde, hasta)
    if tabla.empty:
        return None
    tabla = tabla.sort_values(columna, ascending=False).head(top)
    return _barras_horizontales(tabla["ubicacion"], tabla[columna], columna, NARANJA)


def grafica_vendedores(columna: str = "ingresos", desde=None, hasta=None):
    tabla = an_clientes.ventas_por_vendedor(desde, hasta)
    if tabla.empty:
        return None
    tabla = tabla.sort_values(columna, ascending=False)
    return _barras_horizontales(tabla["vendedor"], tabla[columna], columna, DORADO)
