"""Analisis de productos e inventario.

    analisis_abc            Clasificacion ABC (Pareto 80/20)
    resumen_abc             Cuantos productos y cuanto valor hay en cada clase
    stock_diario            Stock de cada producto al final de cada dia
    evolucion_stock         Stock de un producto a lo largo del tiempo
    rotacion_inventario     Cuantas veces "da la vuelta" el inventario
    cobertura_inventario    Para cuantos dias alcanza el stock actual
    entradas_vs_salidas     Unidades que entran y salen por periodo
"""
import numpy as np
import pandas as pd

from analytics.datos import cargar_movimientos
from analytics.datos import cargar_productos
from analytics.datos import cargar_ventas
from analytics.datos import limites_fecha
from analytics.series_tiempo import con_etiquetas
from analytics.series_tiempo import agregar
from analytics.series_tiempo import codigo_periodo
from analytics.series_tiempo import completar_periodos


# ----------------------------------------------------------------------
# Analisis ABC (Pareto)
# ----------------------------------------------------------------------
def analisis_abc(criterio: str = "ingresos", desde=None, hasta=None,
                 corte_a: float = 80, corte_b: float = 95) -> pd.DataFrame:
    """Clasifica los productos en A, B y C segun cuanto aportan.

    Se ordenan de mayor a menor aporte y se acumula el porcentaje:
        A: los que juntos llegan al primer 80 % (pocos productos, mucho valor)
        B: los que llevan del 80 % al 95 %
        C: el resto, incluidos los que no se vendieron
    El producto que cruza un corte se queda en la clase de arriba (por eso se
    compara el acumulado *anterior* a ese producto).

    criterio: "ingresos", "unidades" o "ventas".
    Columnas: producto_id, producto, categoria, valor, porcentaje, acumulado, clase.
    """
    productos = cargar_productos()
    columnas = ["producto_id", "producto", "categoria", "valor", "porcentaje", "acumulado", "clase"]
    if productos.empty:
        return pd.DataFrame(columns=columnas)

    ventas = cargar_ventas(desde, hasta)
    aporte = agregar(ventas, "producto_id", criterio) if not ventas.empty else pd.Series(dtype=float)
    productos["valor"] = productos["producto_id"].map(aporte).fillna(0)
    tabla = productos.sort_values("valor", ascending=False).reset_index(drop=True)

    total = tabla["valor"].sum()
    tabla["porcentaje"] = tabla["valor"] / total * 100 if total else 0.0
    tabla["acumulado"] = tabla["porcentaje"].cumsum()
    acumulado_previo = tabla["acumulado"] - tabla["porcentaje"]
    tabla["clase"] = np.select(
        [(tabla["valor"] > 0) & (acumulado_previo < corte_a),
         (tabla["valor"] > 0) & (acumulado_previo < corte_b)],
        ["A", "B"], default="C",
    )
    return tabla[columnas]


def resumen_abc(criterio: str = "ingresos", desde=None, hasta=None) -> pd.DataFrame:
    """Resumen por clase: productos, % de productos, valor y % del valor.

    Lectura tipica: "el 20 % de los productos (clase A) genera el 80 % de los ingresos".
    """
    tabla = analisis_abc(criterio, desde, hasta)
    if tabla.empty:
        return pd.DataFrame(columns=["clase", "productos", "pct_productos", "valor", "pct_valor"])
    resumen = (tabla.groupby("clase")
               .agg(productos=("producto_id", "count"), valor=("valor", "sum"))
               .reindex(["A", "B", "C"], fill_value=0)
               .rename_axis("clase").reset_index())
    resumen["pct_productos"] = resumen["productos"] / resumen["productos"].sum() * 100
    total = resumen["valor"].sum()
    resumen["pct_valor"] = resumen["valor"] / total * 100 if total else 0.0
    return resumen[["clase", "productos", "pct_productos", "valor", "pct_valor"]]


# ----------------------------------------------------------------------
# Stock en el tiempo
# ----------------------------------------------------------------------
def stock_diario(hasta=None) -> pd.DataFrame:
    """Stock de cada producto al final de cada dia, reconstruido con los movimientos.

    Indice: un dia por fila (desde el primer movimiento hasta 'hasta' o el
    ultimo movimiento). Columnas: producto_id. Valores: unidades en stock.

    Cada cambio de stock de la aplicacion registra un movimiento, asi que
    sumar las entradas y restar las salidas reproduce el stock. Por si algun
    stock se cambio sin movimiento, se calibra con el stock actual: la
    diferencia se suma a toda la serie (se supone que existia desde el inicio).
    """
    movimientos = cargar_movimientos()
    productos = cargar_productos()
    if movimientos.empty:
        return pd.DataFrame()

    movimientos["dia"] = movimientos["fecha"].dt.normalize()
    diario = movimientos.pivot_table(index="dia", columns="producto_id", values="delta",
                                     aggfunc="sum", fill_value=0)
    _, fin = limites_fecha(hasta=hasta)
    ultimo_dia = (fin - pd.Timedelta(days=1)) if fin is not None else diario.index.max()
    dias = pd.date_range(diario.index.min(), max(ultimo_dia, diario.index.max()), freq="D")
    stock = diario.reindex(dias, fill_value=0).cumsum()

    # Calibracion con el stock actual de la tabla product
    actual = productos.set_index("producto_id")["stock"]
    stock = stock.reindex(columns=actual.index, fill_value=0)
    stock = stock + (actual - stock.iloc[-1])
    stock.index.name = "fecha"
    return stock.loc[:ultimo_dia]


def evolucion_stock(producto_id: int, desde=None, hasta=None) -> pd.DataFrame:
    """Stock diario de un producto, junto con su stock minimo.

    Columnas: fecha, stock, stock_minimo.
    """
    stock = stock_diario(hasta)
    productos = cargar_productos().set_index("producto_id")
    if stock.empty or producto_id not in stock.columns:
        return pd.DataFrame(columns=["fecha", "stock", "stock_minimo"])
    serie = stock[producto_id].rename("stock").reset_index()
    inicio, _ = limites_fecha(desde)
    if inicio is not None:
        serie = serie[serie["fecha"] >= inicio]
    serie["stock_minimo"] = productos.loc[producto_id, "stock_minimo"]
    return serie.reset_index(drop=True)


def rotacion_inventario(desde=None, hasta=None) -> pd.DataFrame:
    """Rotacion = unidades vendidas en el periodo / stock promedio del periodo.

    Una rotacion de 4 significa que el inventario se vendio y repuso 4 veces.
    dias_inventario = dias del periodo / rotacion: cuantos dias tarda en
    venderse el stock promedio. Si no hubo ventas, rotacion = 0 y
    dias_inventario queda vacio (NaN).

    Por defecto el periodo va del primer al ultimo movimiento registrado.
    Columnas: producto_id, producto, categoria, unidades_vendidas,
              stock_promedio, stock_actual, rotacion, dias_inventario.
    """
    columnas = ["producto_id", "producto", "categoria", "unidades_vendidas",
                "stock_promedio", "stock_actual", "rotacion", "dias_inventario"]
    stock = stock_diario(hasta)
    productos = cargar_productos()
    if stock.empty or productos.empty:
        return pd.DataFrame(columns=columnas)

    inicio, _ = limites_fecha(desde)
    if inicio is not None:
        stock = stock[stock.index >= inicio]
    if stock.empty:
        return pd.DataFrame(columns=columnas)
    n_dias = len(stock)

    ventas = cargar_ventas(stock.index.min(), stock.index.max())
    vendidas = ventas.groupby("producto_id")["cantidad"].sum() if not ventas.empty else pd.Series(dtype=float)

    tabla = productos.rename(columns={"stock": "stock_actual"})
    tabla["unidades_vendidas"] = tabla["producto_id"].map(vendidas).fillna(0).astype(int)
    tabla["stock_promedio"] = tabla["producto_id"].map(stock.mean()).fillna(0)
    tabla["rotacion"] = (tabla["unidades_vendidas"] / tabla["stock_promedio"].where(tabla["stock_promedio"] > 0)).fillna(0)
    tabla["dias_inventario"] = n_dias / tabla["rotacion"].where(tabla["rotacion"] > 0)
    return tabla.sort_values("rotacion", ascending=False)[columnas].reset_index(drop=True)


def cobertura_inventario(dias_historial: int = 90, hasta=None, umbral_dias: float = 15) -> pd.DataFrame:
    """Dias de cobertura = stock actual / venta diaria promedio.

    Responde "si sigo vendiendo igual, ¿para cuantos dias me alcanza?".
    La venta diaria se calcula con los ultimos 'dias_historial' dias hasta
    'hasta' (por defecto, la fecha de la ultima venta).
    en_riesgo = True si la cobertura es menor que 'umbral_dias' o el stock ya
    esta en el minimo. Los productos sin ventas tienen cobertura NaN (infinita).
    Columnas: producto_id, producto, stock, stock_minimo, venta_diaria,
              dias_cobertura, en_riesgo.
    """
    columnas = ["producto_id", "producto", "stock", "stock_minimo", "venta_diaria", "dias_cobertura", "en_riesgo"]
    productos = cargar_productos()
    if productos.empty:
        return pd.DataFrame(columns=columnas)

    todas = cargar_ventas()
    if todas.empty:
        vendidas = pd.Series(dtype=float)
    else:
        ultimo = pd.Timestamp(hasta) if hasta is not None else todas["fecha"].max()
        fin = ultimo.normalize() + pd.Timedelta(days=1)
        ventana = todas[(todas["fecha"] >= fin - pd.Timedelta(days=dias_historial)) & (todas["fecha"] < fin)]
        vendidas = ventana.groupby("producto_id")["cantidad"].sum()

    tabla = productos.copy()
    tabla["venta_diaria"] = tabla["producto_id"].map(vendidas).fillna(0) / dias_historial
    tabla["dias_cobertura"] = tabla["stock"] / tabla["venta_diaria"].where(tabla["venta_diaria"] > 0)
    tabla["en_riesgo"] = (tabla["dias_cobertura"] < umbral_dias) | (tabla["stock"] <= tabla["stock_minimo"])
    # Primero los que se acaban antes; los que no tienen ventas (NaN) al final
    return tabla.sort_values("dias_cobertura", na_position="last")[columnas].reset_index(drop=True)


def entradas_vs_salidas(periodo: str = "Mes", desde=None, hasta=None, producto_id=None) -> pd.DataFrame:
    """Unidades que entraron y salieron del inventario por periodo.

    Columnas: periodo, etiqueta, entradas, salidas, neto (entradas - salidas).
    Con producto_id se analiza un solo producto.
    """
    movimientos = cargar_movimientos(desde, hasta, producto_id)
    if movimientos.empty:
        return pd.DataFrame(columns=["periodo", "etiqueta", "entradas", "salidas", "neto"])
    codigo = codigo_periodo(periodo)
    movimientos["periodo"] = movimientos["fecha"].dt.to_period(codigo)
    tabla = (movimientos.pivot_table(index="periodo", columns="tipo", values="cantidad",
                                     aggfunc="sum", fill_value=0)
             .reindex(columns=["entrada", "salida"], fill_value=0)
             .rename(columns={"entrada": "entradas", "salida": "salidas"}))
    tabla.columns.name = None
    tabla = completar_periodos(tabla, codigo)
    tabla["neto"] = tabla["entradas"] - tabla["salidas"]
    return con_etiquetas(tabla)
