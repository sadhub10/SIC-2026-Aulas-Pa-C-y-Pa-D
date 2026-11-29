import re
import pandas as pd


def _validar_columnas(df, requeridas, nombre):
    faltantes = set(requeridas) - set(df.columns)
    if faltantes:
        raise ValueError(
            f"{nombre}: faltan columnas {sorted(faltantes)}. "
            f"Columnas encontradas: {list(df.columns)}"
        )


def _texto(serie):
    return serie.astype("string").str.strip()


def limpiar_canasta_detallada(df):
    """Limpia el detalle y conserva los nulos válidos de subcategoria."""
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    requeridas = {
        "año", "mes", "categoria", "subcategoria",
        "producto", "tipo", "costo_balboas"
    }
    _validar_columnas(df, requeridas, "dataset_analisis.csv")

    for col in ["categoria", "subcategoria", "producto", "tipo"]:
        df[col] = _texto(df[col])
    df["tipo"] = df["tipo"].str.lower()
    for col in ["año", "mes", "costo_balboas"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["año", "mes", "categoria", "producto", "tipo", "costo_balboas"])
    df["año"] = df["año"].astype(int)
    df["mes"] = df["mes"].astype(int)

    if not df["mes"].between(1, 12).all():
        raise ValueError("dataset_analisis.csv contiene meses fuera del rango 1–12.")
    if (df["costo_balboas"] < 0).any():
        raise ValueError("dataset_analisis.csv contiene costos negativos.")
    return df.sort_values(["año", "mes", "tipo", "categoria", "producto"]).reset_index(drop=True)


def limpiar_totales_canasta(df):
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    _validar_columnas(df, {"año", "mes", "categoria", "costo_balboas"}, "total.csv")

    df["categoria"] = _texto(df["categoria"]).str.upper()
    for col in ["año", "mes", "costo_balboas"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["año", "mes", "categoria", "costo_balboas"])
    df["año"] = df["año"].astype(int)
    df["mes"] = df["mes"].astype(int)

    if not df["mes"].between(1, 12).all():
        raise ValueError("total.csv contiene meses fuera del rango 1–12.")
    if (df["costo_balboas"] < 0).any():
        raise ValueError("total.csv contiene costos negativos.")
    if df.duplicated(["año", "mes", "categoria"]).any():
        raise ValueError("total.csv contiene duplicados por año, mes y categoría.")
    return df.sort_values(["año", "mes"]).reset_index(drop=True)


def transformar_salarios(df):
    """
    Pasa salarios.csv de formato ancho a largo.
    Identifica el primer campo como indicador y convierte los años
    quitando las comas usadas como separadores de miles.
    """
    df = df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    columnas_anio = [c for c in df.columns if re.fullmatch(r"\d{4}", str(c).strip())]
    columna_sector = next(
        (c for c in df.columns if str(c).strip().lower() == "sector"), None
    )
    if columna_sector is None or not columnas_anio:
        raise ValueError("salarios.csv debe incluir Sector y columnas de años (ej. 2020).")

    columnas_indicador = [
        c for c in df.columns if c not in columnas_anio and c != columna_sector
    ]
    if len(columnas_indicador) != 1:
        raise ValueError("No se pudo identificar la columna de indicador de salarios.")

    df = df.rename(columns={
        columna_sector: "sector",
        columnas_indicador[0]: "indicador",
    })
    df["sector"] = _texto(df["sector"])
    df["indicador"] = _texto(df["indicador"])

    for col in columnas_anio:
        df[col] = pd.to_numeric(
            df[col].astype("string").str.replace(",", "", regex=False).str.strip(),
            errors="coerce",
        )

    largo = df.melt(
        id_vars=["indicador", "sector"],
        value_vars=columnas_anio,
        var_name="año",
        value_name="valor",
    )
    largo["año"] = largo["año"].astype(int)
    largo = largo.dropna(subset=["indicador", "sector", "valor"])
    return largo.sort_values(["año", "sector", "indicador"]).reset_index(drop=True)
