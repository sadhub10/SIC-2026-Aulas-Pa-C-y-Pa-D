"""Sección 1: funciones para descargar los datos y guardarlos en CSV.
Solo define funciones; las ejecuta descargar_datos.py."""

import requests
import pandas as pd

from config.settings import (
    COLUMNAS, ZONAS, URL_API, FECHA_INICIO, FECHA_FIN,
    ZONA_HORARIA, MODELO, DATA_RAW, ARCHIVO_CRUDO,
)


def descargar_zona(nombre, lat, lon):
    """Descarga los datos por hora de una zona y devuelve un DataFrame."""
    parametros = {
        "latitude": lat,
        "longitude": lon,
        "start_date": FECHA_INICIO,
        "end_date": FECHA_FIN,
        # Variables separadas por comas (sin "time", que la API ya incluye)
        "hourly": ",".join(k for k in COLUMNAS if k != "time"),
        "timezone": ZONA_HORARIA,
    }
    if MODELO:  # sin modelo explícito, la API usa "Best match"
        parametros["models"] = MODELO
    respuesta = requests.get(URL_API, params=parametros, timeout=60)
    respuesta.raise_for_status()  # detiene el programa si la API devuelve error

    # El JSON trae listas dentro de "hourly"; se convierten en tabla
    payload = respuesta.json()
    datos = pd.DataFrame(payload["hourly"])

    # Columnas para saber a qué zona pertenece cada fila (y para el mapa)
    datos["zona"] = nombre
    datos["latitud"] = lat
    datos["longitud"] = lon
    datos["latitud_celda"] = payload["latitude"]
    datos["longitud_celda"] = payload["longitude"]
    datos["elevacion_celda_m"] = payload["elevation"]
    datos["modelo"] = MODELO or "best_match"
    return datos


def descargar_todas():
    """Descarga todas las zonas y las une en un solo DataFrame."""
    partes = []
    for nombre, (lat, lon) in ZONAS.items():
        print("Descargando", nombre, "...")
        partes.append(descargar_zona(nombre, lat, lon))

    # Apila las tablas y renombra las columnas al español
    return pd.concat(partes, ignore_index=True).rename(columns=COLUMNAS)


def guardar_csv(df):
    """Guarda el DataFrame en data/raw/datos_clima_azuero.csv."""
    DATA_RAW.mkdir(parents=True, exist_ok=True)  # crea la carpeta si no existe
    df.to_csv(ARCHIVO_CRUDO, index=False)
    print("Registros descargados:", len(df))
    print("Guardado en:", ARCHIVO_CRUDO)
