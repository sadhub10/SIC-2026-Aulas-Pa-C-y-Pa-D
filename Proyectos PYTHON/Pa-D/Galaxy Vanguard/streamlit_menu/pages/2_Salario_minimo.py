"""Sección 2: salario mínimo, Región 1 y Región 2."""

import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import datos
import graficos as g
from ui import (balboas, bloque, caja, encabezado_pagina, iniciar_pagina, kpis, navegacion_inferior, nota, pct)

iniciar_pagina("Salario mínimo")
encabezado_pagina(2)

_ipc, _costo, sal = datos.tablas_base()


def mensual(cat: str, reg: int, anio: int) -> float:
    f = sal[(sal["categoria"] == cat) & (sal["region"] == reg) & (sal["anio_analisis"] == anio)]
    return float(f["salario_mensual"].iloc[0])


def cambio(cat: str, reg: int, a: int, b: int) -> float:
    return (mensual(cat, reg, b) / mensual(cat, reg, a) - 1) * 100


kpis(
    [
        (balboas(mensual("gran_empresa", 1, 2026)), "Región 1, gran empresa, 2026", f"{pct(cambio('gran_empresa', 1, 2019, 2026), True)} frente a 2019"),
        (balboas(mensual("pequena", 1, 2026)), "Región 1, pequeña empresa, 2026", f"{pct(cambio('pequena', 1, 2019, 2026), True)} frente a 2019"),
        (balboas(mensual("domestico", 1, 2026)), "Región 1, trabajo doméstico, 2026", f"{pct(cambio('domestico', 1, 2019, 2026), True)} frente a 2019"),
        (balboas(mensual("gran_empresa", 1, 2026) - mensual("gran_empresa", 2, 2026)), "Brecha R1 − R2, gran empresa, 2026", f"R1 está {pct((mensual('gran_empresa', 1, 2026) / mensual('gran_empresa', 2, 2026) - 1) * 100)} sobre R2"),
    ]
)

bloque("Salario mensual por categoría y región", "Comercio al por menor: tasa por hora × 208. Trabajo doméstico: mensual oficial del decreto.")
st.plotly_chart(g.salario_barras(sal), width="stretch", config={"displayModeBar": False})
nota("Decretos: DE 75/2017 (2019), DE 74/2021 (2022) y DE 13/2025 (2026). Se muestran las categorías que existen en los tres años.")

bloque("Brecha entre regiones", "Cuántos balboas más recibe la Región 1 que la Región 2.")
st.plotly_chart(g.brecha(sal), width="stretch", config={"displayModeBar": False})

bloque("Aumento entre decretos", "Cambio porcentual del salario mensual entre un decreto y el siguiente.")
st.plotly_chart(g.aumento_salario(sal), width="stretch", config={"displayModeBar": False})

bloque("Supermercados de 5 o más sucursales", "Categoría que solo existe en los decretos de 2022 y 2026.")
sup = sal[sal["categoria"] == "supermercados_5_plus"].pivot_table(index="anio_analisis", columns="region", values="salario_mensual")
sup.index = [str(i) for i in sup.index]
sup.columns = ["Región 1 (B/. al mes)", "Región 2 (B/. al mes)"]
st.dataframe(sup.round(2), width="stretch")

with st.expander("Ver la tabla completa de salarios"):
    st.dataframe(sal.drop(columns=["fecha_inicio"]), width="stretch", hide_index=True)

caja(
    "Lo que muestran los datos",
    [
        f"En comercio, gran empresa, Región 1, el salario pasó de {balboas(mensual('gran_empresa', 1, 2019))} a {balboas(mensual('gran_empresa', 1, 2022))} y luego a {balboas(mensual('gran_empresa', 1, 2026))}: {pct(cambio('gran_empresa', 1, 2019, 2022), True)} entre 2019 y 2022 y {pct(cambio('gran_empresa', 1, 2022, 2026), True)} entre 2022 y 2026.",
        f"El trabajo doméstico es la categoría con mayor aumento porcentual: {pct(cambio('domestico', 1, 2019, 2026), True)} en la Región 1 entre 2019 y 2026, frente a {pct(cambio('gran_empresa', 1, 2019, 2026), True)} en gran empresa. Parte de esa diferencia puede deberse a que parte de un monto más bajo.",
        f"La Región 1 paga más que la Región 2 en todas las categorías. En gran empresa la brecha en balboas pasó de {balboas(mensual('gran_empresa', 1, 2019) - mensual('gran_empresa', 2, 2019))} a {balboas(mensual('gran_empresa', 1, 2026) - mensual('gran_empresa', 2, 2026))}, pero en porcentaje se mantiene casi igual.",
    ],
)
caja(
    "Límites a tener presentes",
    [
        "Las tasas de comercio son por hora; el mensual es una equivalencia (hora × 208), no un monto impreso en el decreto.",
        "El salario es el mismo durante todo el año de análisis, y solo hay tres decretos: se ve el cambio entre ellos, no una serie anual.",
        "La Región 2 no se cruza con la canasta: la canasta que se usa es la de la provincia de Panamá (Región 1).",
    ],
    limites=True,
)
navegacion_inferior(2)
