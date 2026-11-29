"""Sección 1: IPC y costo de la canasta."""

import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import datos
import graficos as g
from ui import (balboas, bloque, caja, encabezado_pagina, iniciar_pagina, kpis, navegacion_inferior, nota, pct)

iniciar_pagina("IPC y costo de la canasta")
encabezado_pagina(1)

ipc, costo, _salario = datos.tablas_base()
c = datos.corte().set_index("anio")
inf = datos.inflacion().set_index("momento")

var_aco = (c.loc[2026, "acodeco_historico"] / c.loc[2019, "acodeco_historico"] - 1) * 100
var_mef = (c.loc[2026, "mef_cbfa"] / c.loc[2019, "mef_cbfa"] - 1) * 100

kpis(
    [
        (balboas(c.loc[2026, "acodeco_historico"]), "Canasta ACODECO, junio 2026", f"{pct(var_aco, True)} frente a junio de 2019"),
        (balboas(c.loc[2026, "mef_cbfa"]), "Canasta MEF, junio 2026", f"{pct(var_mef, True)} frente a junio de 2019"),
        (pct(inf.loc["2022", "alimentos"], True), "Inflación de alimentos, 2022", f"El total fue {pct(inf.loc['2022', 'total'], True)} (INEC, Cuadro 5)"),
        (pct(inf.loc["oct 2026", "alimentos"], True), "Inflación de alimentos, oct 2026", f"El total fue {pct(inf.loc['oct 2026', 'total'], True)} (INEC, Cuadro 7)"),
    ]
)

bloque("Costo mensual de la canasta", "Una línea por año. ACODECO y MEF miden canastas distintas y van por separado.")
izq, der = st.columns(2, gap="large")
with izq:
    st.markdown("**Canasta ACODECO** (59 productos, precios de supermercado)")
    st.plotly_chart(g.costo_mensual(costo, "acodeco_historico"), width="stretch", config={"displayModeBar": False})
with der:
    st.markdown("**Canasta MEF** (costo calórico familiar)")
    st.plotly_chart(g.costo_mensual(costo, "mef_cbfa"), width="stretch", config={"displayModeBar": False})
nota("ACODECO: 2019 y 2022 completos, 2026 de enero a agosto. MEF: agosto de 2022 no está publicado y no se interpoló.")

bloque("Inflación publicada por el INEC", "Variación interanual ya calculada por el INEC. Total frente a alimentos.")
st.plotly_chart(g.inflacion(datos.inflacion()), width="stretch", config={"displayModeBar": False})
nota("2019 y 2022: variación anual del Cuadro 5 (base 2013=100). Octubre 2026 contra octubre 2025: Cuadro 7 (base 2024=100).")

bloque("Niveles del índice de precios", "Cada gráfica usa una sola base. No se pueden poner en el mismo eje.")
st.markdown("**Base 2013 = 100** · Panamá y San Miguelito · 2019 y 2022")
st.plotly_chart(g.ipc_base_2013(ipc), width="stretch", config={"displayModeBar": False})
st.markdown("**Base 2024 = 100** · Provincia de Panamá · diciembre 2025 a octubre 2026")
st.plotly_chart(g.ipc_base_2024(ipc), width="stretch", config={"displayModeBar": False})
nota("Desde septiembre de 2025 el INEC publica con otra base y otra geografía, y no hay un factor oficial de enlace para esta serie. Por eso no se compara el nivel de 2026 con el de 2019 o 2022.")

d13 = ipc[(ipc["base"] == "2013=100") & (ipc["mes"] == 6)]
ali = d13[d13["grupo"] == "alimentos_y_bebidas_no_alcoholicas"].set_index("anio")["indice"]
tot = d13[d13["grupo"] == "total"].set_index("anio")["indice"]
caja(
    "Lo que muestran los datos",
    [
        f"La canasta de ACODECO pasó de {balboas(c.loc[2019, 'acodeco_historico'])} a {balboas(c.loc[2026, 'acodeco_historico'])} entre junio de 2019 y junio de 2026 ({pct(var_aco, True)}). La del MEF subió {pct(var_mef, True)}.",
        f"En 2022 la inflación de alimentos ({pct(inf.loc['2022', 'alimentos'], True)}) fue mayor que la general ({pct(inf.loc['2022', 'total'], True)}). En octubre de 2026 ocurre lo contrario: alimentos {pct(inf.loc['oct 2026', 'alimentos'], True)} y total {pct(inf.loc['oct 2026', 'total'], True)}.",
        f"Dentro de la base 2013, el índice de alimentos de junio pasó de {ali[2019]:.1f} (2019) a {ali[2022]:.1f} (2022), es decir {pct((ali[2022] / ali[2019] - 1) * 100, True)}; el índice total pasó de {tot[2019]:.1f} a {tot[2022]:.1f}.",
    ],
)
caja(
    "Límites a tener presentes",
    [
        "Son tres momentos (2019, 2022 y 2026), no una serie anual: se ve la tendencia, no lo que pasó en los años intermedios.",
        "La canasta de ACODECO y la del MEF no se promedian ni se comparan entre sí: miden cosas distintas.",
        "Estas cifras describen cuánto cambiaron los precios; no explican por qué cambiaron.",
    ],
    limites=True,
)
navegacion_inferior(1)
