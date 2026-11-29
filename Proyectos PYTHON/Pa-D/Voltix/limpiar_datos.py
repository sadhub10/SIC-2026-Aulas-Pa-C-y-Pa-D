"""Audita y prepara la serie horaria descargada sin borrar extremos automáticamente."""

import json
from pathlib import Path

import pandas as pd

from config.settings import ARCHIVO_CRUDO, DATA_PROCESSED, FECHA_INICIO, FECHA_FIN


def main():
    df = pd.read_csv(ARCHIVO_CRUDO)
    originales = len(df)
    columnas_numericas = ["temperatura", "humedad", "sensacion_termica", "radiacion_solar", "viento"]
    faltantes_originales = df.isna().sum().to_dict()
    df["fecha"] = pd.to_datetime(df["fecha"], errors="coerce")
    for columna in columnas_numericas:
        df[columna] = pd.to_numeric(df[columna], errors="coerce")

    duplicados_clave = int(df.duplicated(["zona", "fecha"]).sum())
    df = df.drop_duplicates(["zona", "fecha"], keep="first").copy()
    sin_fecha = int(df["fecha"].isna().sum())
    df = df.dropna(subset=["fecha"])
    df = df.sort_values(["zona", "fecha"]).reset_index(drop=True)

    # Límites físicos; una observación fuera de ellos queda marcada para inspección.
    df["revisar_humedad"] = df["humedad"].notna() & ~df["humedad"].between(0, 100)
    df["revisar_radiacion"] = df["radiacion_solar"].notna() & (df["radiacion_solar"] < 0)
    df["revisar_viento"] = df["viento"].notna() & (df["viento"] < 0)
    # Umbrales de revisión, no de exclusión ni de riesgo sanitario.
    df["revisar_temperatura"] = df["temperatura"].notna() & ~df["temperatura"].between(10, 45)
    df["datos_completos"] = df[columnas_numericas].notna().all(axis=1)

    horas_esperadas = pd.date_range(FECHA_INICIO, pd.Timestamp(FECHA_FIN) + pd.Timedelta(hours=23), freq="h")
    esperado = len(horas_esperadas)
    zonas = {}
    for zona, grupo in df.groupby("zona"):
        horas_faltantes = horas_esperadas.difference(grupo["fecha"])
        zonas[zona] = {
            "filas": len(grupo), "horas_esperadas": esperado,
            "horas_ausentes": len(horas_faltantes),
            "primeras_horas_ausentes": [str(x) for x in horas_faltantes[:10]],
            "celdas": grupo[["latitud_celda", "longitud_celda"]].drop_duplicates().to_dict("records"),
        }

    informe = {
        "filas_crudas": originales,
        "duplicados_zona_fecha_eliminados": duplicados_clave,
        "filas_sin_fecha_eliminadas": sin_fecha,
        "filas_procesadas": len(df),
        "faltantes_crudos_por_columna": {k: int(v) for k, v in faltantes_originales.items()},
        "faltantes_procesados_por_columna": {k: int(v) for k, v in df.isna().sum().items()},
        "filas_con_variables_numericas_completas": int(df["datos_completos"].sum()),
        "marcas_para_revision": {k: int(df[k].sum()) for k in df if k.startswith("revisar_")},
        "minimos": df[columnas_numericas].min().to_dict(),
        "maximos": df[columnas_numericas].max().to_dict(),
        "zonas": zonas,
    }
    DATA_PROCESSED.mkdir(parents=True, exist_ok=True)
    salida = DATA_PROCESSED / "datos_clima_azuero_limpios.csv"
    df.to_csv(salida, index=False)
    (DATA_PROCESSED / "informe_calidad.json").write_text(
        json.dumps(informe, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(informe, ensure_ascii=False, indent=2))
    print("Guardado:", salida)


if __name__ == "__main__":
    main()
