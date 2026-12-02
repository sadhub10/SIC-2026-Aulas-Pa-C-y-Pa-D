"""Paquete de analisis de datos de GUMMY ERP.

Complementa a services/analisis_service.py (que ya calcula indicadores,
top de productos, ventas por categoria, ingresos por periodo, rotacion
sencilla y reposicion). Aqui se agregan analisis que ese servicio no tiene,
sobre todo comparaciones en lineas de tiempo.

Organizacion (cada modulo se puede importar por separado):

    estilo.py         Colores, creacion de figuras y conversion a PNG
    datos.py          Lectura de la base de datos en DataFrames de Pandas
    series_tiempo.py  Series por periodo, media movil, tendencia, variacion,
                      comparacion anual y comparacion entre grupos
    productos.py      Analisis ABC (Pareto), rotacion, cobertura y stock en el tiempo
    clientes.py       Top de clientes, ubicacion, vendedores, nuevos vs recurrentes
    patrones.py       Dia de la semana, mapa de calor dia/hora, distribucion de tickets
    graficas.py       Graficas de Matplotlib listas para la vista (bytes PNG)

Regla general: las funciones de analisis devuelven DataFrames o diccionarios y
las de graficas devuelven bytes PNG (o None si no hay datos). Ninguna funcion
modifica la base de datos. La documentacion completa esta en analytics/README.md.
"""
