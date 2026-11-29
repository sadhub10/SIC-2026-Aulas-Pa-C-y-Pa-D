"""Estilo y piezas de interfaz compartidas por todas las páginas."""

from __future__ import annotations

import textwrap

import streamlit as st

# Paleta "galaxia": violeta profundo + ámbar. Distinta del reporte original.
TINTA = "#1B1230"
SECUNDARIO = "#6B6486"
FONDO = "#F6F3FC"
LINEA = "#E4DCF5"
GRILLA = "#ECE6F8"
VIOLETA = "#5B2EC9"
AMBAR = "#F5A524"
ROSA = "#E0457B"
MENTA = "#1FA39A"
# Años: rampa de un solo tono, del más antiguo (claro) al más reciente (oscuro).
ANIO_COLOR = {2019: "#C3B3F5", 2022: "#8B5CF0", 2026: "#2D1366"}
FUENTE = "Plus Jakarta Sans, Helvetica Neue, Arial, sans-serif"

INICIO = "Inicio.py"
SECCIONES = [
    {
        "n": 1,
        "ruta": "pages/1_IPC_y_canasta.py",
        "titulo": "IPC y costo de la canasta",
        "desc": "Cómo se movieron los precios al consumidor y cuánto costó la canasta básica de alimentos en 2019, 2022 y 2026.",
        "color": VIOLETA,
    },
    {
        "n": 2,
        "ruta": "pages/2_Salario_minimo.py",
        "titulo": "Salario mínimo",
        "desc": "Tasas de la Región 1 y la Región 2 en comercio al por menor y trabajo doméstico, según cada decreto.",
        "color": AMBAR,
    },
    {
        "n": 3,
        "ruta": "pages/3_Poder_adquisitivo.py",
        "titulo": "Poder adquisitivo",
        "desc": "Qué parte del salario se va en comida y cuántas horas de trabajo hacen falta para pagar la canasta.",
        "color": ROSA,
    },
    {
        "n": 4,
        "ruta": "pages/4_Supermercados.py",
        "titulo": "Supermercados",
        "desc": "Qué cadenas son más baratas, cuánto cambió el precio de los 59 productos y cuánto varía entre tiendas.",
        "color": MENTA,
    },
]


def balboas(valor: float) -> str:
    return f"B/. {valor:,.2f}"


def pct(valor: float, signo: bool = False) -> str:
    texto = f"{valor:+.1f}" if signo else f"{valor:.1f}"
    return f"{texto} %"


def sube_baja(nuevo: float, anterior: float) -> str:
    return "subió" if nuevo > anterior else "bajó"


def html(bloque: str) -> None:
    """Escribe HTML sin que Markdown lo tome por código (líneas sin sangría ni vacías)."""
    limpio = "\n".join(l.strip() for l in textwrap.dedent(bloque).splitlines() if l.strip())
    st.markdown(limpio, unsafe_allow_html=True)


def estilos() -> None:
    html(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
        html, body, [class*="css"], .stApp {{ font-family: {FUENTE}; }}
        .stApp {{ background: {FONDO}; color: {TINTA}; }}
        #MainMenu, footer, [data-testid="stHeader"], [data-testid="stToolbar"],
        [data-testid="stDecoration"], [data-testid="stSidebar"],
        [data-testid="stSidebarCollapsedControl"], [data-testid="stSidebarNav"],
        a[aria-label="Link to heading"] {{ display: none !important; }}
        .block-container {{ max-width: 1180px; padding: 1.4rem 1.4rem 2rem; }}
        div[data-testid="stVerticalBlock"] {{ gap: 0.6rem; }}

        .hero {{ position: relative; overflow: hidden; border-radius: 28px; padding: 2.6rem 2.4rem 2.4rem;
          color: #fff; background:
            radial-gradient(circle at 88% 12%, rgba(245,165,36,0.55), rgba(245,165,36,0) 34%),
            radial-gradient(circle at 70% 95%, rgba(224,69,123,0.40), rgba(224,69,123,0) 38%),
            linear-gradient(135deg, #1B1230 0%, #33177A 62%, #5B2EC9 100%); }}
        .hero .insignia {{ display: inline-block; padding: 0.38rem 0.9rem; border-radius: 999px; font-size: 0.82rem;
          font-weight: 700; letter-spacing: 0.04em; background: {AMBAR}; color: {TINTA}; }}
        .hero h1 {{ margin: 1rem 0 0.2rem; font-size: 3.4rem; font-weight: 800; letter-spacing: -0.03em; line-height: 1.02; color: #fff; }}
        .hero .proyecto {{ margin: 0; font-size: 1.35rem; font-weight: 600; color: #E7DEFF; }}
        .hero .resumen {{ margin: 1rem 0 0; max-width: 46rem; font-size: 1.02rem; line-height: 1.55; color: #D6CBF2; }}

        h2.sec {{ margin: 1.6rem 0 0.1rem; font-size: 1.45rem; font-weight: 800; letter-spacing: -0.02em; color: {TINTA}; }}
        p.sec-sub {{ margin: 0 0 0.4rem; font-size: 0.95rem; color: {SECUNDARIO}; }}

        .miembros {{ display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 0.8rem; }}
        .miembro {{ background: #fff; border: 1px solid {LINEA}; border-radius: 20px; padding: 1.3rem 0.8rem 1.1rem; text-align: center; }}
        .avatar {{ width: 62px; height: 62px; margin: 0 auto 0.75rem; border-radius: 50%; display: flex;
          align-items: center; justify-content: center; font-size: 1.25rem; font-weight: 800; }}
        .miembro .nombre {{ margin: 0; font-size: 1rem; font-weight: 700; line-height: 1.2; color: {TINTA}; }}
        .miembro .rol {{ margin: 0.25rem 0 0; font-size: 0.82rem; color: {SECUNDARIO}; }}

        .ficha {{ display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0.8rem; margin-top: 0.7rem; }}
        .ficha div {{ background: #fff; border: 1px solid {LINEA}; border-radius: 16px; padding: 0.9rem 1.1rem; }}
        .ficha b {{ display: block; font-size: 0.78rem; letter-spacing: 0.06em; text-transform: uppercase; color: {SECUNDARIO}; }}
        .ficha span {{ display: block; margin-top: 0.25rem; font-size: 1.02rem; font-weight: 700; color: {TINTA}; }}

        div[data-testid="stVerticalBlockBorderWrapper"] {{ background: #fff; border: 1px solid {LINEA} !important;
          border-radius: 22px !important; box-shadow: 0 6px 20px rgba(60, 30, 120, 0.06); }}
        .tarjeta-n {{ display: inline-flex; width: 38px; height: 38px; border-radius: 12px; align-items: center;
          justify-content: center; font-weight: 800; font-size: 1.05rem; color: #fff; }}
        .tarjeta-t {{ margin: 0.7rem 0 0.2rem; font-size: 1.25rem; font-weight: 800; letter-spacing: -0.01em; color: {TINTA}; }}
        .tarjeta-d {{ margin: 0 0 0.3rem; min-height: 3.3rem; font-size: 0.95rem; line-height: 1.45; color: {SECUNDARIO}; }}

        [data-testid="stPageLink"] a, a[data-testid="stPageLink-NavLink"] {{ background: {VIOLETA}; color: #fff !important;
          border-radius: 999px; padding: 0.5rem 1.2rem; justify-content: center; text-decoration: none; font-weight: 700;
          transition: background 0.15s ease; }}
        [data-testid="stPageLink"] a:hover, a[data-testid="stPageLink-NavLink"]:hover {{ background: #3F1D9A; }}
        [data-testid="stPageLink"] a p, a[data-testid="stPageLink-NavLink"] p {{ color: #fff !important; font-weight: 700; margin: 0; }}
        .atras [data-testid="stPageLink"] a, .atras a[data-testid="stPageLink-NavLink"] {{ background: #fff; border: 1px solid {LINEA}; }}

        .pie {{ margin-top: 1.6rem; padding-top: 1rem; border-top: 1px solid {LINEA}; font-size: 0.86rem; color: {SECUNDARIO}; text-align: center; }}

        .pag-cab {{ display: flex; gap: 1rem; align-items: center; margin: 0.6rem 0 0.2rem; }}
        .pag-num {{ flex: 0 0 auto; width: 52px; height: 52px; border-radius: 16px; display: flex; align-items: center;
          justify-content: center; font-size: 1.5rem; font-weight: 800; color: #fff; }}
        .pag-cab h1 {{ margin: 0; font-size: 2.1rem; font-weight: 800; letter-spacing: -0.025em; line-height: 1.1; color: {TINTA}; }}
        .pag-cab p {{ margin: 0.25rem 0 0; font-size: 1rem; color: {SECUNDARIO}; }}

        .kpis {{ display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 0.8rem; margin: 0.8rem 0 0.4rem; }}
        .kpi {{ background: #fff; border: 1px solid {LINEA}; border-radius: 18px; padding: 1rem 1.1rem; }}
        .kpi .v {{ margin: 0; font-size: 1.9rem; font-weight: 800; letter-spacing: -0.03em; line-height: 1.05; color: {VIOLETA}; }}
        .kpi .e {{ margin: 0.4rem 0 0; font-size: 0.92rem; font-weight: 700; line-height: 1.25; color: {TINTA}; }}
        .kpi .n {{ margin: 0.2rem 0 0; font-size: 0.8rem; line-height: 1.3; color: {SECUNDARIO}; }}

        .bloque {{ padding-top: 1.5rem; }}
        .bloque-t {{ margin: 0; font-size: 1.2rem; font-weight: 800; letter-spacing: -0.01em; color: {TINTA}; }}
        .bloque-s {{ margin: 0.15rem 0 0.2rem; font-size: 0.92rem; color: {SECUNDARIO}; }}
        .nota {{ margin: 0.2rem 0 0; font-size: 0.86rem; line-height: 1.4; color: {SECUNDARIO}; }}

        .caja {{ margin-top: 1.5rem; background: #fff; border: 1px solid {LINEA}; border-radius: 22px; padding: 1.4rem 1.6rem; }}
        .caja h3 {{ margin: 0 0 0.6rem; font-size: 1.15rem; font-weight: 800; color: {TINTA}; }}
        .caja ul {{ margin: 0; padding-left: 1.2rem; }}
        .caja li {{ margin: 0.45rem 0; font-size: 0.98rem; line-height: 1.5; color: {TINTA}; }}
        .caja.limites {{ background: #FFF8EA; border-color: #F6DEAE; }}

        @media (max-width: 900px) {{
          .miembros {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
          .ficha, .kpis {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
          .hero h1 {{ font-size: 2.5rem; }}
        }}
        </style>
        """
    )


def iniciar_pagina(titulo: str) -> None:
    """Primera llamada de cada página: configura y aplica el estilo."""
    st.set_page_config(
        page_title=f"{titulo} | Galaxy Vanguard",
        layout="wide",
        initial_sidebar_state="collapsed",
    )
    estilos()


def encabezado_pagina(n: int) -> None:
    sec = SECCIONES[n - 1]
    st.markdown('<div class="atras">', unsafe_allow_html=True)
    st.page_link(INICIO, label="← Menú principal")
    st.markdown("</div>", unsafe_allow_html=True)
    html(
        f"""
        <div class="pag-cab">
          <div class="pag-num" style="background:{sec['color']}">{n}</div>
          <div><h1>{sec['titulo']}</h1><p>{sec['desc']}</p></div>
        </div>
        """
    )


def kpis(items: list[tuple[str, str, str]]) -> None:
    celdas = "".join(
        f'<div class="kpi"><p class="v">{v}</p><p class="e">{e}</p><p class="n">{n}</p></div>' for v, e, n in items
    )
    html(f'<div class="kpis">{celdas}</div>')


def bloque(titulo: str, sub: str = "") -> None:
    html(f'<div class="bloque"><p class="bloque-t">{titulo}</p>' + (f'<p class="bloque-s">{sub}</p>' if sub else "") + "</div>")


def nota(texto: str) -> None:
    html(f'<p class="nota">{texto}</p>')


def caja(titulo: str, items: list[str], limites: bool = False) -> None:
    lis = "".join(f"<li>{i}</li>" for i in items)
    clase = "caja limites" if limites else "caja"
    html(f'<div class="{clase}"><h3>{titulo}</h3><ul>{lis}</ul></div>')


def navegacion_inferior(n: int) -> None:
    """Enlaces a la sección anterior, siguiente y al menú."""
    html('<div style="height:0.6rem"></div>')
    izq, centro, der = st.columns([1, 1, 1])
    with izq:
        if n > 1:
            ant = SECCIONES[n - 2]
            st.page_link(ant["ruta"], label=f"← {ant['titulo']}")
    with centro:
        st.page_link(INICIO, label="Menú principal")
    with der:
        if n < len(SECCIONES):
            sig = SECCIONES[n]
            st.page_link(sig["ruta"], label=f"{sig['titulo']} →")
    html('<p class="pie">Galaxy Vanguard · Samsung Innovation Campus 2026</p>')
