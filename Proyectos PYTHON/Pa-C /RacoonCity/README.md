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
- [`Dataset_SISMO_IMPACTO.csv`](Dataset_SISMO_IMPACTO.csv): datos agregados y referencias de las fuentes. Para el índice se usan los daños de la EDAN de [SINAPROC](https://sig.sinaproc.gob.pa/server/rest/services/Hosted/Sismo9oct_EDAN_Conteos/FeatureServer/0) y la incidencia de pobreza multidimensional del [IPM censal 2023](https://www.undp.org/sites/g/files/zskgke326/files/2024-05/undp-pa-correginf.pdf).

## Cómo ejecutar el análisis

Con Python 3 instalado, descarga el script y el CSV en la misma carpeta. Abre una terminal en esa carpeta y ejecuta:

```bash
python -m pip install pandas numpy matplotlib
python Proyecto_sismo_estadisticas.py
```

El programa muestra las gráficas antes de guardarlas. Cierra las ventanas y responde `s` para exportar las gráficas en PNG y las tablas en CSV a `resultados_sismo/`, o `n` para salir sin guardar.

## Criterio de prioridad

El índice exploratorio combina la incidencia de pobreza multidimensional (50 %) y el índice de gravedad de daños (50 %). Los corregimientos con menos de 10 viviendas evaluadas se muestran aparte para evaluación adicional. La puntuación sirve para orientar el análisis y requiere validación en campo.
