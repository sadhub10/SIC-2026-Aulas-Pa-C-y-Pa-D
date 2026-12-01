"""
PASO 1 · Preparación de los datos (se ejecuta una sola vez)

Lee los archivos oficiales del Mineduc (Chile) de 2007, 2019 y 2025, se queda con las
columnas que usa el proyecto y con los estudiantes de la Región del Maule (enseñanza
básica y media regular), y guarda un CSV liviano por año en la carpeta data/.

Contenidos de clase: diccionarios, listas, funciones, ciclos for, condicionales y pandas
(DataFrame, filtros por columnas).
"""
import pandas as pd

# Ruta de cada archivo oficial descomprimido (cámbiala si está en otra carpeta)
ARCHIVOS = {
    2007: "datos_originales/Rendimiento por estudiante 2007.csv",
    2019: "datos_originales/20200220_Rendimiento_2019_20200131_PUBL.csv",
    2025: "datos_originales/20260210_Rendimiento_2025_20260202_WEB.csv",
}

REGION = 7  # Región del Maule

# Columnas del archivo oficial -> nombre en el proyecto (existen en los tres años)
COLUMNAS = {
    "AGNO": "anio",
    "MRUN": "id_estudiante",
    "COD_REG_RBD": "region",
    "RURAL_RBD": "rural",
    "COD_ENSE": "cod_ensenanza",
    "GEN_ALU": "genero",
    "PROM_GRAL": "promedio",
    "ASISTENCIA": "asistencia",
    "SIT_FIN_R": "situacion",
}

# Los archivos nuevos vienen en UTF-8 (con marca BOM) y el de 2007 en latin-1
CODIFICACION = {2007: "latin-1", 2019: "utf-8-sig", 2025: "utf-8-sig"}

SITUACION = {"P": "Promovido", "R": "Reprobado", "Y": "Retirado"}


def nivel_ensenanza(codigo):
    """Agrupa el código de enseñanza del Mineduc en tres niveles."""
    if codigo == 110:
        return "Básica"
    elif codigo == 310:
        return "Media científico-humanista"
    elif codigo in [410, 510, 610, 710, 810, 910]:
        return "Media técnico-profesional"
    else:
        return "Otra"


def preparar_anio(anio, ruta):
    print(f"Leyendo {anio}...")
    df = pd.read_csv(ruta, sep=";", usecols=list(COLUMNAS.keys()), dtype=str,
                     encoding=CODIFICACION[anio])
    df = df.rename(columns=COLUMNAS)

    # Textos a números (el Mineduc usa coma decimal: "5,8" -> 5.8)
    df["region"] = df["region"].astype(int)
    df["cod_ensenanza"] = df["cod_ensenanza"].astype(int)
    df["promedio"] = df["promedio"].str.replace(",", ".").str.strip()
    df["promedio"] = pd.to_numeric(df["promedio"], errors="coerce")
    df["asistencia"] = pd.to_numeric(df["asistencia"], errors="coerce")
    df["situacion"] = df["situacion"].str.strip()

    # Filtros: región, enseñanza regular y situaciones con resultado final
    df = df[df["region"] == REGION]
    df["nivel"] = [nivel_ensenanza(c) for c in df["cod_ensenanza"]]
    df = df[df["nivel"] != "Otra"]
    df = df[df["situacion"].isin(["P", "R", "Y"])]

    # Columnas finales en palabras
    df["situacion"] = [SITUACION[s] for s in df["situacion"]]
    df["genero"] = ["Hombre" if g == "1" else "Mujer" for g in df["genero"]]
    df["zona"] = ["Rural" if r == "1" else "Urbana" for r in df["rural"]]
    # Los retirados no tienen promedio (aparece 0)
    df.loc[df["promedio"] <= 0, "promedio"] = None

    df = df[["anio", "id_estudiante", "nivel", "genero", "zona",
             "promedio", "asistencia", "situacion"]]
    salida = f"data/maule_{anio}.csv"
    df.to_csv(salida, index=False, encoding="utf-8")
    print(f"  {len(df):,} estudiantes guardados en {salida}")


if __name__ == "__main__":
    for anio in ARCHIVOS:
        preparar_anio(anio, ARCHIVOS[anio])
