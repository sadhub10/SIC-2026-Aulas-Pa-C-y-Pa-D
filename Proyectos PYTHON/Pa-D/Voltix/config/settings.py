"""Sección 0: configuración compartida (rutas, columnas, zonas y API).
No se ejecuta; otros archivos la importan."""

from pathlib import Path

# Rutas: BASE_DIR es la raíz del proyecto
# El "/" une rutas
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_RAW = BASE_DIR / "data" / "raw"
DATA_PROCESSED = BASE_DIR / "data" / "processed"
ARCHIVO_CRUDO = DATA_RAW / "datos_clima_azuero.csv"

# {nombre en la API: nombre en español}
COLUMNAS = {
    "time": "fecha",
    "temperature_2m": "temperatura",
    "relative_humidity_2m": "humedad",
    "apparent_temperature": "sensacion_termica",
    "shortwave_radiation": "radiacion_solar",
    "wind_speed_10m": "viento",
}

# {zona: (latitud, longitud)}. Para agregar una zona, se añade una línea aquí
ZONAS = {
    "Chitré":     (7.961, -80.430),
    "Las Tablas": (7.766, -80.274),
    "Macaracas":  (7.732, -80.553),
    "Ocú":        (7.943, -80.779),
    "Tonosí":     (7.403, -80.441),
}

# API de Open Meteo
URL_API = "https://archive-api.open-meteo.com/v1/archive"
FECHA_INICIO = "2024-01-01"
FECHA_FIN = "2026-11-19"  # corte fijo: todos obtienen los mismos datos y las mismas cifras
ZONA_HORARIA = "America/Panama"                    # horas en hora local, no UTC
# None = modelo por defecto de Open-Meteo ("Best match": IFS 9 km + ERA5-Land 11 km + ERA5).
# Es el que se usó para las gráficas de la presentación. No cambiarlo sin rehacer las gráficas.
MODELO = None
