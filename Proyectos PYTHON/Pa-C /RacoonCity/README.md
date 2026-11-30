# SISMO-IMPACTO | Equipo RacoonCity

Proyecto final del módulo de Python de Samsung Innovation Campus, SIC 2026. Analiza el impacto social del sismo del 9 de octubre de 2026 en Coclé y explora qué corregimientos de Penonomé podrían requerir atención prioritaria.

## Integrantes

| Integrante | Rol |
| --- | --- |
| Lianeth Arquiñez | Búsqueda, análisis de datos, Python |
| José Pablo Lo Giudice | Control de calidad de documentos |
| Franz Vera | Verificación de datos, análisis en Python y repositorio |
| Jefte Reyes | Productor audiovisual |

## Archivos

- [`Proyecto_sismo_estadisticas.py`](Proyecto_sismo_estadisticas.py): limpia los datos, calcula indicadores y genera tablas y gráficas.
- [`Dataset_SISMO_IMPACTO.csv`](Dataset_SISMO_IMPACTO.csv): datos agregados y referencias de las fuentes. Para el índice se usan los daños de la EDAN de [SINAPROC](https://sig.sinaproc.gob.pa/server/rest/services/Hosted/Sismo9oct_EDAN_Conteos/FeatureServer/0) (corte del 15 de noviembre de 2026) y la incidencia de pobreza del [IPM censal 2023](https://www.undp.org/sites/g/files/zskgke326/files/2024-05/undp-pa-correginf.pdf) (PNUD, Gabinete Social y MEF).

## Limitaciones de los datos

- **La asignación por corregimiento es aproximada.** La EDAN publica un punto por vivienda evaluada; para asignarla a corregimientos se cruzó ese punto con los límites del Censo 2023. La coordenada puede señalar el lugar donde se llenó la ficha y no la vivienda: en la cabecera, 265 de 384 viviendas comparten coordenada. El cruce espacial es un cálculo propio del equipo.
- **La evaluación no es un censo.** El mínimo de 10 viviendas evaluadas es un criterio exploratorio del proyecto para separar corregimientos con poca cobertura; no garantiza representatividad estadística. Riecito y Río Indio no tienen viviendas evaluadas y se presentan solo con su nivel de pobreza.
- **El índice de prioridad es exploratorio.** Combina la incidencia de pobreza (50 %) y un índice de gravedad de daños (50 %) que pondera los cinco niveles de daño con 5, 4, 3, 2 y 1. Ambas ponderaciones son supuestos del equipo y el resultado requiere validación en campo.
- **Las cifras de reconstrucción y de atenciones de salud son complementarias.** La reconstrucción (214 viviendas intervenidas por el Miviot, reporte del 24 de noviembre de 2026 recogido por [Metro Libre](https://www.metrolibre.com/nacionales/la-reconstruccion-de-viviendas-en-la-provincia-de-cocle-no-se-detiene-HB27626177) y [La República](https://larepublicapanama.com/nota/cocle-miviot-interviene-214-viviendas-danadas-por-el-sismo-y-12-escuelas-seran-demolidas-p)) cubre toda la provincia de Coclé y no se suma a los cortes de la EDAN. Las 2,000 atenciones de salud (1,200 al personal de salud y 800 a la población general, del 9 de octubre al 15 de noviembre) provienen de la propuesta del equipo y no pudieron verificarse en una fuente pública; el Minsa reporta 2,826 atenciones de salud en albergues a nivel nacional ([La Estrella](https://www.laestrella.com.pa/panama/nacional/minsa-mantiene-vigilancia-en-54-albergues-tras-el-terremoto-y-reporta-2826-atenciones-MB26634866)).

## Cómo ejecutar el análisis

Con Python 3 instalado, descarga el script y el CSV en la misma carpeta. Abre una terminal en esa carpeta y ejecuta:

```bash
python -m pip install pandas numpy matplotlib
python Proyecto_sismo_estadisticas.py
```

El programa muestra las gráficas antes de guardarlas. Cierra las ventanas y responde `s` para exportar las gráficas en PNG y las tablas en CSV a `resultados_sismo/`, o `n` para salir sin guardar.

## Criterio de prioridad

El índice exploratorio combina la incidencia de pobreza multidimensional (50 %) y el índice de gravedad de daños (50 %), que pondera los cinco niveles de daño con 5, 4, 3, 2 y 1. Los corregimientos con menos de 10 viviendas evaluadas se muestran aparte para evaluación adicional. La puntuación sirve para orientar el análisis y requiere validación en campo; véanse las limitaciones en la sección anterior.
