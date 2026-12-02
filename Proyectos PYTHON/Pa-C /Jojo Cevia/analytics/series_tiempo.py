"""Series de tiempo: ventas por periodo y comparaciones en el tiempo.

Todas las series se agrupan con periodos de Pandas (pd.Period) y se
"completan": si un mes no tuvo ventas aparece con 0 en lugar de faltar.
Sin ese paso una linea de tiempo uniria dos meses lejanos como si fueran
consecutivos y la media movil o la variacion saldrian mal.

Columnas que se pueden analizar (parametro 'columna'):
    "ventas"    numero de ventas (tickets)
    "unidades"  unidades vendidas
    "ingresos"  dinero vendido (suma de subtotales)
"""
import numpy as np
import pandas as pd

from analytics.datos import cargar_tickets
from analytics.datos import cargar_ventas
from analytics.estilo import MESES
from analytics.estilo import etiqueta_periodo

# Nombre que ve el usuario -> codigo de periodo de Pandas
PERIODOS = {"Día": "D", "Semana": "W", "Mes": "M", "Trimestre": "Q", "Año": "Y"}
COLUMNAS = ("ventas", "unidades", "ingresos")
# Agrupaciones permitidas en serie_por_grupo (columnas de cargar_ventas)
GRUPOS = ("categoria", "producto", "cliente", "ciudad", "estado", "vendedor")


# ----------------------------------------------------------------------
# Utilidades
# ----------------------------------------------------------------------
def codigo_periodo(periodo: str) -> str:
    """Acepta "Mes" o "M" y devuelve el codigo de Pandas ("M")."""
    if periodo in PERIODOS:
        return PERIODOS[periodo]
    if periodo in PERIODOS.values():
        return periodo
    raise ValueError(f"Periodo no válido: {periodo!r}. Usa uno de {list(PERIODOS)}")


def agregar(ventas: pd.DataFrame, por, columna: str) -> pd.Series:
    """Suma la columna pedida agrupando por 'por'.

    "ventas" cuenta tickets distintos (una venta con 3 productos cuenta 1).
    """
    if columna == "ventas":
        return ventas.groupby(por)["venta_id"].nunique()
    if columna == "unidades":
        return ventas.groupby(por)["cantidad"].sum()
    if columna == "ingresos":
        return ventas.groupby(por)["subtotal"].sum()
    raise ValueError(f"Columna no válida: {columna!r}. Usa una de {COLUMNAS}")


def completar_periodos(tabla: pd.DataFrame, codigo: str) -> pd.DataFrame:
    """Rellena con 0 los periodos sin datos entre el primero y el ultimo."""
    if tabla.empty:
        return tabla
    rango = pd.period_range(tabla.index.min(), tabla.index.max(), freq=codigo)
    return tabla.reindex(rango, fill_value=0)


def con_etiquetas(tabla: pd.DataFrame) -> pd.DataFrame:
    """Pasa el indice de periodos a columnas 'periodo' y 'etiqueta' (texto legible)."""
    tabla = tabla.rename_axis("periodo").reset_index()
    tabla.insert(1, "etiqueta", [etiqueta_periodo(p) for p in tabla["periodo"]])
    return tabla


# ----------------------------------------------------------------------
# Serie base
# ----------------------------------------------------------------------
def serie_ventas(periodo: str = "Mes", desde=None, hasta=None, completar: bool = True) -> pd.DataFrame:
    """Ventas, unidades, ingresos y ticket promedio por periodo.

    Columnas: periodo, etiqueta, ventas, unidades, ingresos, ticket_promedio.
    Es la base de casi todas las graficas de lineas de tiempo.
    """
    columnas = ["periodo", "etiqueta", "ventas", "unidades", "ingresos", "ticket_promedio"]
    ventas = cargar_ventas(desde, hasta)
    if ventas.empty:
        return pd.DataFrame(columns=columnas)

    codigo = codigo_periodo(periodo)
    ventas["periodo"] = ventas["fecha"].dt.to_period(codigo)
    tabla = pd.DataFrame({c: agregar(ventas, "periodo", c) for c in COLUMNAS})
    if completar:
        tabla = completar_periodos(tabla, codigo)

    # Ticket promedio = ingresos / ventas; en periodos sin ventas queda en 0
    tabla["ticket_promedio"] = (tabla["ingresos"] / tabla["ventas"].where(tabla["ventas"] > 0)).fillna(0.0)
    return con_etiquetas(tabla)[columnas]


# ----------------------------------------------------------------------
# Suavizado y tendencia
# ----------------------------------------------------------------------
def agregar_media_movil(tabla: pd.DataFrame, columna: str = "ingresos", ventana: int = 3) -> pd.DataFrame:
    """Agrega 'media_movil': el promedio de los ultimos 'ventana' periodos.

    Suaviza los picos para ver la tendencia real. Con min_periods=1 los
    primeros periodos promedian los que haya (no quedan vacios).
    """
    tabla = tabla.copy()
    tabla["media_movil"] = tabla[columna].rolling(ventana, min_periods=1).mean()
    return tabla


def agregar_tendencia(tabla: pd.DataFrame, columna: str = "ingresos") -> tuple[pd.DataFrame, float]:
    """Agrega 'tendencia': una recta ajustada por minimos cuadrados.

    Devuelve (tabla, pendiente). La pendiente es cuanto sube (+) o baja (-)
    la columna por cada periodo. Con menos de 2 periodos la pendiente es 0.
    """
    tabla = tabla.copy()
    if len(tabla) < 2:
        tabla["tendencia"] = tabla[columna].astype(float)
        return tabla, 0.0
    x = np.arange(len(tabla))
    pendiente, intercepto = np.polyfit(x, tabla[columna].astype(float), 1)
    tabla["tendencia"] = pendiente * x + intercepto
    return tabla, float(pendiente)


# ----------------------------------------------------------------------
# Comparaciones en el tiempo
# ----------------------------------------------------------------------
def variacion_entre_periodos(periodo: str = "Mes", columna: str = "ingresos",
                             desde=None, hasta=None) -> pd.DataFrame:
    """Cambio de cada periodo respecto al anterior (por ejemplo, mes contra mes).

    Columnas: periodo, etiqueta, valor, anterior, variacion, variacion_pct.
    variacion_pct es NaN cuando el periodo anterior vale 0 (no se puede dividir).
    """
    tabla = serie_ventas(periodo, desde, hasta)
    if tabla.empty:
        return pd.DataFrame(columns=["periodo", "etiqueta", "valor", "anterior", "variacion", "variacion_pct"])
    tabla = tabla[["periodo", "etiqueta", columna]].rename(columns={columna: "valor"})
    tabla["anterior"] = tabla["valor"].shift(1)
    tabla["variacion"] = tabla["valor"] - tabla["anterior"]
    tabla["variacion_pct"] = tabla["variacion"] / tabla["anterior"].where(tabla["anterior"] > 0) * 100
    return tabla


def comparar_periodo_actual(dias: int = 30, hasta=None) -> dict:
    """Compara los ultimos 'dias' contra los 'dias' anteriores (para tarjetas KPI).

    Si no se indica 'hasta', se usa la fecha de la ultima venta registrada
    (con los datos de demostracion, de 2017-2018, usar "hoy" daria todo en 0).

    Devuelve:
        {"actual":   {"desde": Timestamp, "hasta": Timestamp},
         "anterior": {"desde": Timestamp, "hasta": Timestamp},
         "metricas": {"ventas": {"actual": .., "anterior": .., "variacion_pct": ..},
                      "unidades": {...}, "ingresos": {...}, "ticket_promedio": {...}}}
    variacion_pct es None si el periodo anterior vale 0.
    """
    tickets = cargar_tickets()
    nombres = ("ventas", "unidades", "ingresos", "ticket_promedio")
    if tickets.empty:
        vacio = {"actual": 0, "anterior": 0, "variacion_pct": None}
        return {"actual": None, "anterior": None, "metricas": {n: dict(vacio) for n in nombres}}

    # Rango [inicio, fin) que incluye el dia 'hasta' completo
    ultimo = pd.Timestamp(hasta) if hasta is not None else tickets["fecha"].max()
    fin = ultimo.normalize() + pd.Timedelta(days=1)
    inicio_actual = fin - pd.Timedelta(days=dias)
    inicio_anterior = inicio_actual - pd.Timedelta(days=dias)

    def metricas(desde, hasta_excl):
        t = tickets[(tickets["fecha"] >= desde) & (tickets["fecha"] < hasta_excl)]
        ventas = len(t)
        ingresos = float(t["ingresos"].sum())
        return {"ventas": ventas, "unidades": int(t["unidades"].sum()), "ingresos": ingresos,
                "ticket_promedio": ingresos / ventas if ventas else 0.0}

    actual = metricas(inicio_actual, fin)
    anterior = metricas(inicio_anterior, inicio_actual)
    resultado = {}
    for nombre in nombres:
        a, b = actual[nombre], anterior[nombre]
        resultado[nombre] = {"actual": a, "anterior": b,
                             "variacion_pct": (a - b) / b * 100 if b else None}
    un_dia = pd.Timedelta(days=1)
    return {"actual": {"desde": inicio_actual, "hasta": fin - un_dia},
            "anterior": {"desde": inicio_anterior, "hasta": inicio_actual - un_dia},
            "metricas": resultado}


def comparar_anios(columna: str = "ingresos") -> pd.DataFrame:
    """Tabla mes x anio para comparar el mismo mes de distintos anios.

    Filas: los 12 meses (columna 'mes' con "Ene", "Feb", ...).
    Columnas: un anio cada una (2017, 2018, ...).
    Un mes dentro del rango de datos sin ventas vale 0; un mes fuera del rango
    (antes de la primera venta o despues de la ultima) queda NaN, para que la
    grafica no dibuje una caida falsa a 0.
    """
    ventas = cargar_ventas()
    if ventas.empty:
        return pd.DataFrame(columns=["mes"])
    ventas["periodo"] = ventas["fecha"].dt.to_period("M")
    mensual = agregar(ventas, "periodo", columna)
    primero, ultimo = mensual.index.min(), mensual.index.max()

    anios = range(primero.year, ultimo.year + 1)
    tabla = pd.DataFrame(index=range(1, 13), columns=list(anios), dtype=float)
    for anio in anios:
        for mes in range(1, 13):
            p = pd.Period(year=anio, month=mes, freq="M")
            if primero <= p <= ultimo:
                tabla.loc[mes, anio] = float(mensual.get(p, 0))
    tabla.insert(0, "mes", MESES)
    return tabla.reset_index(drop=True)


def serie_acumulada(periodo: str = "Mes", columna: str = "ingresos", desde=None, hasta=None) -> pd.DataFrame:
    """Agrega 'acumulado': el total sumado desde el primer periodo.

    Sirve para ver el avance hacia una meta (por ejemplo, ingresos del anio).
    """
    tabla = serie_ventas(periodo, desde, hasta)
    if tabla.empty:
        return tabla.assign(acumulado=pd.Series(dtype=float))
    tabla["acumulado"] = tabla[columna].cumsum()
    return tabla


def serie_por_grupo(grupo: str = "categoria", periodo: str = "Mes", columna: str = "ingresos",
                    top: int = 5, desde=None, hasta=None) -> pd.DataFrame:
    """Una columna por grupo (categoria, producto, estado...) a lo largo del tiempo.

    Sirve para comparar varias lineas en la misma grafica. Solo se muestran
    los 'top' grupos con mayor total; el resto se suma en "Otros".
    Columnas: periodo, etiqueta, <grupo 1>, <grupo 2>, ..., Otros.
    """
    if grupo not in GRUPOS:
        raise ValueError(f"Grupo no válido: {grupo!r}. Usa uno de {GRUPOS}")
    ventas = cargar_ventas(desde, hasta)
    if ventas.empty:
        return pd.DataFrame(columns=["periodo", "etiqueta"])

    # Los grupos pequenos se juntan en "Otros" para no saturar la grafica
    totales = agregar(ventas, grupo, columna).sort_values(ascending=False)
    principales = list(totales.head(top).index)
    ventas[grupo] = ventas[grupo].where(ventas[grupo].isin(principales), "Otros")

    codigo = codigo_periodo(periodo)
    ventas["periodo"] = ventas["fecha"].dt.to_period(codigo)
    tabla = agregar(ventas, ["periodo", grupo], columna).unstack(fill_value=0)
    tabla = completar_periodos(tabla, codigo)

    orden = principales + (["Otros"] if "Otros" in tabla.columns else [])
    tabla = tabla[orden]
    tabla.columns.name = None
    return con_etiquetas(tabla)
