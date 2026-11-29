"""Lectura de datos ya limpios. No se recalcula nada: se usan los mismos cortes del análisis."""

from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.consulta_ipc_canasta import cargar_datos, corte_junio, inflacion_oficial  # noqa: E402

TABLAS = ROOT / "outputs" / "tablas"
SUPER = TABLAS / "04_supermercados_tablas"

# (nombre en la tabla de índices, nombre en la tabla de costo estimado, nombre para mostrar)
CADENAS_COSTO = [
    ("Xtra", "Xtra", "Xtra"),
    ("Machetazo", "El Machetazo", "El Machetazo"),
    ("Super 99", "Super 99", "Super 99"),
    ("Rey", "Rey", "Rey"),
    ("Riba Smith", "Riba Smith", "Riba Smith"),
    ("minisúper", "Minisúper", "Minisúper"),
]


@st.cache_data
def tablas_base():
    ipc, costo, salario = cargar_datos(ROOT / "data" / "processed")
    salario["region"] = salario["region"].astype(int)
    return ipc, costo, salario


@st.cache_data
def corte() -> pd.DataFrame:
    _ipc, costo, salario = tablas_base()
    c = corte_junio(costo, salario).copy()
    base_mef = float(c.loc[c["anio"].eq(2019), "mef_cbfa"].iloc[0])
    c["var_mef_pct"] = (c["mef_cbfa"] / base_mef - 1) * 100
    return c


@st.cache_data
def inflacion() -> pd.DataFrame:
    ipc, _costo, _salario = tablas_base()
    return inflacion_oficial(ipc)


@st.cache_data
def poder() -> pd.DataFrame:
    return pd.read_csv(TABLAS / "03_poder_adquisitivo.csv", parse_dates=["fecha"])


@st.cache_data
def indice_cadena() -> pd.DataFrame:
    return pd.read_csv(SUPER / "supermercados_indice_cadena.csv")


@st.cache_data
def costo_estimado() -> pd.DataFrame:
    return pd.read_csv(SUPER / "supermercados_costo_estimado.csv", index_col=0)


@st.cache_data
def productos() -> pd.DataFrame:
    return pd.read_csv(SUPER / "supermercados_59_productos.csv")


@st.cache_data
def dispersion() -> pd.DataFrame:
    return pd.read_csv(SUPER / "supermercados_dispersion_2026.csv")
