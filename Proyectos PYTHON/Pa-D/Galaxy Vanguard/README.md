# Salario mínimo y costo de la alimentación en Panamá

Samsung Innovation Campus 2026 · Provincia de Panamá · 2019, 2022 y 2026

## Introducción

Este proyecto compara el costo de la canasta básica de alimentos con el salario mínimo en la provincia de Panamá, en tres momentos: **2019** (antes de la pandemia), **2022** (después) y **2026** (el año en curso). La pregunta que guía el análisis es cuánto del salario mínimo se va en comida.

Cada número sale de una fuente oficial (INEC, ACODECO, MEF o Gaceta Oficial).

1. **Inflación, canasta y salario.** Con el IPC del INEC se calcula la inflación de 2019, 2022 y 2026, y se muestra en una gráfica de tiempo (línea mensual) de la variación interanual, tanto del índice general como del grupo de alimentos. Se complementa con gráficas del aumento del costo de la canasta de ACODECO (en B/.) y del salario mínimo de la Región 1: una comparación del incremento porcentual 2019→2022→2026 y una gráfica que pone la canasta frente al salario. El costo mensual de la canasta del MEF se reporta en paralelo, sin mezclarlo con el de ACODECO.
2. **Salario mínimo.** Tasas de la Región 1 y de la Región 2 (comercio al por menor y trabajo doméstico) según los decretos vigentes en cada año.
3. **Poder adquisitivo.** Qué parte del salario de la Región 1 alcanza para pagar la canasta, y si la comida subió más que el salario.
4. **Supermercados.** Precio de los 59 productos por establecimiento.

## Equipo

**Galaxy Vanguard**

| Integrante |
|---|
| Luis Alain |
| Erick Hou |
| Carlos Ortíz |
| Anthony Santamaría |
| Steven Batista |

## Estructura del proyecto

```text
Galaxy Vanguard/
├── README.md
├── requirements.txt
├── data/                      # datos
│   ├── raw/                   # archivos tal cual salen de la fuente; no se editan
│   ├── interim/               # limpiezas a medias
│   └── processed/             # tablas listas para el análisis
├── src/                       # código de lectura y limpieza
├── notebooks/                 # análisis
├── streamlit_menu/            # dashboard
├── references/                # material de apoyo
└── outputs/
    ├── figures/               # imágenes de las gráficas
    └── tablas/                # tablas que escribe el análisis
```

### Carpetas y archivos de datos

Los datos viven en `data/`. Nada dentro de `data/raw/` se edita a mano.

| Carpeta o archivo | Qué contiene |
|---|---|
| `data/raw/acodeco/` | CSV de 2019 y 2022, histórico y PDF de septiembre 2026 |
| `data/raw/inec/` | Cuadros del IPC (Excel, CSV y nota técnica) |
| `data/raw/mef/` | Informes mensuales de 2019, 2022 y 2026 |
| `data/raw/mitradel/` | Gacetas de los tres decretos de salario |
| `data/interim/` | Limpiezas a medias, todavía no para el análisis |
| `data/processed/ipc.csv` | Serie del IPC |
| `data/processed/costo_canasta_mensual.csv` | Costo mensual de la canasta |
| `data/processed/salario_minimo.csv` | Tasas del salario mínimo |
| `data/processed/precios_supermercados.csv` | Precios por establecimiento |

### Carpetas y archivos de código

| Carpeta o archivo | Qué hace |
|---|---|
| `src/io_inec.py` | Lee los cuadros del INEC |
| `src/io_acodeco.py` | Lee los CSV y el PDF de ACODECO |
| `src/io_mef.py` | Lee los informes del MEF |
| `src/io_salarios.py` | Arma las tasas de salario mínimo |
| `src/limpieza.py` | Reglas de limpieza compartidas |
| `src/esquemas.py` | Columnas y tipos de las tablas |
| `src/consulta_ipc_canasta.py` | Consultas de IPC y canasta |
| `notebooks/00_importacion_y_limpieza.ipynb` | Llama a `src/`, controla la calidad y escribe `data/processed/` |
| `notebooks/02_salario_minimo.ipynb` | Salario mínimo por región |
| `notebooks/03_poder_adquisitivo.ipynb` | Canasta frente al salario |
| `notebooks/04_supermercados.ipynb` | Precios por establecimiento |
| `requirements.txt` | Librerías del análisis |

### Material adicional

| Carpeta o archivo | Qué es |
|---|---|
| `streamlit_menu/` | Dashboard. `Inicio.py` es el menú; `pages/` tiene una página por sección |
| `streamlit_menu/ui.py` | Estilos del dashboard |
| `streamlit_menu/graficos.py` | Figuras Plotly |
| `streamlit_menu/datos.py` | Lectura de `data/processed/` y `outputs/tablas/` |
| `outputs/figures/` | Imágenes de las gráficas (PNG) |
| `outputs/tablas/` | Tablas de poder adquisitivo y supermercados |
| `references/mapa_productos.csv` | Mapa de apoyo para cruzar productos |

## Librerías usadas

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)![pandas](https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white)![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=matplotlib&logoColor=white)![Plotly](https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

| | Librería | Para qué se usa |
|---|---|---|
| 🐼 | `pandas` | Tablas, series y el cruce entre canasta y salario |
| 📊 | `matplotlib` | Gráficas que guardan los notebooks en `outputs/figures/` |
| 📈 | `plotly` | Gráficas interactivas del dashboard |
| 🚀 | `streamlit` | Menú y páginas del dashboard |
| 📓 | `jupyter` · `ipykernel` | Notebooks del análisis |
| 📗 | `openpyxl` · `xlrd` | Excel del INEC |
| 📄 | `pdfplumber` | PDF de ACODECO y del MEF |
| 🌐 | `requests` | Descarga de fuentes |
| 🧩 | `lxml` | Lectura de HTML y XML |

El análisis usa `requirements.txt`. El dashboard suma las de `streamlit_menu/requirements.txt` (`streamlit`, `pandas`, `plotly`, `matplotlib`).

## Configuración

Hace falta Python 3.12 o superior. Desde la raíz del proyecto:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

En Windows, el activate es `.venv\Scripts\activate`.

Para abrir los notebooks con este entorno:

```bash
python -m ipykernel install --user --name canasta-vs-salario --display-name "Canasta vs salario"
jupyter lab
```

## Dashboard

El dashboard está en `streamlit_menu/`. Desde la raíz del proyecto, con el entorno activado:

```bash
pip install -r streamlit_menu/requirements.txt
streamlit run streamlit_menu/Inicio.py
```

Streamlit abre http://localhost:8501. `Inicio.py` es el menú principal (equipo Galaxy Vanguard y acceso a las secciones). Las páginas están en `streamlit_menu/pages/`: IPC y canasta, salario mínimo, poder adquisitivo y supermercados. El dashboard lee `data/processed/` y las tablas de `outputs/tablas/` que escriben los notebooks `03` y `04`.

## Cómo trabajar

1. No editar nada dentro de `data/raw/`.
2. La lectura de cada fuente vive en `src/` (`io_inec.py`, `io_acodeco.py`, `io_mef.py`, `io_salarios.py`, más `limpieza.py`).
3. El notebook `00` llama a ese código, corre los controles de calidad y escribe `data/processed/`.
4. Los notebooks `02`, `03` y `04` leen `data/processed/` y guardan figuras en `outputs/figures/`.

Controles mínimos antes de graficar: 59 productos por mes en los CSV, precios faltantes en `NaN` (nunca en 0), series de costo con los meses que realmente trae cada fuente, ningún gráfico de niveles del IPC que mezcle base 2013 = 100 con base 2024 = 100, y la gráfica de tiempo de inflación construida con la variación interanual, no con niveles encadenados de bases distintas.

Los CSV de ACODECO vienen en **latin-1**, no en UTF-8. El separador cambia entre coma y punto y coma, y algunos meses traen filas de cabecera vacías, columnas de índice o un pie (`Costo Total`, `FUENTE:`).

## Fuentes

| Bloque | Institución | Qué aporta |
|---|---|---|
| IPC e inflación | [INEC](https://www.inec.gob.pa/) | Índices de la provincia de Panamá (base 2013 hasta agosto de 2025; base 2024 desde septiembre de 2025) y la variación interanual que ya publica el INEC |
| Canasta en supermercados | [ACODECO](https://www.acodeco.gob.pa/) y [datos abiertos](https://www.datosabiertos.gob.pa/) | Costo total histórico y precios por establecimiento |
| Costo calórico | [MEF, canasta básica](https://www.mef.gob.pa/canasta-basica/) | Costo familiar en la provincia de Panamá |
| Salario mínimo | [Gaceta Oficial](https://www.gacetaoficial.gob.pa/) | Decreto Ejecutivo 75 de 2017, 74 de 2021 y 13 de 2025 |
