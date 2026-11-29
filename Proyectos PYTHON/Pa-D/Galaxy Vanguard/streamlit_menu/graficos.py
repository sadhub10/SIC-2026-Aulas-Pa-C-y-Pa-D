"""Figuras Plotly con la paleta del menú. Las cifras salen de las tablas ya limpias."""

from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from ui import AMBAR, ANIO_COLOR, FUENTE, GRILLA, LINEA, ROSA, SECUNDARIO, TINTA, VIOLETA

MESES = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
ETIQUETA_CAT = {
    "pequena": "Comercio, pequeña empresa",
    "gran_empresa": "Comercio, gran empresa",
    "supermercados_5_plus": "Comercio, supermercados 5+",
    "domestico": "Trabajo doméstico",
}
FUENTE_NOMBRE = {"acodeco_historico": "ACODECO", "mef_cbfa": "MEF"}


def _base(fig: go.Figure, alto: int = 380, subplots: bool = False) -> go.Figure:
    fig.update_layout(
        height=alto,
        margin=dict(l=6, r=6, t=84 if subplots else 44, b=6),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family=FUENTE, size=13, color=TINTA),
        legend=dict(orientation="h", y=1.22 if subplots else 1.14, x=0, title_text="", font=dict(size=13)),
        hoverlabel=dict(font=dict(family=FUENTE)),
        bargap=0.28,
    )
    fig.update_xaxes(showgrid=False, linecolor=LINEA, ticks="")
    fig.update_yaxes(gridcolor=GRILLA, zeroline=False, ticks="")
    fig.update_annotations(font=dict(family=FUENTE, size=14, color=TINTA))
    return fig


# ---------- 1. IPC y canasta ----------
def costo_mensual(costo: pd.DataFrame, fuente: str) -> go.Figure:
    d = costo[costo["fuente"] == fuente]
    fig = go.Figure()
    for anio in (2019, 2022, 2026):
        s = d[d["anio"] == anio].sort_values("mes")
        fig.add_scatter(
            x=[MESES[m - 1] for m in s["mes"]],
            y=s["costo_total"],
            mode="lines+markers",
            name=str(anio),
            line=dict(color=ANIO_COLOR[anio], width=3),
            marker=dict(size=6),
            hovertemplate="%{x} · %{fullData.name}<br>B/. %{y:,.2f}<extra></extra>",
        )
    fig.update_xaxes(categoryorder="array", categoryarray=MESES)
    fig.update_yaxes(tickprefix="B/. ")
    return _base(fig, 350)


def ipc_base_2013(ipc: pd.DataFrame) -> go.Figure:
    fig = make_subplots(rows=1, cols=2, subplot_titles=("Total", "Alimentos y bebidas no alcohólicas"))
    d = ipc[ipc["base"] == "2013=100"]
    for col, grupo in enumerate(("total", "alimentos_y_bebidas_no_alcoholicas"), start=1):
        for anio in (2019, 2022):
            s = d[(d["grupo"] == grupo) & (d["anio"] == anio)].sort_values("mes")
            fig.add_scatter(
                x=[MESES[m - 1] for m in s["mes"]],
                y=s["indice"],
                mode="lines+markers",
                name=str(anio),
                legendgroup=str(anio),
                showlegend=(col == 1),
                line=dict(color=ANIO_COLOR[anio], width=3),
                marker=dict(size=6),
                hovertemplate="%{x} " + str(anio) + "<br>Índice %{y:.1f}<extra></extra>",
                row=1,
                col=col,
            )
    fig.update_xaxes(categoryorder="array", categoryarray=MESES)
    return _base(fig, 360, subplots=True)


def ipc_base_2024(ipc: pd.DataFrame) -> go.Figure:
    d = ipc[ipc["base"] == "2024=100"].sort_values("fecha")
    fig = go.Figure()
    for grupo, nombre, color in (
        ("total", "Total", VIOLETA),
        ("alimentos_y_bebidas_no_alcoholicas", "Alimentos y bebidas no alcohólicas", AMBAR),
    ):
        s = d[d["grupo"] == grupo]
        fig.add_scatter(
            x=s["fecha"],
            y=s["indice"],
            mode="lines+markers",
            name=nombre,
            line=dict(color=color, width=3),
            marker=dict(size=7),
            hovertemplate="%{x|%b %Y}<br>Índice %{y:.1f}<extra></extra>",
        )
    fig.update_xaxes(tickformat="%b %Y")
    return _base(fig, 340)


def inflacion(inf: pd.DataFrame) -> go.Figure:
    etiquetas = [e.replace("\n", "<br>") for e in inf["etiqueta"]]
    fig = go.Figure()
    fig.add_bar(x=etiquetas, y=inf["total"], name="Total", marker_color=VIOLETA, text=[f"{v:+.1f} %" for v in inf["total"]], textposition="outside")
    fig.add_bar(x=etiquetas, y=inf["alimentos"], name="Alimentos", marker_color=AMBAR, text=[f"{v:+.1f} %" for v in inf["alimentos"]], textposition="outside")
    fig.update_layout(barmode="group")
    fig.update_yaxes(title_text="Variación interanual (%)")
    return _base(fig, 360)


# ---------- 2. Salario mínimo ----------
def salario_barras(salario: pd.DataFrame) -> go.Figure:
    cats = ["pequena", "gran_empresa", "domestico"]
    fig = make_subplots(rows=1, cols=3, shared_yaxes=True, subplot_titles=[ETIQUETA_CAT[c] for c in cats])
    for col, cat in enumerate(cats, start=1):
        for reg, color in ((1, VIOLETA), (2, AMBAR)):
            s = salario[(salario["categoria"] == cat) & (salario["region"] == reg)].sort_values("anio_analisis")
            fig.add_bar(
                x=[str(a) for a in s["anio_analisis"]],
                y=s["salario_mensual"],
                name=f"Región {reg}",
                legendgroup=f"r{reg}",
                showlegend=(col == 1),
                marker_color=color,
                text=[f"{v:,.0f}" for v in s["salario_mensual"]],
                textposition="outside",
                hovertemplate="%{x} · Región " + str(reg) + "<br>B/. %{y:,.2f} al mes<extra></extra>",
                row=1,
                col=col,
            )
    fig.update_layout(barmode="group")
    fig.update_xaxes(type="category")
    fig.update_yaxes(range=[0, 720], title_text="B/. al mes", row=1, col=1)
    return _base(fig, 420, subplots=True)


def brecha(salario: pd.DataFrame) -> go.Figure:
    cats = [("pequena", VIOLETA), ("gran_empresa", AMBAR), ("domestico", ROSA)]
    fig = go.Figure()
    for cat, color in cats:
        p = salario[salario["categoria"] == cat].pivot_table(index="anio_analisis", columns="region", values="salario_mensual")
        fig.add_scatter(
            x=[str(a) for a in p.index],
            y=p[1] - p[2],
            mode="lines+markers+text",
            name=ETIQUETA_CAT[cat],
            line=dict(color=color, width=3),
            marker=dict(size=8),
            text=[f"{v:.0f}" for v in (p[1] - p[2])],
            textposition="top center",
            hovertemplate="%{x}<br>Brecha B/. %{y:,.2f}<extra></extra>",
        )
    fig.update_xaxes(type="category")
    fig.update_yaxes(title_text="Región 1 − Región 2 (B/. al mes)", rangemode="tozero")
    return _base(fig, 360)


def aumento_salario(salario: pd.DataFrame) -> go.Figure:
    cats = ["pequena", "gran_empresa", "domestico"]
    fig = make_subplots(rows=1, cols=2, shared_yaxes=True, subplot_titles=("Región 1", "Región 2"))
    for col, reg in enumerate((1, 2), start=1):
        p = salario[salario["region"] == reg].pivot_table(index="anio_analisis", columns="categoria", values="salario_mensual")
        a = [(p.loc[2022, c] / p.loc[2019, c] - 1) * 100 for c in cats]
        b = [(p.loc[2026, c] / p.loc[2022, c] - 1) * 100 for c in cats]
        x = ["Comercio, pequeña", "Comercio, gran empresa", "Doméstico"]
        for vals, nombre, color in ((a, "2019 → 2022", ANIO_COLOR[2019]), (b, "2022 → 2026", VIOLETA)):
            fig.add_bar(x=x, y=vals, name=nombre, legendgroup=nombre, showlegend=(col == 1), marker_color=color,
                        text=[f"{v:+.1f} %" for v in vals], textposition="outside", cliponaxis=False, row=1, col=col)
    fig.update_layout(barmode="group")
    fig.update_yaxes(title_text="Aumento (%)", range=[0, 36], row=1, col=1)
    return _base(fig, 400, subplots=True)


# ---------- 3. Poder adquisitivo ----------
def pct_salario(c: pd.DataFrame) -> go.Figure:
    x = [str(a) for a in c["anio"]]
    fig = go.Figure()
    fig.add_bar(x=x, y=c["pct_salario_acodeco"], name="Canasta ACODECO", marker_color=VIOLETA, text=[f"{v:.1f} %" for v in c["pct_salario_acodeco"]], textposition="outside")
    fig.add_bar(x=x, y=c["pct_salario_mef"], name="Canasta MEF", marker_color=AMBAR, text=[f"{v:.1f} %" for v in c["pct_salario_mef"]], textposition="outside")
    fig.update_layout(barmode="group")
    fig.update_xaxes(type="category")
    fig.update_yaxes(range=[0, 70], title_text="% del salario mensual")
    return _base(fig, 360)


def pct_mensual(poder: pd.DataFrame) -> go.Figure:
    fig = make_subplots(rows=1, cols=3, shared_yaxes=True, subplot_titles=("2019", "2022", "2026"))
    for col, anio in enumerate((2019, 2022, 2026), start=1):
        for fuente, color in (("acodeco_historico", VIOLETA), ("mef_cbfa", AMBAR)):
            s = poder[(poder["fuente"] == fuente) & (poder["anio"] == anio)].set_index("mes")["pct_salario_en_comida"]
            s = s.reindex(range(1, 13))
            fig.add_scatter(
                x=MESES, y=s.values, mode="lines+markers", name=FUENTE_NOMBRE[fuente],
                legendgroup=fuente, showlegend=(col == 1), connectgaps=False,
                line=dict(color=color, width=3), marker=dict(size=6),
                hovertemplate="%{x} " + str(anio) + "<br>%{y:.1f} % del salario<extra></extra>",
                row=1, col=col,
            )
    fig.update_xaxes(categoryorder="array", categoryarray=MESES, tickangle=-60)
    fig.update_yaxes(range=[40, 62], ticksuffix=" %", row=1, col=1)
    return _base(fig, 380, subplots=True)


def horas(poder: pd.DataFrame) -> go.Figure:
    j = poder[poder["mes"] == 6]
    fig = go.Figure()
    for fuente, color in (("acodeco_historico", VIOLETA), ("mef_cbfa", AMBAR)):
        s = j[j["fuente"] == fuente].sort_values("anio")
        fig.add_bar(x=[str(a) for a in s["anio"]], y=s["horas_para_pagar"], name=FUENTE_NOMBRE[fuente],
                    marker_color=color, text=[f"{v:.0f} h" for v in s["horas_para_pagar"]], textposition="outside")
    fig.update_layout(barmode="group")
    fig.update_xaxes(type="category")
    fig.update_yaxes(range=[0, 140], title_text="Horas de trabajo al mes")
    return _base(fig, 360)


def var_vs_2019(c: pd.DataFrame) -> go.Figure:
    d = c[c["anio"] != 2019]
    x = [str(a) for a in d["anio"]]
    fig = go.Figure()
    for col, nombre, color in (("var_canasta_pct", "Canasta ACODECO", VIOLETA), ("var_mef_pct", "Canasta MEF", AMBAR), ("var_salario_pct", "Salario Región 1", ROSA)):
        fig.add_bar(x=x, y=d[col], name=nombre, marker_color=color, text=[f"{v:+.1f} %" for v in d[col]], textposition="outside")
    fig.update_layout(barmode="group")
    fig.update_xaxes(type="category")
    fig.update_yaxes(title_text="Cambio frente a junio de 2019 (%)", range=[0, 23])
    return _base(fig, 360)


# ---------- 4. Supermercados ----------
def indice_cadenas(idx: pd.DataFrame) -> go.Figure:
    d = idx[idx["grupo"] != "sin cadena"].copy()
    nombres = {"Machetazo": "El Machetazo", "minisúper": "Minisúper", "abarrotería": "Abarrotería", "frutería": "Frutería", "cadena en rutas": "Cadena en rutas"}
    d["nombre"] = d["grupo"].replace(nombres)
    d["orden"] = d[["2019", "2022", "2026"]].ffill(axis=1).iloc[:, -1]
    d = d.sort_values("orden", ascending=False)
    fig = go.Figure()
    for _, f in d.iterrows():
        vals = [f[a] for a in ("2019", "2022", "2026") if pd.notna(f[a])]
        fig.add_scatter(x=[min(vals), max(vals)], y=[f["nombre"]] * 2, mode="lines", line=dict(color=LINEA, width=4), showlegend=False, hoverinfo="skip")
    for anio in ("2019", "2022", "2026"):
        s = d[d[anio].notna()]
        fig.add_scatter(
            x=s[anio], y=s["nombre"], mode="markers", name=anio,
            marker=dict(size=13, color=ANIO_COLOR[int(anio)], line=dict(color="#fff", width=1.5)),
            customdata=s[f"tiendas {anio}"],
            hovertemplate="%{y} · " + anio + "<br>Índice %{x:.1f}<br>%{customdata:.0f} tiendas<extra></extra>",
        )
    fig.add_vline(x=100, line=dict(color=SECUNDARIO, width=1, dash="dot"))
    fig.add_annotation(x=100, y=1.04, yref="paper", text="100 = tienda típica", showarrow=False, font=dict(size=12, color=SECUNDARIO), xanchor="left")
    fig.update_xaxes(title_text="Índice de precio relativo", showgrid=True, gridcolor=GRILLA)
    fig.update_yaxes(showgrid=False, autorange="reversed")
    fig.update_yaxes(categoryorder="array", categoryarray=list(d["nombre"]))
    return _base(fig, 430)


def costo_cadenas(costo_est: pd.DataFrame, mapa: list[tuple[str, str, str]]) -> go.Figure:
    filas = [(mostrar, costo_est.loc[ce]) for _i, ce, mostrar in mapa if ce in costo_est.index]
    filas.sort(key=lambda t: t[1]["2026"])
    x = [n for n, _ in filas]
    fig = go.Figure()
    for anio in ("2019", "2022", "2026"):
        y = [f[anio] for _, f in filas]
        fig.add_bar(x=x, y=y, name=anio, marker_color=ANIO_COLOR[int(anio)],
                    text=[f"{v:,.0f}" if anio == "2026" else "" for v in y], textposition="outside",
                    hovertemplate="%{x} · " + anio + "<br>B/. %{y:,.2f}<extra></extra>")
    fig.update_layout(barmode="group")
    fig.update_yaxes(tickprefix="B/. ", title_text="Costo estimado de la canasta")
    return _base(fig, 380)


def productos(df: pd.DataFrame, mas_suben: bool) -> go.Figure:
    col = "Cambio 2019→2026 (%)"
    d = df.nlargest(12, col) if mas_suben else df.nsmallest(12, col)
    d = d.sort_values(col, ascending=mas_suben)
    fig = go.Figure(go.Bar(
        x=d[col], y=d["producto_estandar"].str.capitalize(), orientation="h",
        marker_color=VIOLETA if mas_suben else AMBAR,
        text=[f"{v:+.0f} %" for v in d[col]], textposition="outside", cliponaxis=False,
        hovertemplate="%{y}<br>%{x:+.1f} % entre 2019 y 2026<extra></extra>",
    ))
    lo, hi = float(d[col].min()), float(d[col].max())
    rango = [0, hi * 1.2] if mas_suben else [lo * 1.35, max(hi, 0) + abs(lo) * 0.12 + 2]
    fig.update_xaxes(ticksuffix=" %", showgrid=True, gridcolor=GRILLA, zeroline=True, zerolinecolor=SECUNDARIO, range=rango)
    fig.update_yaxes(showgrid=False)
    fig.update_layout(showlegend=False)
    return _base(fig, 420)


def dispersion(df: pd.DataFrame) -> go.Figure:
    d = df.nlargest(10, "max/min").sort_values("max/min")
    fig = go.Figure(go.Bar(
        x=d["max/min"], y=d["producto_estandar"].str.capitalize(), orientation="h", marker_color=ROSA,
        text=[f"{v:.1f}×" for v in d["max/min"]], textposition="outside", cliponaxis=False,
        customdata=d[["min", "max"]],
        hovertemplate="%{y}<br>Mínimo B/. %{customdata[0]:.2f} · máximo B/. %{customdata[1]:.2f}<extra></extra>",
    ))
    fig.update_xaxes(title_text="Precio máximo ÷ precio mínimo", showgrid=True, gridcolor=GRILLA)
    fig.update_yaxes(showgrid=False)
    fig.update_layout(showlegend=False)
    return _base(fig, 400)
