"""
Prepara el dataset "Rendimiento por Estudiante" del Mineduc (Chile) para Aletheia Analytics.

El archivo oficial trae a todos los estudiantes del país (millones de filas), separado por ';'
y con coma decimal. Este script lo lee por partes (chunks), se queda con las columnas que usa
el proyecto, filtra la región y los niveles elegidos y guarda un CSV limpio y liviano en data/.

Uso:
    python src/preparar_datos.py RUTA_CSV_MINEDUC --region 7 --anio 2025

Fuente: Centro de Estudios Mineduc, Datos Abiertos
https://datosabiertos.mineduc.cl/rendimiento-por-estudiante-2/
"""
import argparse
import os

import pandas as pd

# Columnas del archivo oficial -> nombre en el proyecto
COLUMNAS = {
    "AGNO": "anio",
    "MRUN": "id_estudiante",
    "RBD": "rbd",
    "NOM_RBD": "establecimiento",
    "COD_REG_RBD": "cod_region",
    "NOM_REG_RBD_A": "region",
    "NOM_COM_RBD": "comuna",
    "COD_DEPE2": "cod_dependencia",
    "RURAL_RBD": "rural",
    "COD_ENSE": "cod_ensenanza",
    "COD_GRADO": "grado",
    "GEN_ALU": "genero",
    "EDAD_ALU": "edad",
    "PROM_GRAL": "promedio",
    "ASISTENCIA": "asistencia",
    "SIT_FIN_R": "situacion_final",
}

DEPENDENCIA = {
    1: "Municipal",
    2: "Particular subvencionado",
    3: "Particular pagado",
    4: "Adm. delegada",
    5: "Servicio Local (SLEP)",
}
SITUACION = {"P": "Promovido", "R": "Reprobado", "Y": "Retirado", "T": "Trasladado"}
GENERO = {1: "Hombre", 2: "Mujer"}


def nivel_ensenanza(cod):
    """Agrupa el código de enseñanza del Mineduc en niveles legibles."""
    if cod == 110:
        return "Básica"
    if cod == 310:
        return "Media científico-humanista"
    if cod in (410, 510, 610, 710, 810, 910):
        return "Media técnico-profesional"
    return "Otra"


def a_numero(serie):
    """Convierte textos como '5,8' en 5.8; lo que no se pueda convertir queda vacío."""
    return pd.to_numeric(serie.astype(str).str.replace(",", ".", regex=False).str.strip(), errors="coerce")


def preparar(ruta_entrada, ruta_salida, region=None, anio=None, tam_chunk=200_000):
    partes = []
    # Los archivos recientes vienen en UTF-8 con BOM; los antiguos, en latin-1.
    with open(ruta_entrada, "rb") as f:
        inicio = f.read(3)
    codificacion = "utf-8-sig" if inicio == b"\xef\xbb\xbf" else "latin-1"
    lector = pd.read_csv(ruta_entrada, sep=";", dtype=str, chunksize=tam_chunk,
                         encoding=codificacion, low_memory=False)
    for chunk in lector:
        chunk.columns = [c.strip().upper().replace("﻿", "") for c in chunk.columns]
        faltantes = [c for c in COLUMNAS if c not in chunk.columns]
        if faltantes:
            raise ValueError(f"Al archivo le faltan columnas esperadas: {faltantes}")
        chunk = chunk[list(COLUMNAS)].rename(columns=COLUMNAS)

        for col in ["anio", "cod_region", "cod_dependencia", "rural", "cod_ensenanza",
                    "grado", "genero", "edad", "promedio", "asistencia"]:
            chunk[col] = a_numero(chunk[col])

        if region is not None:
            chunk = chunk[chunk["cod_region"] == region]
        if anio is not None:
            chunk = chunk[chunk["anio"] == anio]
        # Solo enseñanza regular de niños y jóvenes (básica y media).
        chunk["nivel"] = chunk["cod_ensenanza"].apply(nivel_ensenanza)
        chunk = chunk[chunk["nivel"] != "Otra"]
        # Los trasladados siguen estudiando en otro colegio: no son ni éxito ni fracaso aquí.
        chunk = chunk[chunk["situacion_final"].str.strip().isin(["P", "R", "Y"])]
        partes.append(chunk)

    df = pd.concat(partes, ignore_index=True)
    df["situacion_final"] = df["situacion_final"].str.strip().map(SITUACION)
    df["dependencia"] = df["cod_dependencia"].map(DEPENDENCIA).fillna("Otra")
    df["genero"] = df["genero"].map(GENERO).fillna("Sin dato")
    df["zona"] = df["rural"].map({0: "Urbana", 1: "Rural"}).fillna("Sin dato")
    # El promedio 0 aparece en retirados sin notas: se marca como dato faltante.
    df.loc[df["promedio"] <= 0, "promedio"] = pd.NA
    df = df.drop(columns=["cod_dependencia", "rural", "cod_ensenanza"])
    df = df.drop_duplicates(subset=["id_estudiante", "rbd", "grado"])

    os.makedirs(os.path.dirname(ruta_salida) or ".", exist_ok=True)
    df.to_csv(ruta_salida, index=False, encoding="utf-8")
    print(f"Listo: {len(df):,} estudiantes guardados en {ruta_salida}")
    print(f"Tamaño: {os.path.getsize(ruta_salida) / 1_048_576:.1f} MB")
    return df


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Prepara el CSV del Mineduc para Aletheia Analytics")
    p.add_argument("entrada", help="CSV oficial descomprimido del Mineduc")
    p.add_argument("--salida", default="data/rendimiento_estudiantes.csv")
    p.add_argument("--region", type=int, default=None, help="Código de región (ej. 7 = Maule)")
    p.add_argument("--anio", type=int, default=None)
    a = p.parse_args()
    preparar(a.entrada, a.salida, a.region, a.anio)
