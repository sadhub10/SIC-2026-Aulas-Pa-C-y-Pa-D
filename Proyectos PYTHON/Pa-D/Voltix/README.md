# Riesgo de golpe de calor en trabajadores al aire libre de Azuero

**Equipo Voltix · Aula Pa-D · Módulo de Python · Samsung Innovation Campus 2026**

## Integrantes

- Jesús Batista
- Richard Espinosa
- Josephine Martínez
- Diego Pérez
- Esther Vallejos

## Planteamiento del problema

En Azuero, agricultores, ganaderos y trabajadores de la construcción pasan jornadas completas bajo el sol. En 2026, con El Niño, la sensación térmica superó los 40 °C en varias zonas del país, y el IMHPA pronostica hasta 43 °C en Los Santos y Herrera entre abril y junio de 2027. Según la OIT, el trabajo agrícola en calor extremo no tiene en Panamá una normativa térmica específica. Una aplicación del clima dice cuánto calor hace; este proyecto busca identificar **cuándo y dónde trabajar al aire libre se vuelve peligroso**.

## Objetivos

Analizar datos climáticos por hora de Azuero para identificar las condiciones de calor que ponen en riesgo a quienes trabajan al aire libre.

- Obtener y depurar datos por hora de 2024 a 2026 para cinco localidades.
- Clasificar cada hora según su nivel de riesgo a partir de la sensación térmica.
- Determinar las horas, los meses y las zonas con mayor exposición a calor peligroso.
- Comparar los tres años y relacionar el peligro con la radiación solar.

## Preguntas de investigación

1. ¿En qué horas del día es más peligroso trabajar al aire libre?
2. ¿Qué meses del año presentan el mayor riesgo?
3. ¿Qué zonas de Azuero registran más horas de calor peligroso?
4. ¿Presentó 2026 más horas en nivel de peligro que 2024 y 2025?

## Datos y método

- **Fuente:** API histórica de [Open-Meteo](https://open-meteo.com/en/docs/historical-weather-api), modelo por defecto *Best match* (ECMWF IFS 9 km, ERA5-Land 11 km y ERA5 25 km).
- **Localidades:** Chitré, Las Tablas, Macaracas, Ocú y Tonosí.
- **Periodo:** del 1 de enero de 2024 al 19 de noviembre de 2026, por hora (126 480 registros).
- **Variables:** temperatura, humedad relativa, sensación térmica, radiación solar y viento.
- **Clasificación:** cada hora se clasifica con la escala del Servicio Meteorológico Nacional de EE. UU. aplicada a la sensación térmica. «Peligro» = 39 °C o más. Se analizan las horas de jornada, de 6:00 a 18:00.

## Resultados

| Pregunta | Resultado |
|---|---|
| Horas | El peligro se concentra entre las 11:00 y las 15:00. El pico es a las 13:00 (3.7 % de los días). |
| Meses | Marzo es el más crítico (2.0 % de las horas de jornada), seguido de abril y mayo (1.3 %). Enero y diciembre no registran peligro. Punto más crítico: marzo a las 13:00 (10.1 %). |
| Zonas | Ocú (44 h de peligro al año), Las Tablas (41 h), Tonosí (39 h), Macaracas (24 h) y Chitré (17 h). |
| Años | De enero a noviembre, 2026 suma 237 horas de peligro entre las cinco zonas, frente a 222 en 2024 y 37 en 2025. |
| Radiación solar | No hay peligro con menos de 600 W/m². Entre 900 y 1000 W/m², el 8.1 % de las horas está en peligro. |

**Medidas preventivas que se desprenden:** tareas pesadas antes de las 11:00, pausas con sombra e hidratación entre las 12:00 y las 15:00, plan reforzado de marzo a mayo y prioridad para Ocú, Las Tablas y Tonosí.

**Limitaciones:** los datos provienen de modelos de reanálisis, no de estaciones en el lugar de trabajo. La escala del NWS se definió para el índice de calor y aquí se aplica a la sensación térmica como aproximación. Tres años no bastan para hablar de una tendencia.

## Gráficas

| | |
|---|---|
| ![Peligro por hora](recursos/graficas/01_peligro_por_hora.png) | ![Peligro por mes](recursos/graficas/02_peligro_por_mes.png) |
| ![Mapa de calor mes y hora](recursos/graficas/03_mapa_calor_mes_hora.png) | ![Mapa de riesgo por zona](recursos/graficas/06_mapa_riesgo_zonas.png) |
| ![Evolución interanual](recursos/graficas/04_evolucion_interanual.png) | ![Evolución acumulada](recursos/graficas/05_evolucion_acumulada.png) |
| ![Radiación solar y peligro](recursos/graficas/07_radiacion_solar.png) | |

La hoja de propuesta de política pública e incidencia ciudadana está en [`docs/Propuesta_Voltix.pdf`](docs/Propuesta_Voltix.pdf).

## Relación con la UNESCO

**Solidaridad intelectual:** el proyecto convierte datos abiertos en conocimiento útil para proteger la salud de los trabajadores del campo y la construcción, y lo comparte de forma abierta.

## Herramientas

Python, pandas, matplotlib, requests, folium, geopandas, scipy, pyproj, la API de Open-Meteo, Google Colab, VS Code y GitHub.

## Cómo ejecutarlo

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
source .venv/bin/activate       # Mac/Linux
pip install -r requirements.txt

python descargar_datos.py       # genera data/raw/datos_clima_azuero.csv
python limpiar_datos.py         # genera data/processed/ (CSV limpio + informe de calidad)
```

Después se abre `notebooks/Proyecto_Calor_Azuero.ipynb` y se ejecutan todas las celdas. El periodo está fijado en `config/settings.py`, así que cualquiera obtiene las mismas cifras.

## Cómo abrir el panel

El panel interactivo "Semáforo de calor – Azuero" permite elegir zona y mes, y muestra el porcentaje de horas en peligro por hora de la jornada, el nivel de riesgo de la hora más crítica y la recomendación preventiva. Usa `data/processed/datos_clima_azuero_limpios.csv`, así que primero hay que ejecutar `limpiar_datos.py`. Desde la carpeta del proyecto:

```bash
streamlit run app/app.py
```

Se abre en el navegador en `http://localhost:8501`.

## Estructura

- `config/settings.py`: rutas, columnas, zonas, periodo y parámetros de la API.
- `src/descarga.py`: funciones de descarga.
- `descargar_datos.py`: script que ejecuta la descarga.
- `limpiar_datos.py`: auditoría y limpieza (marca valores extremos, no los borra).
- `data/raw/`: datos originales.
- `data/processed/`: datos limpios e informe de calidad.
- `notebooks/Proyecto_Calor_Azuero.ipynb`: análisis, gráficas, mapa y conclusiones.
- `recursos/graficas/`: gráficas exportadas del notebook.
- `docs/`: hoja de propuesta de política pública.
