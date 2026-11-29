"""Sección 4: supermercados, precios por cadena y por producto."""

import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import datos
import graficos as g
from ui import (balboas, bloque, caja, encabezado_pagina, iniciar_pagina, kpis, navegacion_inferior, nota)

iniciar_pagina("Supermercados")
encabezado_pagina(4)

idx = datos.indice_cadena().set_index("grupo")
est = datos.costo_estimado()
prod = datos.productos()
disp = datos.dispersion()

col = "Cambio 2019→2026 (%)"
mediana = float(prod[col].median())
suben = int((prod[col] > 0).sum())
dup = int((disp["max/min"] >= 2).sum())
barata = idx["2026"].dropna().idxmin()
cara = idx["2026"].dropna().idxmax()

kpis(
    [
        (f"{mediana:+.0f} %", "Cambio mediano de los 59 productos", "Precio mediano entre tiendas, 2019 a 2026"),
        (f"{suben} de {len(prod)}", "Productos que subieron de precio", "Entre 2019 y 2026"),
        (f"{dup} de {len(disp)}", "Productos con máximo ≥ 2× el mínimo", "Septiembre 2026, entre tiendas"),
        (f"{idx.loc['Xtra', '2026']:.0f} vs {idx.loc['minisúper', '2026']:.0f}", "Índice 2026: Xtra frente a minisúper", "100 = tienda típica"),
    ]
)

bloque("Qué cadenas son más caras o más baratas", "Índice de precio relativo: 100 es la tienda típica; 110, un 10 % más cara; 90, un 10 % más barata.")
st.plotly_chart(g.indice_cadenas(datos.indice_cadena()), width="stretch", config={"displayModeBar": False})
nota("Grupos con 1 a 3 tiendas (Riba Smith, El Fuerte, frutería, cadena en rutas, Casa de la Carne) son poco representativos: se interpretan con cuidado. El detalle del número de tiendas aparece al pasar el cursor.")

bloque("¿Dónde rinde más la canasta? (estimación)", "Costo oficial de ACODECO en junio × índice de la cadena ÷ 100.")
st.plotly_chart(g.costo_cadenas(est, datos.CADENAS_COSTO), width="stretch", config={"displayModeBar": False})
nota("Es una estimación, no el costo exacto en cada tienda: ACODECO no publica las cantidades por producto. En 2026 el índice es de septiembre (2.ª quincena).")

izq, der = st.columns(2, gap="large")
with izq:
    bloque("Productos que más subieron", "Cambio del precio mediano, 2019 a 2026.")
    st.plotly_chart(g.productos(prod, True), width="stretch", config={"displayModeBar": False})
with der:
    bloque("Productos que menos subieron o bajaron", "Cambio del precio mediano, 2019 a 2026.")
    st.plotly_chart(g.productos(prod, False), width="stretch", config={"displayModeBar": False})

bloque("Cuánto varía el precio entre tiendas (septiembre 2026)", "Los 10 productos con mayor diferencia entre la tienda más cara y la más barata.")
st.plotly_chart(g.dispersion(disp), width="stretch", config={"displayModeBar": False})

NOMBRE = {"Machetazo": "El Machetazo", "minisúper": "minisúper", "abarrotería": "abarrotería", "frutería": "frutería", "cadena en rutas": "cadena en rutas"}
idx26 = idx["2026"].dropna()
debajo = ", ".join(NOMBRE.get(n, n) for n in idx26[idx26 < 100].sort_values().index)
encima = ", ".join(NOMBRE.get(n, n) for n in idx26[idx26 > 100].sort_values().index)
top = prod.nlargest(1, col).iloc[0]
cx, cm = est.loc["Xtra", "2026"], est.loc["Minisúper", "2026"]
caja(
    "Lo que muestran los datos",
    [
        f"En 2026, {barata} es el grupo con el índice más bajo ({idx.loc[barata, '2026']:.1f}) y {cara} el más alto ({idx.loc[cara, '2026']:.1f}). Por debajo de 100 (más baratos que la tienda típica) quedan: {debajo}. Por encima: {encima}.",
        f"Con la estimación, la canasta costaría cerca de {balboas(cx)} en Xtra frente a {balboas(cm)} en un minisúper, una diferencia de {balboas(cm - cx)} al mes.",
        f"El precio mediano de {suben} de los {len(prod)} productos subió entre 2019 y 2026, con un cambio mediano de {mediana:+.0f} %. El que más subió fue {top['producto_estandar']} ({top[col]:+.0f} %).",
        f"En {dup} de {len(disp)} productos, la tienda más cara cobra al menos el doble que la más barata, así que comparar tiendas puede ahorrar dinero.",
    ],
)
caja(
    "Límites a tener presentes",
    [
        "Los cortes no son homogéneos: 2019 va de marzo a diciembre, 2022 de enero a junio y 2026 es una sola quincena de septiembre.",
        "Las tiendas que reportan cambian entre cortes, y las frutas y verduras varían por temporada.",
        "El índice es relativo (no un costo de canasta) y solo cubre Panamá y San Miguelito. Puede haber errores de captura en la fuente.",
    ],
    limites=True,
)
navegacion_inferior(4)
