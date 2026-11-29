"""Menú principal: equipo, descripción del proyecto y acceso a las cuatro secciones.

Ejecutar desde la raíz del repo:  streamlit run streamlit_menu/Inicio.py
"""

from __future__ import annotations

import streamlit as st

from ui import AMBAR, MENTA, ROSA, SECCIONES, VIOLETA, html, iniciar_pagina

iniciar_pagina("Menú principal")

EQUIPO = "Galaxy Vanguard"
PROYECTO = "Salario mínimo y costo de la alimentación en Panamá"
INTEGRANTES = [
    "Luis Alain",
    "Erick Hou",
    "Carlos Ortiz",
    "Steven Batista",
    "Anthony Santamaría",
]
# (fondo suave, color del texto)
AVATARES = [("#EFE9FD", VIOLETA), ("#FFF1D6", "#B26B00"), ("#FCE4EC", "#B3235A"), ("#DDF3F1", "#117A73"), ("#E8E4F2", "#2D1366")]


def iniciales(nombre: str) -> str:
    partes = nombre.split()
    return (partes[0][0] + partes[-1][0]).upper()


html(
    f"""
    <div class="hero">
      <span class="insignia">SAMSUNG INNOVATION CAMPUS 2026</span>
      <h1>{EQUIPO}</h1>
      <p class="proyecto">{PROYECTO}</p>
      <p class="resumen">¿Cuánto del salario mínimo se va en comida en la provincia de Panamá?
      Comparamos el costo de la canasta básica con los salarios mínimos de 2019, 2022 y 2026,
      usando solo fuentes oficiales: INEC, ACODECO, MEF y Gaceta Oficial.</p>
    </div>
    """
)

html(
    """
    <div class="ficha">
      <div><b>Territorio</b><span>Provincia de Panamá</span></div>
      <div><b>Años comparados</b><span>2019 · 2022 · 2026</span></div>
      <div><b>Fuentes</b><span>INEC · ACODECO · MEF · Gaceta Oficial</span></div>
    </div>
    """
)

html('<h2 class="sec">Integrantes</h2><p class="sec-sub">Equipo Galaxy Vanguard, Samsung Innovation Campus 2026.</p>')
tarjetas = "".join(
    f'<div class="miembro"><div class="avatar" style="background:{AVATARES[i][0]};color:{AVATARES[i][1]}">{iniciales(n)}</div>'
    f'<p class="nombre">{n}</p><p class="rol">Estudiante</p></div>'
    for i, n in enumerate(INTEGRANTES)
)
html(f'<div class="miembros">{tarjetas}</div>')

html('<h2 class="sec">Explora el proyecto</h2><p class="sec-sub">Cada sección tiene su propia página con gráficas y conclusiones.</p>')
for fila in (SECCIONES[:2], SECCIONES[2:]):
    columnas = st.columns(2, gap="medium")
    for col, sec in zip(columnas, fila):
        with col:
            with st.container(border=True):
                html(
                    f"""
                    <span class="tarjeta-n" style="background:{sec['color']}">{sec['n']}</span>
                    <p class="tarjeta-t">{sec['titulo']}</p>
                    <p class="tarjeta-d">{sec['desc']}</p>
                    """
                )
                st.page_link(sec["ruta"], label="Abrir sección →")

html('<p class="pie">Galaxy Vanguard · Samsung Innovation Campus 2026</p>')
