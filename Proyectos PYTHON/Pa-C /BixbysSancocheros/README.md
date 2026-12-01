<div align="center">

# 🔎 Aletheia Analytics
### *La verdad detrás de los datos académicos*

**Sistema de análisis y alerta temprana del rendimiento académico en Python**

Samsung Innovation Campus 2026 · Proyecto Final del Módulo Python · Aula **Pa-C** · Equipo **Bixbys Sancocheros**

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-análisis-150458?logo=pandas&logoColor=white)
![matplotlib](https://img.shields.io/badge/matplotlib-gráficas%20e%20interfaz-11557C)
![seaborn](https://img.shields.io/badge/seaborn-estilo-4C72B0)
![Datos](https://img.shields.io/badge/Datos-Mineduc%202025-2E9150)
![UNESCO](https://img.shields.io/badge/UNESCO-Igualdad%20y%20no%20discriminación-0077D4)

</div>

---

## 📌 Tabla de contenido
1. [Equipo](#-equipo)
2. [Planteamiento del problema](#-planteamiento-del-problema)
3. [Objetivos](#-objetivos)
4. [Dataset](#-dataset)
5. [Flujo de trabajo y herramientas](#️-flujo-de-trabajo-y-herramientas)
6. [Interfaz gráfica](#️-interfaz-gráfica)
7. [Cómo ejecutarlo](#️-cómo-ejecutarlo)
8. [Resultados](#-resultados-región-del-maule-2025)
9. [Propuesta de solución](#-propuesta-de-solución)
10. [Valor UNESCO](#-valor-unesco)
11. [Extensión: antes y después de la tecnología](#-extensión-antes-y-después-de-la-tecnología)
12. [Estructura del proyecto](#-estructura-del-proyecto)
13. [Fuentes](#-fuentes)

---

## 👥 Equipo

| Integrante | Rol |
|---|---|
| **Mario Vásquez** | 👑 Líder del proyecto: coordinación, presentación y pitch |
| **Milaynes Aguilar** | 📊 Visualizaciones: gráficas de resultados y reporte de hallazgos |
| **José Casas** | 🚨 Desarrollo: módulo de alertas, README y repositorio |
| **Héctor Castillo** | 🧮 Análisis de datos: limpieza del CSV, análisis con pandas e interfaz |
| **Miguel González** | 🎬 Video de un minuto y apoyo en la revisión de resultados |

---

## ❗ Planteamiento del problema

En Panamá, **27,855 estudiantes** repitieron el grado tras el año lectivo 2025 y, por segundo año seguido, **más de 10,000 abandonaron las aulas** (La Estrella de Panamá, 2026, con datos de Meduca SIG).

La reprobación suele ser el paso previo al abandono, pero casi siempre se detecta **tarde**, cuando la nota final ya salió. Las escuelas registran notas y asistencia, pero rara vez las usan para anticiparse.

> **Pregunta:** ¿podemos usar las notas y la asistencia para avisar a tiempo?

**Aletheia** (en griego, *verdad* o *lo que sale a la luz*) convierte esos registros en alertas que permiten actuar antes.

---

## 🎯 Objetivos

**General:** detectar a tiempo a los estudiantes en riesgo de reprobar o abandonar, a partir de su rendimiento y su asistencia.

**Específicos:**
1. Cargar, limpiar y preparar un dataset real de rendimiento por estudiante con pandas.
2. Calcular estadísticas descriptivas y tasas de reprobación por grupos (nivel, dependencia, género y zona).
3. Medir la relación entre asistencia y reprobación.
4. Clasificar a cada estudiante en un **semáforo de riesgo** 🔴🟡🟢 que explica el motivo de cada alerta.
5. Mostrar los resultados en gráficas y en una interfaz gráfica fácil de usar.

---

## 📂 Dataset

**Rendimiento por Estudiante 2025 · Centro de Estudios del Ministerio de Educación de Chile (Mineduc)**
🔗 <https://datosabiertos.mineduc.cl/rendimiento-por-estudiante-2/>

Es un dataset **oficial y anónimo**, con un registro por estudiante. Panamá no publica datos por estudiante, por eso se usó este dataset en español con la misma estructura que tendría una planilla escolar.

El archivo oficial trae unos 3.5 millones de registros (más de 600 MB). Con `src/preparar_datos.py` se filtró **la Región del Maule, enseñanza básica y media regular**:

| | |
|---|---|
| 👩‍🎓 Estudiantes | **190,745** |
| 🏫 Escuelas | **635** |
| 📍 Comunas | **30** |
| 📦 Archivo | `data/rendimiento_estudiantes.zip` (se descomprime solo al ejecutar) |

<details>
<summary><b>Ver columnas del dataset</b></summary>

| Columna | Descripción |
|---|---|
| `id_estudiante` | Identificador anónimo (MRUN) |
| `establecimiento`, `comuna`, `region` | Ubicación de la escuela |
| `dependencia` | Municipal, particular subvencionado, particular pagado, SLEP, administración delegada |
| `zona` | Urbana o rural |
| `nivel`, `grado` | Básica o media (científico-humanista / técnico-profesional) |
| `genero`, `edad` | Datos del estudiante |
| `promedio` | Promedio general anual (escala 1.0 a 7.0, se aprueba con 4.0) |
| `asistencia` | Porcentaje de asistencia anual |
| `situacion_final` | Promovido, Reprobado o Retirado |

</details>

---

## ⚙️ Flujo de trabajo y herramientas

```
 1. Carga del CSV  →  2. Limpieza  →  3. Análisis descriptivo  →  4. Semáforo de riesgo  →  5. Gráficas e interfaz
```

**Herramientas:** Python · pandas · matplotlib · seaborn · Google Colab · Visual Studio Code · GitHub

### Contenidos del módulo aplicados

| Contenido de clase | Dónde se usa |
|---|---|
| POO (`__init__`, `__str__`, `__repr__`, `__eq__`, `__len__`) | Clases `Estudiante`, `AnalizadorRendimiento` y `AppAletheia` |
| Listas, diccionarios y JSON | Resúmenes, menú de botones y `reporte_resumen.json` |
| Cola (FIFO) | `ColaAlertas`: atiende primero a los estudiantes en rojo con más riesgo |
| Pila (LIFO) | `PilaHistorial`: últimas acciones del menú |
| Tabla hash | `TablaHash`: buscar un estudiante por su ID |
| Búsqueda binaria | Verificar si existe un ID |
| Quick Sort y Merge Sort | Top de riesgo y ranking de escuelas |
| pandas y estadística | Media, mediana, moda, desviación estándar, varianza y `groupby` |
| matplotlib y seaborn | Gráficas y ventana con botones (`matplotlib.widgets`) |

### 🚦 Reglas del semáforo

| Nivel | Condición (basta con una) |
|---|---|
| 🔴 **Rojo** | Reprobó o se retiró · promedio menor a 4.0 · asistencia menor a 85 % |
| 🟡 **Amarillo** | Promedio menor a 5.0 · asistencia entre 85 % y 89 % |
| 🟢 **Verde** | Ninguna de las anteriores |

Cada estudiante recibe también un **puntaje de riesgo** de 0 a 100 (60 % nota y 40 % asistencia) para ordenar las alertas.

---

## 🖥️ Interfaz gráfica

El sistema se usa desde una **ventana con botones** hecha con `matplotlib.widgets` (la misma biblioteca de las gráficas, sin librerías extra). Desde ahí se ve:

- 📋 Resumen general · 📉 Asistencia y reprobación · 🚦 Semáforo de riesgo
- 🏫 Reprobación por nivel, dependencia, género y zona
- 🔝 Top 10 en riesgo · 🚨 Siguiente alerta de la cola · 🏆 Escuelas con más alertas
- 🔍 Búsqueda de un estudiante por ID · 💾 Guardar captura

| Resumen general | Semáforo de riesgo |
|---|---|
| ![Resumen](reportes/app_resumen.png) | ![Semáforo](reportes/app_semaforo.png) |

---

## ▶️ Cómo ejecutarlo

**Opción rápida (Windows):** doble clic en **`ABRIR_APP.bat`**. Descomprime los datos, instala las librerías y abre la ventana.

**Opción manual:**
```bash
pip install -r requirements.txt
# Descomprimir data/rendimiento_estudiantes.zip dentro de data/
python src/app_grafica.py     # interfaz gráfica
python src/main.py            # menú en la terminal
```

<details>
<summary><b>Preparar el dataset desde el CSV oficial (opcional)</b></summary>

```bash
python src/preparar_datos.py RUTA_DEL_CSV_OFICIAL --region 7 --anio 2025
```
</details>

---

## 📊 Resultados (Región del Maule, 2025)

| Indicador | Valor |
|---|---|
| Estudiantes analizados | **190,745** |
| Reprobaron | **1.8 %** |
| Se retiraron | **0.9 %** |
| Promedio general | **6.07** (mediana 6.2) |
| Asistencia media | **90.8 %** |

### 1️⃣ La asistencia anticipa la reprobación
Con **menos de 70 %** de asistencia reprueba el **24 %**; con **95 % o más**, solo el **0.6 %** (unas 40 veces menos).

![Reprobación por asistencia](reportes/g1_reprobacion_asistencia.png)

### 2️⃣ Semáforo de riesgo
**25,861** estudiantes en rojo (13.6 %), **31,085** en amarillo (16.3 %) y **133,799** en verde (70.1 %).
El **73 %** de quienes reprobaron ya tenía asistencia menor a 90 %: la señal se ve desde temprano.

![Semáforo de riesgo](reportes/g2_semaforo.png)

### 3️⃣ Factores de riesgo
Más reprobación en **media técnico-profesional** (4.5 %) y en escuelas de **administración delegada** (5.8 %). Los hombres reprueban más que las mujeres (2.3 % frente a 1.3 %).

![Reprobación por nivel y tipo de establecimiento](reportes/g3_nivel_dependencia.png)

---

## 💡 Propuesta de solución

| | |
|---|---|
| 1️⃣ **Asistencia** | Vigilarla desde el primer mes |
| 2️⃣ **Tutorías** | Primero en los grupos con más reprobación |
| 3️⃣ **Semáforo** | Atender rojo, luego amarillo, siempre con el motivo |
| 4️⃣ **Panamá** | Funciona con planillas de escuelas de Panamá o de la UTP |

---

## 🌍 Valor UNESCO

### ⚖️ Igualdad y no discriminación
Detectamos a tiempo a quien está en riesgo, **sin importar su escuela, su zona o su género**, para que ningún estudiante quede atrás. Además, compartimos el conocimiento obtenido de datos abiertos, como propone el Artículo I de la Constitución de la UNESCO.

---

## 🕰️ Extensión: antes y después de la tecnología

Por sugerencia de la profesora, en la carpeta [`extension_antes_despues/`](extension_antes_despues/) se comparan tres años de la misma región:

| | 2007 · Antes | 2019 · Después | 2025 · Hoy |
|---|---|---|---|
| Reprobación | 5.9 % | 2.7 % | 1.8 % |
| Inasistencia crónica (menos de 90 %) | 15.2 % | 22.0 % | 27.4 % |

La reprobación **bajó**, pero la inasistencia crónica **casi se duplicó**. Estos datos no miden el uso de tecnología: muestran qué cambió entre épocas, no prueban la causa.

![Antes y después](extension_antes_despues/reportes/app_comparacion.png)

---

## 🗂️ Estructura del proyecto

```
BixbysSancocheros/
├── README.md
├── requirements.txt
├── ABRIR_APP.bat                  ← abre la interfaz gráfica
├── data/
│   └── rendimiento_estudiantes.zip
├── src/
│   ├── app_grafica.py             ← interfaz gráfica (botones)
│   ├── main.py                    ← menú en la terminal
│   ├── modelos.py                 ← clases Estudiante y AnalizadorRendimiento
│   ├── estructuras.py             ← cola, pila, tabla hash, ordenamientos y búsqueda
│   ├── graficas.py                ← gráficas del menú
│   ├── graficas_resultados.py     ← gráficas de la presentación
│   └── preparar_datos.py          ← limpieza del CSV oficial
├── reportes/                      ← gráficas y capturas
├── presentacion/
│   └── Aletheia_Analytics_SIC.pptx
└── extension_antes_despues/       ← comparación 2007 · 2019 · 2025
```

---

## 📚 Fuentes
- Centro de Estudios Mineduc. *Rendimiento por estudiante*. Datos Abiertos Mineduc.
- La Estrella de Panamá (03/03/2026). *Fracaso escolar persiste: más 27 mil alumnos reprobados*.
- UNESCO. *Constitución de la UNESCO*, Artículo I.

<div align="center">

**Bixbys Sancocheros** · Samsung Innovation Campus 2026 · Aula Pa-C

</div>
