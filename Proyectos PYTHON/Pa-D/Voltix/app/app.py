"""Panel interactivo: Semáforo de calor – Azuero.

Se abre desde la raíz del proyecto con:
    streamlit run app/app.py
"""

import sys
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

# Raíz del proyecto en sys.path para poder importar config/
RAIZ = Path(__file__).resolve().parent.parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

from config.settings import DATA_PROCESSED, FECHA_INICIO, FECHA_FIN  # noqa: E402

RUTA_LIMPIA = DATA_PROCESSED / "datos_clima_azuero_limpios.csv"

# Mismas definiciones que el notebook
HORA_INICIO, HORA_FIN = 6, 18          # jornada laboral
UMBRAL_PELIGRO = 39                    # °C de sensación térmica
CORTES_NWS = [-100, 27, 32, 39, 52, 100]
NIVELES = ["Sin riesgo", "Precaución", "Precaución extrema", "Peligro", "Peligro extremo"]
UMBRAL_SEMAFORO = 10                   # % mínimo de horas para fijar el nivel del semáforo

MESES = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
         "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]
TODAS_ZONAS = "Todas las zonas"
TODOS_MESES = "Todos los meses"

# Colores de semáforo (fondo, texto) e ícono por nivel
SEMAFORO = {
    "Sin riesgo":         ("#1F9D55", "#FFFFFF", "🟢"),
    "Precaución":         ("#F2C94C", "#1F2933", "🟡"),
    "Precaución extrema": ("#F2994A", "#1F2933", "🟠"),
    "Peligro":            ("#D64545", "#FFFFFF", "🔴"),
    "Peligro extremo":    ("#7A1F2B", "#FFFFFF", "🟥"),
}

RECOMENDACIONES = {
    # Protocolo térmico escalonado de docs/Propuesta_Voltix.pdf (sección 4)
    "Sin riesgo": [
        "El protocolo no exige medidas especiales a esta hora.",
        "Mantener la hidratación habitual durante la jornada.",
    ],
    "Precaución": [
        "Agua fresca y sombra disponibles cerca del frente de trabajo.",
        "Hidratarse sin esperar a tener sed.",
    ],
    "Precaución extrema": [
        "Pausas programadas en sombra cada hora.",
        "Rotación de tareas pesadas.",
        "Alrededor de un litro de agua por hora (una taza cada 15 minutos) y sistema de compañeros.",
    ],
    "Peligro": [
        "Suspender las tareas pesadas entre las 11:00 y las 15:00.",
        "Pausas largas obligatorias y plan de emergencia: enfriamiento inmediato y traslado.",
        "Detener la tarea ante mareo, náuseas, confusión o calambres. Ningún trabajador solo.",
    ],
    "Peligro extremo": [
        "Suspender el trabajo al aire libre.",
        "Permanecer en sombra o en interiores ventilados.",
    ],
}


@st.cache_data
def cargar_datos(ruta):
    """Lee el CSV limpio una sola vez y aplica la misma preparación que el notebook."""
    df = pd.read_csv(ruta)
    df["fecha"] = pd.to_datetime(df["fecha"])
    df = df.drop_duplicates()
    df = df.dropna(subset=["sensacion_termica"])
    fuera_de_rango = ((df["temperatura"] < 10) | (df["temperatura"] > 45) |
                      (df["humedad"] < 0) | (df["humedad"] > 100))
    df = df[~fuera_de_rango].copy()
    df["hora"] = df["fecha"].dt.hour
    df["mes"] = df["fecha"].dt.month
    df["peligro"] = df["sensacion_termica"] >= UMBRAL_PELIGRO
    df["nivel_riesgo"] = pd.cut(df["sensacion_termica"], bins=CORTES_NWS,
                                labels=NIVELES, right=False)
    return df[(df["hora"] >= HORA_INICIO) & (df["hora"] <= HORA_FIN)]


def filtrar(jornada, zona, mes):
    datos = jornada
    if zona != TODAS_ZONAS:
        datos = datos[datos["zona"] == zona]
    if mes != TODOS_MESES:
        datos = datos[datos["mes"] == MESES.index(mes) + 1]
    return datos


def resumen_por_hora(datos):
    resumen = datos.groupby("hora").agg(
        porcentaje=("peligro", "mean"),
        sensacion_media=("sensacion_termica", "mean"),
        horas=("peligro", "size"),
    )
    resumen["porcentaje"] = resumen["porcentaje"] * 100
    return resumen


def reparto_niveles(datos_hora):
    """Porcentaje de horas en cada nivel NWS."""
    return (datos_hora["nivel_riesgo"].value_counts(normalize=True)
            .reindex(NIVELES).fillna(0).mul(100))


def nivel_semaforo(reparto):
    """Nivel más alto que se alcanza en al menos el UMBRAL_SEMAFORO % de las horas."""
    acumulado = reparto[::-1].cumsum()[::-1]   # % de horas en ese nivel o en uno superior
    return acumulado[acumulado >= UMBRAL_SEMAFORO].index[-1]


def fmt_fecha(texto):
    return pd.Timestamp(texto).strftime("%d/%m/%Y")


st.set_page_config(page_title="Semáforo de calor – Azuero", page_icon="🌡️", layout="wide")
st.title("Semáforo de calor – Azuero")
st.caption("Riesgo de calor para trabajadores al aire libre durante la jornada de 6:00 a 18:00.")

jornada = cargar_datos(RUTA_LIMPIA)

col_zona, col_mes = st.columns(2)
zona = col_zona.selectbox("Zona", [TODAS_ZONAS] + sorted(jornada["zona"].unique()))
mes = col_mes.selectbox("Mes", [TODOS_MESES] + MESES)

datos = filtrar(jornada, zona, mes)
if datos.empty:
    st.warning("No hay datos para esta combinación de zona y mes.")
    st.stop()

resumen = resumen_por_hora(datos)
hay_peligro = resumen["porcentaje"].max() > 0
hora_critica = int(resumen["porcentaje"].idxmax() if hay_peligro else resumen["sensacion_media"].idxmax())
pct_critico = resumen.loc[hora_critica, "porcentaje"]
sensacion_critica = resumen.loc[hora_critica, "sensacion_media"]
reparto = reparto_niveles(datos[datos["hora"] == hora_critica])
nivel = nivel_semaforo(reparto)
fondo, tinta, icono = SEMAFORO[nivel]

# 1. Porcentaje de horas en peligro por hora del día
izq, der = st.columns([3, 2], gap="large")
with izq:
    st.subheader("Horas en peligro por hora del día")
    st.caption(f"Porcentaje de horas con sensación térmica de {UMBRAL_PELIGRO} °C o más · "
               f"{zona} · {mes}")
    grafico = resumen.reset_index()
    grafico["etiqueta_hora"] = grafico["hora"].map(lambda h: f"{h:02d}:00")
    grafico["critica"] = grafico["hora"] == hora_critica
    barras = alt.Chart(grafico).mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4).encode(
        x=alt.X("etiqueta_hora:N", title="Hora del día", sort=None, axis=alt.Axis(labelAngle=0)),
        y=alt.Y("porcentaje:Q", title="Horas en peligro (%)",
                scale=alt.Scale(domain=[0, max(grafico["porcentaje"].max() * 1.25, 1)])),
        color=alt.condition("datum.critica", alt.value("#C2410C"), alt.value("#94A3B8")),
        tooltip=[alt.Tooltip("etiqueta_hora:N", title="Hora"),
                 alt.Tooltip("porcentaje:Q", title="Horas en peligro (%)", format=".1f"),
                 alt.Tooltip("sensacion_media:Q", title="Sensación térmica media (°C)", format=".1f"),
                 alt.Tooltip("horas:Q", title="Horas analizadas")],
    )
    etiqueta = alt.Chart(grafico[grafico["critica"]]).mark_text(dy=-8, fontWeight="bold",
                                                                color="#1F2933").encode(
        x=alt.X("etiqueta_hora:N", sort=None),
        y="porcentaje:Q",
        text=alt.Text("porcentaje:Q", format=".1f"),
    )
    st.altair_chart((barras + etiqueta).properties(height=360), width="stretch")
    with st.expander("Ver tabla"):
        tabla = grafico[["etiqueta_hora", "porcentaje", "sensacion_media", "horas"]].rename(columns={
            "etiqueta_hora": "Hora", "porcentaje": "Horas en peligro (%)",
            "sensacion_media": "Sensación térmica media (°C)", "horas": "Horas analizadas"})
        st.dataframe(tabla.round(1), hide_index=True, width="stretch")

# 2. Nivel de riesgo de la hora más crítica (semáforo)
with der:
    st.subheader("Hora más crítica")
    st.markdown(
        f"""
        <div style="background:{fondo};color:{tinta};border-radius:12px;padding:20px 24px;">
          <div style="font-size:15px;opacity:.9;">{hora_critica:02d}:00 · {pct_critico:.1f} % de horas en peligro</div>
          <div style="font-size:30px;font-weight:700;margin-top:4px;">{icono} {nivel}</div>
          <div style="font-size:15px;margin-top:4px;">Sensación térmica media: {sensacion_critica:.1f} °C</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("**Nivel alcanzado en al menos 1 de cada 10 días a esa hora.**")
    if not hay_peligro:
        st.caption("No hubo horas en peligro con este filtro; se muestra la hora con mayor "
                   "sensación térmica media.")
    st.caption(f"Nivel del semáforo: el más alto que se alcanza en al menos el {UMBRAL_SEMAFORO} % "
               "de las horas a esa hora del día, con la escala del índice de calor del NWS "
               "aplicada a la sensación térmica: menos de 27 °C sin riesgo · 27–32 precaución · "
               "32–39 precaución extrema · 39–51 peligro · 52 o más peligro extremo.")

    st.markdown("**Reparto de niveles a esa hora**")
    st.dataframe(reparto.round(1).rename("Horas (%)").rename_axis("Nivel").reset_index(),
                 hide_index=True, width="stretch")

    # 3. Recomendación preventiva
    st.subheader("Recomendación preventiva")
    st.markdown("\n".join(f"- {r}" for r in RECOMENDACIONES[nivel]))
    st.caption("Según el protocolo térmico escalonado de la propuesta del equipo "
               "(docs/Propuesta_Voltix.pdf). Los tiempos de pausa deben validarse con "
               "especialistas en salud ocupacional.")

# 4. Fuente de los datos
st.divider()
st.caption(f"Fuente: Open-Meteo, API histórica (modelo Best match), datos por hora del "
           f"{fmt_fecha(FECHA_INICIO)} al {fmt_fecha(FECHA_FIN)}. Elaboración: Equipo Voltix.")
