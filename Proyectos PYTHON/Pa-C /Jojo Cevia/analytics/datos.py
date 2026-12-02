"""Lectura de la base de datos en DataFrames de Pandas.

Todas las demas funciones de analytics parten de estos tres DataFrames:

    cargar_ventas()       una fila por producto vendido (detalle de venta)
    cargar_tickets()      una fila por venta (ticket)
    cargar_movimientos()  una fila por entrada o salida de inventario
    cargar_productos()    una fila por producto, con su stock actual

Los filtros de fecha (desde / hasta) se aplican con Pandas despues de leer.
Con el volumen de un ERP academico es mas simple y evita depender de como
SQLite guarda las fechas como texto.
"""
import pandas as pd

# Se importa el modulo (no la variable engine) para usar siempre el engine
# vigente; asi las pruebas pueden apuntar a otra base de datos.
from models import database

COLUMNAS_VENTAS = [
    "venta_id", "fecha", "cliente_id", "cliente", "ciudad", "estado", "vendedor",
    "producto_id", "producto", "categoria", "cantidad", "precio_unitario", "subtotal",
]


# ----------------------------------------------------------------------
# Utilidades
# ----------------------------------------------------------------------
def _leer(consulta: str, columnas_fecha: tuple = ("fecha",)) -> pd.DataFrame:
    """Ejecuta una consulta SQL y convierte las columnas de fecha a datetime."""
    df = pd.read_sql(consulta, database.engine)
    for columna in columnas_fecha:
        # format="ISO8601" acepta "2017-09-29 15:24:52" y "2017-09-29 15:24:52.000000"
        df[columna] = pd.to_datetime(df[columna], format="ISO8601")
    return df


def limites_fecha(desde=None, hasta=None):
    """Convierte desde/hasta en un rango [inicio, fin) de Timestamps.

    Acepta str ("2018-01-31"), date, datetime o Timestamp. Si 'hasta' no
    tiene hora, se incluye ese dia completo (fin = dia siguiente a las 00:00).
    """
    inicio = pd.Timestamp(desde) if desde is not None else None
    fin = None
    if hasta is not None:
        fin = pd.Timestamp(hasta)
        if fin == fin.normalize():
            fin = fin + pd.Timedelta(days=1)
    return inicio, fin


def filtrar_fechas(df: pd.DataFrame, desde=None, hasta=None, columna: str = "fecha") -> pd.DataFrame:
    """Deja solo las filas cuya fecha esta dentro del rango pedido."""
    inicio, fin = limites_fecha(desde, hasta)
    if inicio is not None:
        df = df[df[columna] >= inicio]
    if fin is not None:
        df = df[df[columna] < fin]
    return df.reset_index(drop=True)


# ----------------------------------------------------------------------
# Lectores
# ----------------------------------------------------------------------
def cargar_ventas(desde=None, hasta=None) -> pd.DataFrame:
    """Una fila por producto vendido, con datos de la venta, el cliente y el producto.

    Los datos que pueden faltar se rellenan con un texto para que los
    agrupamientos no pierdan filas: "Público general" (venta sin cliente),
    "Sin vendedor", "Sin categoría", etc.
    """
    consulta = """
        SELECT s.id AS venta_id, s.fecha,
               s.cliente_id,
               COALESCE(c.nombre, 'Público general') AS cliente,
               COALESCE(c.ciudad, 'Sin ciudad')      AS ciudad,
               COALESCE(c.estado, 'Sin estado')      AS estado,
               COALESCE(u.nombre, 'Sin vendedor')    AS vendedor,
               p.id AS producto_id, p.nombre AS producto,
               COALESCE(p.categoria, 'Sin categoría') AS categoria,
               d.cantidad, d.precio_unitario, d.subtotal
        FROM sale_detail d
        JOIN sale s       ON s.id = d.venta_id
        JOIN product p    ON p.id = d.producto_id
        LEFT JOIN customer c ON c.id = s.cliente_id
        LEFT JOIN "user" u   ON u.id = s.usuario_id
    """
    return filtrar_fechas(_leer(consulta), desde, hasta)


def cargar_tickets(desde=None, hasta=None) -> pd.DataFrame:
    """Una fila por venta: fecha, cliente, vendedor, unidades e ingresos del ticket.

    Se calcula a partir de cargar_ventas() sumando los subtotales, asi los
    ingresos coinciden siempre con los del detalle.
    """
    ventas = cargar_ventas(desde, hasta)
    columnas = ["venta_id", "fecha", "cliente_id", "cliente", "ciudad", "estado", "vendedor",
                "productos", "unidades", "ingresos"]
    if ventas.empty:
        return pd.DataFrame(columns=columnas).astype({"fecha": "datetime64[ns]"})
    tickets = (ventas.groupby("venta_id")
               .agg(fecha=("fecha", "first"), cliente_id=("cliente_id", "first"),
                    cliente=("cliente", "first"), ciudad=("ciudad", "first"),
                    estado=("estado", "first"), vendedor=("vendedor", "first"),
                    productos=("producto_id", "nunique"), unidades=("cantidad", "sum"),
                    ingresos=("subtotal", "sum"))
               .reset_index())
    return tickets[columnas]


def cargar_movimientos(desde=None, hasta=None, producto_id=None) -> pd.DataFrame:
    """Entradas y salidas de inventario.

    Agrega la columna 'delta': +cantidad en las entradas y -cantidad en las
    salidas. Sumar 'delta' en el tiempo da el stock de cada producto.
    """
    consulta = """
        SELECT m.id, m.fecha, m.tipo, m.cantidad, m.motivo, m.venta_id,
               p.id AS producto_id, p.nombre AS producto
        FROM inventory_movement m
        JOIN product p ON p.id = m.producto_id
    """
    movimientos = _leer(consulta)
    if producto_id is not None:
        movimientos = movimientos[movimientos["producto_id"] == int(producto_id)]
    movimientos["delta"] = movimientos["cantidad"].where(movimientos["tipo"] == "entrada",
                                                         -movimientos["cantidad"])
    return filtrar_fechas(movimientos, desde, hasta)


def cargar_productos() -> pd.DataFrame:
    """Catalogo de productos con su stock actual y el valor del inventario."""
    productos = pd.read_sql(
        """SELECT id AS producto_id, nombre AS producto,
                  COALESCE(categoria, 'Sin categoría') AS categoria,
                  precio, stock, stock_minimo
           FROM product""",
        database.engine,
    )
    productos["valor_inventario"] = productos["precio"] * productos["stock"]
    return productos
