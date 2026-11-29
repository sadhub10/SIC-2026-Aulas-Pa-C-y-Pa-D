from pathlib import Path
import pandas as pd


def leer_csv(ruta: Path) -> pd.DataFrame:
    if not ruta.exists():
        raise FileNotFoundError(
            f"No se encontró {ruta}. Comprueba que el CSV esté dentro de datos/."
        )
    try:
        return pd.read_csv(ruta, encoding="utf-8-sig")
    except UnicodeDecodeError:
        return pd.read_csv(ruta, encoding="latin-1")


def cargar_datos(directorio_datos: Path) -> dict:
    """Carga los tres archivos proporcionados para este proyecto."""
    directorio_datos = Path(directorio_datos)
    nombres = {
        "dataset_analisis": "dataset_analisis.csv",
        "total": "total.csv",
        "salarios": "salarios.csv",
    }
    return {clave: leer_csv(directorio_datos / nombre) for clave, nombre in nombres.items()}
