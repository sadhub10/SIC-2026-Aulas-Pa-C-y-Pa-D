"""Sección 3: poder adquisitivo, canasta frente a salario de la Región 1."""

import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import datos
import graficos as g
from ui import (balboas, bloque, caja, encabezado_pagina, iniciar_pagina, kpis, navegacion_inferior, nota, pct, sube_baja)

iniciar_pagina("Poder adquisitivo")
encabezado_pagina(3)

c = datos.corte().set_index("anio")
poder = datos.poder()
hj = poder[poder["mes"] == 6].set_index(["fuente", "anio"])["horas_para_pagar"]
h_aco = {a: float(hj[("acodeco_historico", a)]) for a in (2019, 2022, 2026)}
h_mef = {a: float(hj[("mef_cbfa", a)]) for a in (2019, 2022, 2026)}

kpis(
    [
        (pct(c.loc[2026, "pct_salario_acodeco"]), "Del salario se va en la canasta ACODECO", f"Junio 2026. En junio 2019 era {pct(c.loc[2019, 'pct_salario_acodeco'])}"),
        (pct(c.loc[2026, "pct_salario_mef"]), "Del salario se va en la canasta MEF", f"Junio 2026. En junio 2019 era {pct(c.loc[2019, 'pct_salario_mef'])}"),
        (f"{h_aco[2026]:.0f} h", "Para pagar la canasta ACODECO", f"Junio 2026. En 2019 eran {h_aco[2019]:.0f} h"),
        (balboas(c.loc[2026, "salario_mensual"]), "Salario de referencia, 2026", "Región 1, comercio, gran empresa"),
    ]
)

bloque("Qué parte del salario se va en comida", "Costo de la canasta de junio dividido entre el salario mensual de referencia.")
st.plotly_chart(g.pct_salario(c.reset_index()), width="stretch", config={"displayModeBar": False})
nota("Salario de referencia: Región 1, comercio al por menor, gran empresa (hora × 208). ACODECO y MEF van en paralelo, nunca se promedian.")

bloque("¿Qué tan estable es ese porcentaje durante el año?", "Todos los meses disponibles de cada fuente. Los huecos son meses sin dato.")
st.plotly_chart(g.pct_mensual(poder), width="stretch", config={"displayModeBar": False})
nota("MEF no publicó agosto de 2022 y el costo de 2026 llega hasta agosto. No se rellenó ningún mes.")

izq, der = st.columns(2, gap="large")
with izq:
    bloque("Horas de trabajo para pagar la canasta", "Costo de la canasta de junio ÷ tasa por hora.")
    st.plotly_chart(g.horas(poder), width="stretch", config={"displayModeBar": False})
with der:
    bloque("¿La comida subió más que el salario?", "Cambio frente a junio de 2019.")
    st.plotly_chart(g.var_vs_2019(c.reset_index()), width="stretch", config={"displayModeBar": False})

caja(
    "Lo que muestran los datos",
    [
        f"Con la canasta de ACODECO, la parte del salario que se va en comida {sube_baja(c.loc[2022, 'pct_salario_acodeco'], c.loc[2019, 'pct_salario_acodeco'])} de {pct(c.loc[2019, 'pct_salario_acodeco'])} (2019) a {pct(c.loc[2022, 'pct_salario_acodeco'])} (2022) y luego {sube_baja(c.loc[2026, 'pct_salario_acodeco'], c.loc[2022, 'pct_salario_acodeco'])} a {pct(c.loc[2026, 'pct_salario_acodeco'])} (2026). En 2026 sigue por encima del nivel de 2019.",
        f"Entre 2019 y 2022 la canasta ACODECO subió {pct(c.loc[2022, 'var_canasta_pct'], True)} y el salario {pct(c.loc[2022, 'var_salario_pct'], True)}. Entre 2019 y 2026 la canasta subió {pct(c.loc[2026, 'var_canasta_pct'], True)} y el salario {pct(c.loc[2026, 'var_salario_pct'], True)}.",
        f"Con la canasta del MEF la lectura cambia: el porcentaje pasó de {pct(c.loc[2019, 'pct_salario_mef'])} a {pct(c.loc[2022, 'pct_salario_mef'])} y a {pct(c.loc[2026, 'pct_salario_mef'])}, y las horas necesarias van de {h_mef[2019]:.0f} a {h_mef[2026]:.0f}. La conclusión depende de qué canasta se use, por eso se muestran las dos.",
    ],
)
caja(
    "Límites a tener presentes",
    [
        "Es un salario individual frente a una canasta de 59 productos (ACODECO) o a un costo calórico familiar (MEF): son referencias, no el gasto real de un hogar.",
        "El salario se toma constante dentro de cada año y el costo de 2026 llega solo hasta agosto.",
        "Con tres cortes (2019, 2022 y 2026) se ve la tendencia, no la evolución mes a mes de los años intermedios. Otras categorías de salario cambian el porcentaje.",
    ],
    limites=True,
)
navegacion_inferior(3)
