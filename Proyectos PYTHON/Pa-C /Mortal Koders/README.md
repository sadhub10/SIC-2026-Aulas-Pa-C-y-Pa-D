# 🌎 ExoTierra y — ¿Qué tan similares son los exoplanetas a la Tierra?

\<p align="center">   \<img src="[https://img.shields.io/badge/Proyecto-Análisis%20de%20datos-blue?style=for-the-badge](https://img.shields.io/badge/Proyecto-Análisis%20de%20datos-blue?style=for-the-badge)" alt="Proyecto de análisis de datos">   \<img src="[https://img.shields.io/badge/Estado-En%20desarrollo-yellow?style=for-the-badge](https://img.shields.io/badge/Estado-En%20desarrollo-yellow?style=for-the-badge)" alt="En desarrollo">   \<img src="[https://img.shields.io/badge/Área-Astronomía-purple?style=for-the-badge](https://img.shields.io/badge/Área-Astronomía-purple?style=for-the-badge)" alt="Astronomía"> \</p>

\<p align="center">   \<b>Un proyecto de análisis de datos enfocado en identificar y clasificar exoplanetas según su similitud con la Tierra.\</b> \</p>

---

## 📌 Información general

| Detalle               | Información                |
| --------------------- | -------------------------- |
| **Proyecto**          | ExoSimilarity              |
| **Grupo**             | [Nombre del grupo]         |
| **Asignatura**        | [Nombre de la asignatura]  |
| **Institución**       | [Nombre de la institución] |
| **Docente**           | [Nombre del docente]       |
| **Periodo académico** | [Periodo / Año]            |
| **Fecha de entrega**  | [DD/MM/AAAA]               |

### 👥 Integrantes

- [Nombre completo del integrante 1]
- [Nombre completo del integrante 2]
- [Nombre completo del integrante 3]
- [Agregar integrantes]

---

## 🛠️ Herramientas y tecnologías

\<p align="left">   \<a href="[https://www.python.org/](https://www.python.org/)">     \<img src="[https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" alt="Python">   \</a>   \<a href="[https://pandas.pydata.org/](https://pandas.pydata.org/)">     \<img src="[https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white](https://img.shields.io/badge/Pandas-150458?style=for-the-badge\&logo=pandas\&logoColor=white)" alt="Pandas">   \</a>   \<a href="[https://matplotlib.org/](https://matplotlib.org/)">     \<img src="[https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge\&logo=python\&logoColor=white)" alt="Matplotlib">   \</a>   \<a href="[https://seaborn.pydata.org/](https://seaborn.pydata.org/)">     \<img src="[https://img.shields.io/badge/Seaborn-4C72B0?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Seaborn-4C72B0?style=for-the-badge\&logo=python\&logoColor=white)" alt="Seaborn">   \</a>   \<a href="[https://jupyter.org/](https://jupyter.org/)">     \<img src="[https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge&logo=jupyter&logoColor=white](https://img.shields.io/badge/Jupyter-F37626?style=for-the-badge\&logo=jupyter\&logoColor=white)" alt="Jupyter Notebook">   \</a> \</p>

| Herramienta      | Utilización                                                  |
| ---------------- | ------------------------------------------------------------ |
| Python           | Lenguaje de programación utilizado para el análisis.         |
| Pandas           | Carga, limpieza, transformación y manipulación de los datos. |
| Matplotlib       | Creación y personalización de gráficos.                      |
| Seaborn          | Visualización y análisis estadístico de los datos.           |
| Jupyter Notebook | Desarrollo y documentación del análisis.                     |

---

## 🚀 Introducción

La búsqueda de planetas fuera de nuestro sistema solar, conocidos como **exoplanetas**, representa uno de los campos más interesantes de la astronomía moderna.

Sin embargo, descubrir un exoplaneta no significa necesariamente que sus características sean similares a las de la Tierra. Por esta razón, este proyecto busca analizar diferentes propiedades físicas y ambientales de los exoplanetas para determinar cuáles presentan una mayor semejanza con nuestro planeta.

A través del procesamiento y análisis de datos, se desarrolla un sistema propio de puntuación que compara las características de cada exoplaneta con valores de referencia terrestres. Posteriormente, los resultados se utilizan para clasificarlos y representar visualmente los hallazgos.

### 🎯 Objetivo general

Identificar y clasificar exoplanetas según su similitud con la Tierra, utilizando técnicas de análisis de datos y un sistema de puntuación basado en la comparación de sus características físicas y ambientales.

### 🔎 Pregunta de investigación

**¿Cuáles son los exoplanetas más parecidos a la Tierra según sus características físicas y ambientales?**

### 📋 Objetivos específicos

- Obtener y explorar datos de exoplanetas provenientes de una fuente astronómica confiable.
- Limpiar y preparar los datos para su análisis.
- Comparar las características de los exoplanetas con valores de referencia de la Tierra.
- Diseñar un sistema de puntuación que permita cuantificar la similitud.
- Clasificar los exoplanetas según sus puntuaciones.
- Representar gráficamente los resultados y analizar los patrones encontrados.

---

## 🛰️ Fuente de datos

Los datos utilizados en este proyecto provienen del **NASA Exoplanet Archive**, una plataforma oficial que recopila información sobre planetas extrasolares y sus sistemas anfitriones.

- **Fuente:** NASA Exoplanet Archive.
- **Tabla utilizada:** Planetary Systems (PS).
- **Enlace:** [Consultar tabla PS](https://exoplanetarchive.ipac.caltech.edu/cgi-bin/TblView/nph-tblView?app=ExoTbls\&config=PS).

Se utiliza el indicador `default_flag` para seleccionar los registros que NASA identifica como predeterminados.

### Variables seleccionadas

| Variable   | Descripción                            | Referencia terrestre |
| ---------- | -------------------------------------- | -------------------: |
| `pl_name`  | Nombre del exoplaneta                  |                    — |
| `hostname` | Nombre de la estrella anfitriona       |                    — |
| `pl_rade`  | Radio del planeta (radios terrestres)  |                    1 |
| `pl_dens`  | Densidad del planeta (g/cm³)           |                 5.51 |
| `pl_eqt`   | Temperatura de equilibrio (K)          |                  255 |
| `pl_insol` | Irradiación recibida (flujo terrestre) |                    1 |

---

## 🧪 Metodología de análisis

El proyecto utiliza un enfoque de análisis cuantitativo de datos. Se aplican procedimientos de limpieza, comparación matemática, clasificación y visualización.

### 1. Preparación y limpieza de datos

- Carga del conjunto de datos mediante Pandas.
- Selección de registros con `default_flag = 1`.
- Identificación y revisión de registros duplicados utilizando `pl_name`.
- Selección de las variables relevantes para el análisis.
- Eliminación de registros que presenten valores faltantes en cualquiera de las cuatro variables utilizadas para calcular la similitud.

### 2. Sistema de puntuación propio

Se implementa un sistema de puntuación basado en el **error relativo simétrico**, con el propósito de cuantificar qué tan cercano es el valor de cada característica de un exoplaneta respecto a su equivalente terrestre.

La fórmula utilizada es:

$$
S_x=100\left(1-\left|\frac{x-x_0}{x+x_0}\right|\right)
$$

Donde:

- $x$: valor de la característica del exoplaneta.
- $x_0$: valor de referencia de la Tierra.
- $S_x$: porcentaje de similitud de la característica.

El resultado se expresa en una escala de 0 % a 100 %, donde un valor más elevado representa una mayor semejanza respecto a la característica evaluada.

### 3. Cálculo de similitud general

Para combinar las puntuaciones individuales se utiliza una **media aritmética simple**, asignando la misma importancia a las cuatro características seleccionadas.

$$
S\_{total}=\frac{S_R+S_D+S_T+S_I}{4}
$$

Donde:

- $S_R$: similitud del radio.
- $S_D$: similitud de la densidad.
- $S_T$: similitud de la temperatura de equilibrio.
- $S_I$: similitud de la irradiación.

### 4. Clasificación

Una vez calculada la puntuación general, los exoplanetas se ordenan de mayor a menor similitud para identificar aquellos que presentan características más cercanas a las terrestres.

### 5. Visualización de resultados

Se utilizan gráficos estadísticos para representar los resultados, identificar patrones y facilitar su interpretación.

Entre las visualizaciones contempladas se encuentran:

- Gráfico de barras: Top 10 de exoplanetas más similares.
- Histograma: distribución de las puntuaciones generales.
- Gráfico de dispersión: radio contra irradiación.
- Mapa de calor: comparación de las puntuaciones individuales de los mejores candidatos.
- Diagrama de caja (Boxplot): distribución de las puntuaciones por característica.
- Gráfico de dispersión: temperatura de equilibrio contra irradiación.

> **Nota:** El porcentaje obtenido representa una medida de semejanza según las variables y la metodología seleccionadas. No representa una probabilidad de habitabilidad ni demuestra la posibilidad de vida en un exoplaneta.

---

## 📂 Estructura del proyecto

La siguiente es una estructura propuesta para organizar los archivos del repositorio. Ajustarla según la organización definitiva del proyecto.

```text
ExoSimilarity/
│
├── data/
│   ├── raw/
│   │   └── exoplanetas.csv
│   │
│   └── processed/
│       └── resultados_similitud_exoplanetas.csv
│
├── notebooks/
│   └── analisis_exoplanetas.ipynb
│
├── images/
│   ├── top_10_exoplanetas.png
│   ├── distribucion_similitud.png
│   ├── radio_irradiacion.png
│   ├── mapa_calor.png
│   └── ...
│
├── reports/
│   └── [Informe_final.pdf]
│
├── README.md
└── requirements.txt
```

### Descripción de carpetas

| Carpeta / Archivo  | Descripción                                                 |
| ------------------ | ----------------------------------------------------------- |
| `data/raw/`        | Datos originales descargados de NASA Exoplanet Archive.     |
| `data/processed/`  | Datos después de aplicar la limpieza y el análisis.         |
| `notebooks/`       | Cuadernos Jupyter con el código y desarrollo del proyecto.  |
| `images/`          | Gráficas y recursos visuales generados durante el análisis. |
| `reports/`         | Informes y documentación final del proyecto.                |
| `requirements.txt` | Dependencias necesarias para ejecutar el proyecto.          |
| `README.md`        | Documentación principal del repositorio.                    |

---

## ⚙️ Instalación y ejecución

### Requisitos previos

- Python 3.x
- Jupyter Notebook o JupyterLab.

### 1. Clonar el repositorio

```bash
git clone [URL_DEL_REPOSITORIO]
```

### 2. Acceder al directorio

```bash
cd ExoSimilarity
```

### 3. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 4. Ejecutar el proyecto

Abrir el cuaderno de Jupyter:

```bash
jupyter notebook
```

Posteriormente, ejecutar el archivo ubicado en `notebooks/analisis_exoplanetas.ipynb`.

---

## 📊 Resultados

En esta sección se presentarán los principales hallazgos obtenidos durante el análisis.

**Cantidad de exoplanetas analizados:** [Completar]

**Exoplaneta con mayor puntuación:** [Completar]

**Mayor puntuación obtenida:** [Completar] %

**Cantidad de variables utilizadas:** 4

### Principales visualizaciones

\<!-- Reemplazar las imágenes por las gráficas definitivas del proyecto -->

**Top 10 exoplanetas más similares**



**Distribución de las puntuaciones**



**Radio contra irradiación**



**Mapa de calor de las puntuaciones**



---

## ⚠️ Limitaciones del análisis

- La disponibilidad de datos limita la cantidad de exoplanetas que pueden incluirse en la clasificación.
- Los valores utilizados son estimaciones astronómicas y pueden presentar incertidumbres.
- La temperatura de equilibrio no representa necesariamente la temperatura real de la superficie del planeta.
- Todas las características seleccionadas reciben el mismo peso en el cálculo de la puntuación general.
- Algunas variables utilizadas, como temperatura de equilibrio e irradiación, están relacionadas entre sí.
- La similitud física no implica necesariamente habitabilidad.

---

## 📚 Referencias

- NASA Exoplanet Archive. *Planetary Systems Table*. [https://exoplanetarchive.ipac.caltech.edu/](https://exoplanetarchive.ipac.caltech.edu/)
- NASA Exoplanet Archive. [Documentación y descripción de parámetros](https://exoplanetarchive.ipac.caltech.edu/docs/API_PS_columns.html).
- [Agregar otras fuentes bibliográficas utilizadas en la investigación].

---

## 👨‍💻 Autores

Desarrollado por **[Nombre del grupo]**, como parte del proyecto académico de **[Nombre de la asignatura]** en **[Nombre de la institución]**.

---

\<p align="center">
&#x20; \<b>🌎 Explorando otros mundos a través de los datos.\</b>
&#x20; \<br>
&#x20; \<sub>ExoSimilarity — [Año]\</sub>
\</p>
