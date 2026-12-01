# EcoTrace
## Equipo Arabion · Aula Pa-D · Módulo de Python · Samsung Innovation Campus
Aplicación web local desarrollada en Python con **Streamlit** que permite a los conductores en Panamá calcular cuánto les cuesta al mes (en Balboas, B/.) y cuánto CO<sub>2</sub> emite su vehículo particular al desplazarse hacia el trabajo, además de comparar distintos modelos disponibles en el mercado panameño.


## Planteamiento del problema

En Panamá, el impacto económico y ambiental del uso del vehículo particular para desplazamientos diarios es cada vez más crítico:
* **Alza sostenida del combustible:** Entre febrero de 2021 y noviembre de 2026, la gasolina de 91 octanos aumentó un **49.5 %** (pasando de B/. 0.737 a B/. 1.102 por litro). Solo en el último año (noviembre de 2025 a noviembre de 2026), el incremento fue de casi un **30 %** (de B/. 0.851 a B/. 1.102 por litro).
* **Estancamiento en eficiencia de emisiones:** Durante el mismo período (2021–2026), los vehículos nuevos apenas redujeron su promedio de emisiones de CO<sub>2</sub> en un **2.5 %**, debido al auge en la compra de camionetas tipo SUV.
* **Ausencia de subsidio particular:** Mientras el subsidio estatal cubre sectores como transporte público, alimentos, agro y pesca, el ciudadano que utiliza su automóvil particular para ir a trabajar asume el costo íntegro del combustible.
* **Crecimiento vehicular y falta de visibilidad:** El parque vehicular creció un **11.7 %** entre 2020 y 2024 (según datos del INEC), pero la mayoría de los conductores y compradores desconocen el gasto mensual real en dinero y la huella de carbono asociada a su modelo de vehículo.

---

## Objetivos

* **Objetivo General:** Desarrollar un Producto Mínimo Viable (MVP) en Python que permita estimar el gasto económico mensual/anual y las emisiones de CO<sub>2</sub> de vehículos particulares en Panamá utilizando datos reales y factores de emisión locales.
* **Objetivos Específicos:**
  * Centralizar y limpiar un catálogo de 12 modelos de vehículos comercializados en Panamá con sus consumos reales de laboratorio.
  * Calcular costos de operación y emisiones tanto para modelos del catálogo como para vehículos personalizados ingresados por el usuario (km/L).
  * Comparar el ahorro económico y ambiental entre dos modelos distintos.
  * Visualizar estadísticas del mercado, rankings de eficiencia e histórico de costos entre 2021 y 2026.
  * Permitir la exportación de reportes en formato CSV y el almacenamiento del historial de consultas en JSON.


## Relación con la UNESCO

De acuerdo con los principios establecidos en la Constitución de la UNESCO (Artículo I - Propósitos y funciones), el proyecto **EcoTrace** se alinea con los siguientes **Valores de la UNESCO**:

* **Paz y seguridad:** Fomenta el bienestar colectivo y la estabilidad social mediante el uso responsable de los recursos energéticos y la mitigación del impacto ambiental en las comunidades.
* **Derechos humanos y libertades fundamentales:** Promueve el derecho ciudadano al acceso libre y transparente a información ambiental y económica clave para tomar decisiones informadas sobre su movilidad diaria.
* **Igualdad y no discriminación:** Democratiza el acceso a herramientas de análisis técnico, permitiendo que cualquier conductor o comprador en Panamá evalúe el costo real y las emisiones de su vehículo en igualdad de condiciones, sin requerir conocimientos especializados.
* **Diversidad cultural y diálogo:** Impulsa una conversación abierta y basada en datos reales sobre los hábitos de transporte en Panamá, adaptándose a las distintas necesidades de movilidad de cada usuario.
* **Sostenibilidad y ética global:** Promueve la conciencia ecológica y la responsabilidad individual frente al cambio climático al visibilizar de forma clara las emisiones de CO₂ generadas por cada desplazamiento diario.


## Resultado del proyecto

Una aplicación web interactiva con interfaz de pestañas en **Streamlit** que ofrece las siguientes funcionalidades:
1. **Catálogo de vehículos:** Visualización de 12 modelos vendidos en Panamá con su consumo real (L/100 km) y (km/L).
2. **Cálculo de gasto personal:** Estimación mensual y anual en Balboas (B/.) y kilogramos de CO<sub>2</sub> según los kilómetros diarios recorridos y días laborales.
3. **Comparador de modelos:** Cálculo directo de cuánto dinero y emisiones se ahorran al elegir un vehículo frente a otro.
4. **Cálculo para otro modelo:** Soporte para ingresar manualmente el rendimiento (km/L) de cualquier vehículo fuera del catálogo (ej. un pick-up diésel).
5. **Ranking de eficiencia:** Clasificación de los modelos del catálogo del más económico al más costoso de mantener, acompañado de un gráfico de barras.
6. **Estadísticas del dataset:** Cálculo de promedio, mediana y análisis de la relación entre el tamaño del motor y el consumo de combustible.
7. **Histórico 2021–2026:** Evolución anual del precio del combustible en Panamá, el promedio de CO<sub>2</sub> de autos nuevos y el costo de mantenimiento por modelo.
8. **Exportación y persistencia:** Descarga de reportes en formato `.csv` y guardado automático del historial de consultas en `.json`.


## Herramientas y archivos

### Stack Tecnológico
* **Lenguaje:** Python 3
* **Interfaz Web:** Streamlit
* **Análisis y manipulación de datos:** Pandas
* **Control de versiones:** Git y GitHub

### Arquitectura del Repositorio y Equipo
Cada integrante del equipo es responsable de un módulo independiente para mantener una arquitectura limpia:

| Archivo | Responsable | Descripción |
| :--- | :--- | :--- |
| `app.py` | Pablo Delgado | Interfaz principal en Streamlit (pestañas) e integración de todos los módulos. |
| `modelos.py` | Alan Aguilar | Definición de la clase `Vehiculo` bajo Programación Orientada a Objetos (POO). |
| `calculos.py` | Nohelis Moreno | Implementación y verificación de las 8 ecuaciones matemáticas de consumo, costos y emisiones. |
| `datos.py` | Keren Guevara | Lectura y limpieza con `pandas` de los CSV (2015–2026), filtrado del catálogo de Panamá, precios, factores y manejo del historial JSON. |
| `reportes.py` | Alfredo Reigosa | Generación de rankings, estadísticas descriptivas, serie histórica 2021–2026, datos para gráficos y exportación a CSV. |



## Fuentes de datos y multimedia

* **Consumo de combustible y especificaciones vehiculares:** Dataset oficial de consumo de combustible de Canadá (años modelo 2015–2026), filtrado exclusivamente a 12 modelos comercializados en el mercado panameño.
* **Precios del combustible en Panamá:** Precios oficiales históricos y vigentes de la gasolina de 91 octanos (2021–2026) [Secretaría Nacional de Energía de Panamá].
* **Factor de emisión de CO<sub>2</sub>:** Factores oficiales de emisión por litro de combustible quemado proporcionados por el **Ministerio de Ambiente de Panamá (MiAmbiente)**.
* **Estadísticas del parque vehicular:** Datos de crecimiento vehicular en Panamá (2020–2024) del **Instituto Nacional de Estadística y Censo (INEC)**.

