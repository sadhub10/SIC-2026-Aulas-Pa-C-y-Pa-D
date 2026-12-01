
<h1 align="center">🧺 CanTrack 🇵🇦</h1>


<p align="center">
  Sistema de Análisis de la Evolución de la Canasta Básica y el Poder Adquisitivo en Panamá (2020–2025)
</p>

<p align="center">
  <img src="https://i.ibb.co/qYC9n5B6/FZTE2-G5-AYFH2-ZJKHF2-UULA772-E.jpg" alt="Carrito de compras" width="500">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/github-repo-blue?logo=github">
  <img src="https://img.shields.io/badge/SAMSUNG-1428A0?style=flat&logoColor=1428A0">
  <img src="https://img.shields.io/badge/🧺-CanTrack-228B22?style=flat">
  <img src="https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Versión-1.0-2E7D32?style=flat">
</p>


## Introducción

CanTrack es un proyecto desarrollado en Python que tiene como
finalidad analizar la evolución del costo de la Canasta Básica Familiar
de Alimentos en Panamá durante el periodo 2020-2025, considerando los
cambios económicos ocurridos antes, durante y después de la pandemia de
COVID-19.

El sistema permitirá procesar y comparar datos históricos relacionados
con los precios de los productos que conforman la canasta básica y los
salarios de los trabajadores panameños, con el propósito de identificar
variaciones en los costos de los alimentos y evaluar cómo estos cambios
se relacionan con la capacidad adquisitiva de la población.

Mediante herramientas de análisis y visualización de datos, se busca
generar información que facilite la comprensión de la situación
económica de los hogares panameños y permita evaluar la actualidad de la
composición de la canasta básica.



## Equipo encargado

<p style="font-size: 17px;">🚀 Tekno - innovación del futuro </p>

## Integrantes del equipo 

<ul>
  <li><strong>Solin Rodriguez</strong> - [Líder de proyecto y coordinador de documentación.]</li>
  <li><strong>Katherine Guevara</strong> - [Coordinadora de presentación y control documental.]</li>
  <li><strong>Jose De Bello</strong> - [Especialista en gestión y preparación de datos.]</li>
  <li><strong>Arquimedes Moran</strong> - [Desarrollador de software y responsable de implementación.]</li>
  <li><strong>Jhan Sanchez</strong> - [Desarrollador de software y responsable de pruebas y verificación.]</li>
</ul>


## Objetivo general

Desarrollar un sistema de análisis de datos en Python que permita
estudiar la evolución del costo de la canasta básica en Panamá entre
2020 y 2025, relacionándolo con los cambios salariales para evaluar su
impacto en la capacidad adquisitiva de la población.

## Estructura del proyecto

```
Tekno-innovación del futuro/
│
├── README.md
├── requirements.txt
│
├── Resultados-Proyecto/
│   └── CanTrack-Tekno/
│       ├── main.py
│       │
│       ├── modulos/
│       │   ├── __init__.py
│       │   ├── carga_datos.py
│       │   ├── limpieza_datos.py
│       │   ├── analisis_canasta.py
│       │   ├── analisis_salarios.py
│       │   └── visualizacion.py
│       │
│       ├── datos/
│       │   ├── dataset_analisis.csv
│       │   ├── salarios.csv
│       │   ├── total.csv
│       │   │
│       │   ├── canasta_basica/
│       │   │   ├── carnes.csv
│       │   │   ├── categorias.csv
│       │   │   ├── dataset_analisis.csv
│       │   │   ├── limpieza.ipynb
│       │   │   ├── productos.csv
│       │   │   └── total.csv
│       │   │
│       │   └── salarios/
│       │       ├── P0289562520241021124738Cuadro 2.csv
│       │       ├── P0579518620260911093542Cuadro 2.csv
│       │       ├── salario.csv
│       │       └── salarios.ipynb
│       │
│       └── resultados/
│           ├── graficas/
│           │   ├── 01_evolucion_mensual_canasta.png
│           │   ├── 02_promedio_anual_canasta.png
│           │   ├── 03_evolucion_por_categoria.png
│           │   ├── 04_evolucion_salarios_por_sector.png
│           │   └── 05_porcentaje_salario_canasta.png
│           │
│           ├── informes/
│           │   └── resumen_ejecucion.txt
│           │
│           └── tablas/
│               ├── comparacion_canasta_salario.csv
│               ├── control_calidad_canasta.csv
│               ├── costos_mensuales_por_categoria.csv
│               ├── resumen_anual_canasta.csv
│               ├── resumen_costos_por_producto.csv
│               ├── resumen_salarios_por_sector.csv
│               ├── salarios_formato_largo.csv
│               └── variaciones_mensuales_canasta.csv
│
├── datos/
│   ├── originales/
│   │   ├── canasta_basica.csv
│   │   ├── salario_2019_2023.csv
│   │   └── salario_2021_2025.csv
│   │
│   └── procesados/
│       ├── canasta_basica/
│       │   ├── carnes.csv
│       │   ├── categorias.csv
│       │   ├── productos.csv
│       │   └── total.csv
│       │
│       └── salarios/
│           └── salario.csv
│
└── notebooks/
    ├── 01_limpieza/
    │   ├── 01_canasta_basica/
    │   │   └── canasta_limpieza.ipynb
    │   │
    │   └── 02_salarios/
    │       └── salarios_limpieza.ipynb
```


## Tecnologías y herramientas

<ul>
  <li>
    <img src="https://i.ibb.co/5hz17DHx/python.png" alt="Python" width="40" align="center">
    <strong>Python:</strong> lenguaje de programación.
  </li>
  <li>
    <img src="https://i.ibb.co/rfXbYMp3/pandas.png" alt="Pandas" width="40" align="center">
    <strong>Pandas:</strong> procesamiento y análisis de datos.
  </li>
  <li>
    <img src="https://i.ibb.co/0j6Ss7k0/Numpy.png" alt="NumPy" width="40" align="center">
    <strong>NumPy:</strong> operaciones numéricas.
  </li>
  <li>
    <img src="https://i.ibb.co/Pz0FHkBx/Matplotlib.png" alt="Matplotlib" width="40" align="center">
    <strong>Matplotlib:</strong> creación de gráficos y visualizaciones.
  </li>
</ul>

## Fuentes de datos

- **Ministerio de Economía y Finanzas (MEF):** información histórica de la Canasta Básica Familiar de Alimentos.<br>
  <img src="https://i.ibb.co/twS4DQXX/Gemini-Generated-Image-10llcu10llcu10ll.jpg" alt="Logo MEF" width="90"><br>
  🔗 [Canasta Básica - MEF](https://www.mef.gob.pa/canasta-basica/)

- **Instituto Nacional de Estadística y Censo (INEC):** información estadística sobre ingresos y salarios.<br>
  <img src="https://i.ibb.co/7t6yk862/Gemini-Generated-Image-w0eq22w0eq22w0eq.jpg" alt="Logo INEC" width="90"><br>
  🔗 [Estadísticas del Trabajo 2023 - INEC](https://www.inec.gob.pa/Publicaciones/Default3.aspx?ID_PUBLICACION=1279&ID_CATEGORIA=5&ID_SUBCATEGORIA=39)<br>
  🔗 [Estadísticas del Trabajo 2025 - INEC](https://www.inec.gob.pa/Publicaciones/Default3.aspx?ID_PUBLICACION=1417&ID_CATEGORIA=5&ID_SUBCATEGORIA=39)


## Resultados esperados

-   Identificación de las variaciones en el costo de la canasta básica.
-   Comparación de precios de los productos a través del tiempo.
-   Análisis de la evolución de los salarios.
-   Evaluación de la relación entre el costo de la canasta y los
    ingresos.
-   Visualización de los resultados mediante gráficos y tablas.

## Proyecto

El desarrollo de nuestro proyecto CanTrack, nos basamos en el uso de diferentes archivos para consiguiente su analisis y brindar una respuesta clara al usuario, utilizando multiples librerias nativas de Python, para poder desarrollarlo.
<p align="center">
  <img src="https://i.ibb.co/5gj8wCcM/Cantrack.png" alt="Logo de CanTrack" width="250">
</p>

El sistema **CanTrack** organiza su funcionamiento a través de tres carpetas principales y un archivo ejecutable central:

* **📂 Fuente de datos (`datos/`):** Carpeta que almacena los conjuntos de datos históricos que serán analizados, organizados en los registros de la canasta básica y las series salariales.
* **🧩 Módulos de procesamiento (`modulos/`):** Directorio que reúne todos los scripts `.py` especializados (carga, limpieza, análisis y visualización) que `main.py` importa para procesar la información.
* **📊 Resultados generados (`resultados/`):** Carpeta donde se exportan automáticamente todas las salidas del análisis para el usuario: gráficas comparativas, informes detallados sobre la información y rangos utilizados, y tablas con resúmenes estadísticos.
* **⚙️ Ejecución principal (`main.py`):** Archivo central encargado de importar las librerías necesarias, invocar los distintos módulos de `/modulos` sobre los archivos de `/datos` y guardar todos los resultados finales en sus respectivas subcarpetas.


## Ejecucion del proyecto

En desarrollo.

1. **Clonar el repositorio:** Realizamos la clonacion del repositorio para su posterior ejecucion.

```bash
   git clone https://github.com
   cd "SIC-2026-Aulas-Pa-C-y-Pa-D/Proyectos PYTHON/Pa-C /Tekno-innovación del futuro"
   ```

  2. **Instalar las dependencias necesarias:** Realizamos la instalacion de las librerias utilizadas y todo lo necesario.
  ```bash
   pip install -r requirements.txt
   ```
   3. **Ejecutamos el script principal:** Ejecutamos el <strong>main.py</strong> para la posterior generacion de los archivos resultantes en `resultados/`
   ```bash
   cd Resultados-Proyecto/CanTrack-Tekno
   python main.py
   ```


## Resultados - Gráficas

A continuación se presentan las 5 visualizaciones generadas automáticamente por **CanTrack** tras procesar los datos históricos de la Canasta Básica y los salarios en Panamá (2020–2025):

**1. Evolución mensual del costo total de la canasta básica**  
Muestra la variación mes a mes del costo total de la canasta básica entre 2020 y 2025, destacando la tendencia alcista sostenida desde niveles cercanos a B/. 305 hasta superar los B/. 360.
<p align="center">
  <img src="https://i.ibb.co/cKhRcPhX/01-evolucion-mensual-canasta.png" alt="Evolución mensual del costo total de la canasta básica" width="450">
</p>

**2. Costo mensual promedio de la canasta por año**  
Resume el comportamiento anualizado mediante barras comparativas, evidenciando el incremento progresivo año tras año en el gasto promedio mensual de alimentación.
<p align="center">
  <img src="https://i.ibb.co/7dZ6LHKX/02-promedio-anual-canasta.png" alt="Costo mensual promedio de la canasta por año" width="450">
</p>

**3. Evolución mensual del costo por categoría de alimentos**  
Desglosa el comportamiento individual de cada grupo alimenticio (carnes, cereales, lácteos, vegetales y verduras, frutas, entre otros) para identificar qué categorías impulsan el aumento general.
<p align="center">
  <img src="https://i.ibb.co/fzcQR5Fn/03-evolucion-por-categoria.png" alt="Evolución mensual del costo por categoría" width="450">
</p>

**4. Evolución del sueldo medio mensual por sector**  
Compara la trayectoria de los ingresos mensuales entre los distintos sectores económicos del país (empresas públicas, privadas, gobierno central, municipios y zonas bananeras).
<p align="center">
  <img src="https://i.ibb.co/C3yLS30C/04-evolucion-salarios-por-sector.png" alt="Evolución del sueldo medio mensual por sector" width="450">
</p>

**5. Porcentaje del sueldo medio destinado a la canasta básica (2025)**  
Relaciona el costo de la canasta básica con los ingresos de cada sector en 2025, reflejando la presión sobre el poder adquisitivo (superando el 40 % en sectores como zonas bananeras y municipios).
<p align="center">
  <img src="https://i.ibb.co/Cstq9Hr5/05-porcentaje-salario-canasta.png" alt="Porcentaje del sueldo medio destinado a la canasta" width="450">
</p>

## Autores

| [<img src="https://i.ibb.co/S4jLz6DC/fa738a5d-f3c2-4fb2-8a2c-95e4e62a4ead.png" width="115"><br><sub>Solin Rodriguez</sub>](https://www.linkedin.com/in/solin-rodriguez/) | [<img src="https://i.ibb.co/2300zxCJ/Studio-Portrait-of-a-Smiling-Woman.png" width="115"><br><sub>Katherine Guevara</sub>](https://www.linkedin.com/in/katherine-i-guevara-m-262a64309/) | [<img src="https://i.ibb.co/0VcQQJmy/Josedebello.jpg" width="115"><br><sub>Jose De Bello</sub>](https://www.linkedin.com/in/jose-angel-de-bello-choy-29704a22a/) | [<img src="https://i.ibb.co/s98X1B5Y/Gemini-Generated-Image-hgim14hgim14hgim.jpg" width="115"><br><sub>Arquimedes Moran</sub>](https://www.linkedin.com/in/arquimedes-mor%C3%A1n-412716284/) | [<img src="https://i.ibb.co/DDg8J9nR/Jhan-Sanchez.jpg" width="115"><br><sub>Jhan Sanchez</sub>](https://www.linkedin.com/in/jhan-s%C3%A1nchez-7a1774453/) |
| :---: | :---: | :---: | :---: | :---: |
