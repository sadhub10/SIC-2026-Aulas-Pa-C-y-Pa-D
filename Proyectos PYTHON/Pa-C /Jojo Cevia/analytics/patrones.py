"""Patrones de compra: cuando se vende y de que tamano son las ventas.

    ventas_por_dia_semana   Total por dia de la semana (Lun..Dom)
    mapa_calor_dia_hora     Matriz 7 dias x 24 horas
    distribucion_tickets    Cuantas ventas caen en cada rango de importe
    estadisticas_tickets    Media, mediana, minimo, maximo y desviacion del ticket
"""
import pandas as pd

from analytics.datos import cargar_tickets
from analytics.datos import cargar_ventas
from analytics.estilo import DIAS
from analytics.series_tiempo import agregar


def ventas_por_dia_semana(columna: str = "ingresos", desde=None, hasta=None) -> pd.DataFrame:
    """Suma de la columna por dia de la semana, siempre con los 7 dias.

    'promedio' divide el total entre las semanas del rango, para comparar
    dias aunque el rango no tenga el mismo numero de lunes que de domingos.
    Columnas: dia, total, promedio.
    """
    ventas = cargar_ventas(desde, hasta)
    if ventas.empty:
        return pd.DataFrame({"dia": DIAS, "total": 0.0, "promedio": 0.0})
    ventas["dia_num"] = ventas["fecha"].dt.day_of_week  # 0 = lunes
    total = agregar(ventas, "dia_num", columna).reindex(range(7), fill_value=0)

    # Cuantas veces aparece cada dia de la semana entre la primera y la ultima fecha
    dias = pd.date_range(ventas["fecha"].min().normalize(), ventas["fecha"].max().normalize(), freq="D")
    ocurrencias = pd.Series(dias.day_of_week).value_counts().reindex(range(7), fill_value=0)
    promedio = (total / ocurrencias.where(ocurrencias > 0)).fillna(0)
    return pd.DataFrame({"dia": DIAS, "total": total.values, "promedio": promedio.values})


def mapa_calor_dia_hora(columna: str = "ventas", desde=None, hasta=None) -> pd.DataFrame:
    """Matriz con los dias de la semana en filas y las horas (0-23) en columnas.

    Muestra las horas pico: util para decidir horarios y personal.
    """
    ventas = cargar_ventas(desde, hasta)
    vacia = pd.DataFrame(0, index=DIAS, columns=range(24))
    if ventas.empty:
        return vacia
    ventas["dia_num"] = ventas["fecha"].dt.day_of_week
    ventas["hora"] = ventas["fecha"].dt.hour
    tabla = agregar(ventas, ["dia_num", "hora"], columna).unstack(fill_value=0)
    tabla = tabla.reindex(index=range(7), columns=range(24), fill_value=0)
    tabla.index = DIAS
    return tabla


def distribucion_tickets(intervalos: int = 8, desde=None, hasta=None) -> pd.DataFrame:
    """Histograma del importe de las ventas.

    Divide el rango de importes en 'intervalos' tramos iguales y cuenta las
    ventas de cada uno. Columnas: rango (texto), desde, hasta, ventas.
    """
    tickets = cargar_tickets(desde, hasta)
    if tickets.empty:
        return pd.DataFrame(columns=["rango", "desde", "hasta", "ventas"])
    tramos = pd.cut(tickets["ingresos"], bins=intervalos)
    conteo = tramos.value_counts(sort=False)
    return pd.DataFrame({
        "rango": [f"${i.left:,.0f} – ${i.right:,.0f}" for i in conteo.index],
        "desde": [max(i.left, 0) for i in conteo.index],
        "hasta": [i.right for i in conteo.index],
        "ventas": conteo.values,
    })


def estadisticas_tickets(desde=None, hasta=None) -> dict:
    """Resumen del importe por venta.

    La mediana es menos sensible que la media a una venta muy grande: si la
    media es mucho mayor que la mediana, unas pocas ventas grandes "inflan" el promedio.
    """
    tickets = cargar_tickets(desde, hasta)
    if tickets.empty:
        return {"ventas": 0, "media": 0.0, "mediana": 0.0, "minimo": 0.0, "maximo": 0.0, "desviacion": 0.0}
    importe = tickets["ingresos"]
    return {
        "ventas": int(len(importe)),
        "media": float(importe.mean()),
        "mediana": float(importe.median()),
        "minimo": float(importe.min()),
        "maximo": float(importe.max()),
        # Con una sola venta la desviacion no esta definida (NaN): se reporta 0
        "desviacion": float(importe.std()) if len(importe) > 1 else 0.0,
    }
