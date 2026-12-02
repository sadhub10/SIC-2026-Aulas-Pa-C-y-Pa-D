"""Analisis de clientes, ubicaciones y vendedores.

    top_clientes                     Clientes que mas compran
    ventas_por_ubicacion             Ventas por estado o ciudad del cliente
    ventas_por_vendedor              Desempeno de cada usuario que vende
    clientes_nuevos_vs_recurrentes   Clientes que compran por primera vez vs. que regresan
"""
import pandas as pd

from analytics.datos import cargar_tickets
from analytics.series_tiempo import con_etiquetas
from analytics.series_tiempo import codigo_periodo
from analytics.series_tiempo import completar_periodos


def _resumen_por(tickets: pd.DataFrame, columna: str) -> pd.DataFrame:
    """Ventas, unidades, ingresos y ticket promedio agrupando por 'columna'."""
    tabla = (tickets.groupby(columna)
             .agg(ventas=("venta_id", "count"), unidades=("unidades", "sum"), ingresos=("ingresos", "sum"))
             .sort_values("ingresos", ascending=False))
    tabla["ticket_promedio"] = tabla["ingresos"] / tabla["ventas"]
    return tabla


def top_clientes(n: int = 10, desde=None, hasta=None, incluir_publico: bool = False) -> pd.DataFrame:
    """Los n clientes con mas ingresos.

    Las ventas sin cliente ("Público general") se excluyen salvo que
    incluir_publico=True, porque no representan a una persona.
    Columnas: cliente, ventas, unidades, ingresos, ticket_promedio, ultima_compra.
    """
    columnas = ["cliente", "ventas", "unidades", "ingresos", "ticket_promedio", "ultima_compra"]
    tickets = cargar_tickets(desde, hasta)
    if not incluir_publico:
        tickets = tickets[tickets["cliente_id"].notna()]
    if tickets.empty:
        return pd.DataFrame(columns=columnas)
    # Se agrupa por id (dos clientes pueden llamarse igual) y luego se pone el nombre
    tickets = tickets.assign(clave=tickets["cliente_id"].fillna(-1))
    tabla = _resumen_por(tickets, "clave")
    tabla["cliente"] = tickets.groupby("clave")["cliente"].first()
    tabla["ultima_compra"] = tickets.groupby("clave")["fecha"].max()
    return tabla.head(n).reset_index(drop=True)[columnas]


def ventas_por_ubicacion(nivel: str = "estado", desde=None, hasta=None) -> pd.DataFrame:
    """Ventas agrupadas por la ubicacion del cliente.

    nivel: "estado" o "ciudad".
    Columnas: ubicacion, clientes, ventas, unidades, ingresos, ticket_promedio.
    """
    if nivel not in ("estado", "ciudad"):
        raise ValueError("nivel debe ser 'estado' o 'ciudad'")
    columnas = ["ubicacion", "clientes", "ventas", "unidades", "ingresos", "ticket_promedio"]
    tickets = cargar_tickets(desde, hasta)
    if tickets.empty:
        return pd.DataFrame(columns=columnas)
    tabla = _resumen_por(tickets, nivel)
    tabla["clientes"] = tickets.groupby(nivel)["cliente_id"].nunique()
    return tabla.rename_axis("ubicacion").reset_index()[columnas]


def ventas_por_vendedor(desde=None, hasta=None) -> pd.DataFrame:
    """Desempeno por vendedor (el usuario que registro la venta).

    Columnas: vendedor, ventas, unidades, ingresos, ticket_promedio, participacion
    (participacion = % de los ingresos totales).
    """
    columnas = ["vendedor", "ventas", "unidades", "ingresos", "ticket_promedio", "participacion"]
    tickets = cargar_tickets(desde, hasta)
    if tickets.empty:
        return pd.DataFrame(columns=columnas)
    tabla = _resumen_por(tickets, "vendedor")
    tabla["participacion"] = tabla["ingresos"] / tabla["ingresos"].sum() * 100
    return tabla.reset_index()[columnas]


def clientes_nuevos_vs_recurrentes(periodo: str = "Mes", desde=None, hasta=None) -> pd.DataFrame:
    """Por periodo, cuantos clientes compraron por primera vez y cuantos regresaron.

    La "primera compra" se busca en todo el historial (no solo en el rango
    pedido); asi un cliente antiguo no aparece como nuevo al filtrar fechas.
    Solo cuenta ventas con cliente registrado.
    Columnas: periodo, etiqueta, nuevos, recurrentes.
    """
    columnas = ["periodo", "etiqueta", "nuevos", "recurrentes"]
    historial = cargar_tickets()
    historial = historial[historial["cliente_id"].notna()]
    if historial.empty:
        return pd.DataFrame(columns=columnas)

    codigo = codigo_periodo(periodo)
    primera = historial.groupby("cliente_id")["fecha"].min().dt.to_period(codigo)

    tickets = cargar_tickets(desde, hasta)
    tickets = tickets[tickets["cliente_id"].notna()].copy()
    if tickets.empty:
        return pd.DataFrame(columns=columnas)
    tickets["periodo"] = tickets["fecha"].dt.to_period(codigo)
    tickets["tipo"] = (tickets["periodo"] == tickets["cliente_id"].map(primera)).map(
        {True: "nuevos", False: "recurrentes"})

    # Cada cliente cuenta una sola vez por periodo
    tabla = (tickets.drop_duplicates(["periodo", "cliente_id"])
             .pivot_table(index="periodo", columns="tipo", values="cliente_id", aggfunc="count", fill_value=0)
             .reindex(columns=["nuevos", "recurrentes"], fill_value=0))
    tabla.columns.name = None
    return con_etiquetas(completar_periodos(tabla, codigo))[columnas]
