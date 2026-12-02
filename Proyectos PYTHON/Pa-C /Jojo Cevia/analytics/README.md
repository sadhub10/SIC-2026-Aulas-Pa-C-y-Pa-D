# `analytics/`: análisis de datos y gráficas

Este paquete reúne funciones de análisis de datos (con **Pandas**) y gráficas (con **Matplotlib**) pensadas para mostrarse en las vistas de Flet. Su foco son las **comparaciones en líneas de tiempo**: tendencia, media móvil, variación entre periodos, año contra año y varias series en la misma gráfica.

Ninguna función modifica la base de datos: solo leen.

---

## Contenido

1. [Cómo encaja en el proyecto](#1-cómo-encaja-en-el-proyecto)
2. [Convenciones comunes](#2-convenciones-comunes)
3. [Referencia de funciones](#3-referencia-de-funciones)
   - [`datos.py`](#datospy-lectura-de-la-base-de-datos)
   - [`series_tiempo.py`](#series_tiempopy-líneas-de-tiempo-y-comparaciones)
   - [`productos.py`](#productospy-productos-e-inventario)
   - [`clientes.py`](#clientespy-clientes-ubicación-y-vendedores)
   - [`patrones.py`](#patronespy-cuándo-y-cuánto-se-compra)
   - [`graficas.py`](#graficaspy-gráficas-para-las-vistas)
   - [`estilo.py`](#estilopy-colores-y-formato)
4. [Cómo mostrarlas en una vista](#4-cómo-mostrarlas-en-una-vista)
5. [Cómo leer cada análisis](#5-cómo-leer-cada-análisis)
6. [Limitaciones y decisiones](#6-limitaciones-y-decisiones)

---

## 1. Cómo encaja en el proyecto

```mermaid
flowchart LR
    DB[("data/gummy_erp.db")] --> D["analytics/datos.py<br/>DataFrames"]
    D --> A["series_tiempo · productos<br/>clientes · patrones<br/>(DataFrames / dict)"]
    A --> G["analytics/graficas.py<br/>(bytes PNG)"]
    A --> C["controllers/*<br/>(listas de dict)"]
    G --> C
    C --> V["views/*<br/>tabla() · imagen_grafica()"]
```

- **`datos.py`** lee la base de datos y la convierte en DataFrames.
- **Los módulos de análisis** (`series_tiempo`, `productos`, `clientes`, `patrones`) calculan tablas y devuelven DataFrames o diccionarios.
- **`graficas.py`** dibuja esas tablas con Matplotlib y devuelve la imagen como bytes PNG.
- **Los controladores** llaman a estas funciones y entregan el resultado a las **vistas**, que ya tienen `tabla()` e `imagen_grafica()` en [`views/componentes.py`](../views/componentes.py).

### Relación con `services/analisis_service.py`

El servicio que ya existe calcula los análisis básicos que usan hoy el dashboard y los reportes. `analytics/` **no repite** esos análisis; agrega otros nuevos:

| Ya existe en `services/analisis_service.py` | Nuevo en `analytics/` |
|:---|:---|
| Indicadores del dashboard, resumen de ventas | Comparación del periodo actual contra el anterior (KPI con % de cambio) |
| Ingresos por día / semana / mes / año | Series **completas** (periodos sin ventas en 0), trimestres, media móvil, tendencia |
| Gráfica de barras por mes y de línea por periodo | Variación entre periodos, comparación año contra año, acumulado, varias series en una gráfica |
| Productos más vendidos, ventas por categoría | Análisis ABC (Pareto 80/20) |
| Rotación sencilla (unidades vendidas) | Rotación real (vendidas / stock promedio), días de cobertura, stock en el tiempo |
| Resumen de movimientos (totales) | Entradas vs salidas por periodo |
| — | Top de clientes, ventas por estado/ciudad, por vendedor, clientes nuevos vs recurrentes |
| — | Día de la semana, mapa de calor día/hora, distribución del importe por venta |

Ambos usan los mismos colores y la misma técnica para generar imágenes, así que las gráficas se ven iguales en toda la aplicación.

---

## 2. Convenciones comunes

Todas las funciones siguen las mismas reglas, para que sean fáciles de combinar.

| Parámetro | Valores | Significado |
|:---|:---|:---|
| `periodo` | `"Día"`, `"Semana"`, `"Mes"`, `"Trimestre"`, `"Año"` (o `"D"`, `"W"`, `"M"`, `"Q"`, `"Y"`) | Cómo se agrupan las fechas |
| `columna` / `criterio` | `"ingresos"`, `"unidades"`, `"ventas"` | Qué se mide. `"ventas"` cuenta tickets: una venta con 3 productos cuenta 1 |
| `desde`, `hasta` | `"2018-01-01"`, `date`, `datetime` o `None` | Rango de fechas. Si `hasta` no tiene hora, **se incluye ese día completo** |
| `top` / `n` | entero | Cuántos elementos mostrar en rankings y comparaciones |

| Tipo de función | Devuelve | Sin datos |
|:---|:---|:---|
| Análisis (`serie_ventas`, `analisis_abc`, ...) | `pandas.DataFrame` o `dict` | DataFrame vacío con sus columnas, o ceros |
| Gráficas (`grafica_...`) | `bytes` (imagen PNG) | `None` |

Las tablas de series de tiempo siempre traen dos columnas de fecha:
- **`periodo`**: el `pd.Period` de Pandas, útil para seguir calculando.
- **`etiqueta`**: el texto para mostrar (`"Sep 2017"`, `"T3 2017"`, `"Sem 25/09/17"`...).

---

## 3. Referencia de funciones

### `datos.py`: lectura de la base de datos

Todas las demás funciones parten de estos DataFrames.

| Función | Devuelve (una fila por...) | Columnas principales |
|:---|:---|:---|
| `cargar_ventas(desde, hasta)` | producto vendido (detalle de venta) | `venta_id`, `fecha`, `cliente_id`, `cliente`, `ciudad`, `estado`, `vendedor`, `producto_id`, `producto`, `categoria`, `cantidad`, `precio_unitario`, `subtotal` |
| `cargar_tickets(desde, hasta)` | venta (ticket) | `venta_id`, `fecha`, `cliente`, `vendedor`, `productos`, `unidades`, `ingresos` |
| `cargar_movimientos(desde, hasta, producto_id)` | entrada o salida de inventario | `fecha`, `tipo`, `cantidad`, `producto_id`, `producto`, `delta` (+entrada / −salida) |
| `cargar_productos()` | producto | `producto_id`, `producto`, `categoria`, `precio`, `stock`, `stock_minimo`, `valor_inventario` |
| `filtrar_fechas(df, desde, hasta)` | — | Filtra cualquier DataFrame por su columna `fecha` |

Los datos que faltan se rellenan con texto para no perder filas al agrupar: `"Público general"` (venta sin cliente), `"Sin vendedor"`, `"Sin categoría"`, `"Sin ciudad"`, `"Sin estado"`.

### `series_tiempo.py`: líneas de tiempo y comparaciones

| Función | Qué calcula | Devuelve |
|:---|:---|:---|
| `serie_ventas(periodo, desde, hasta, completar=True)` | Ventas, unidades, ingresos y ticket promedio por periodo. Con `completar=True` los periodos sin ventas aparecen con 0 | `periodo`, `etiqueta`, `ventas`, `unidades`, `ingresos`, `ticket_promedio` |
| `agregar_media_movil(tabla, columna, ventana=3)` | Promedio de los últimos `ventana` periodos | La tabla + `media_movil` |
| `agregar_tendencia(tabla, columna)` | Recta de tendencia (mínimos cuadrados) | `(tabla + tendencia, pendiente)` |
| `variacion_entre_periodos(periodo, columna)` | Cambio contra el periodo anterior (mes contra mes, etc.) | `valor`, `anterior`, `variacion`, `variacion_pct` |
| `comparar_periodo_actual(dias=30, hasta=None)` | Últimos `dias` contra los `dias` anteriores | `dict` con rangos y, por métrica, `actual`, `anterior`, `variacion_pct` |
| `comparar_anios(columna)` | Mismo mes de distintos años | Filas Ene..Dic, una columna por año |
| `serie_acumulada(periodo, columna)` | Total acumulado desde el inicio | La serie + `acumulado` |
| `serie_por_grupo(grupo, periodo, columna, top=5)` | Una columna por categoría / producto / cliente / ciudad / estado / vendedor; el resto en `"Otros"` | `periodo`, `etiqueta`, una columna por grupo |

Utilidades: `codigo_periodo()` (traduce `"Mes"` → `"M"`), `agregar()` (suma la columna pedida), `completar_periodos()` y `con_etiquetas()`.

### `productos.py`: productos e inventario

| Función | Qué calcula | Devuelve |
|:---|:---|:---|
| `analisis_abc(criterio, desde, hasta, corte_a=80, corte_b=95)` | Clasificación ABC: A = productos que juntos suman el primer 80 %, B = hasta el 95 %, C = el resto y los no vendidos | `producto`, `valor`, `porcentaje`, `acumulado`, `clase` |
| `resumen_abc(criterio)` | Cuántos productos y cuánto valor hay en cada clase | `clase`, `productos`, `pct_productos`, `valor`, `pct_valor` |
| `stock_diario(hasta)` | Stock de cada producto al final de cada día, reconstruido con los movimientos | Fechas × `producto_id` |
| `evolucion_stock(producto_id, desde, hasta)` | Stock diario de un producto | `fecha`, `stock`, `stock_minimo` |
| `rotacion_inventario(desde, hasta)` | Rotación = vendidas / stock promedio; días de inventario = días / rotación | `unidades_vendidas`, `stock_promedio`, `stock_actual`, `rotacion`, `dias_inventario` |
| `cobertura_inventario(dias_historial=90, hasta, umbral_dias=15)` | Para cuántos días alcanza el stock al ritmo de venta reciente | `stock`, `venta_diaria`, `dias_cobertura`, `en_riesgo` |
| `entradas_vs_salidas(periodo, desde, hasta, producto_id)` | Unidades que entran y salen por periodo | `entradas`, `salidas`, `neto` |

### `clientes.py`: clientes, ubicación y vendedores

| Función | Qué calcula | Devuelve |
|:---|:---|:---|
| `top_clientes(n=10, desde, hasta, incluir_publico=False)` | Clientes con más ingresos (excluye ventas sin cliente) | `cliente`, `ventas`, `unidades`, `ingresos`, `ticket_promedio`, `ultima_compra` |
| `ventas_por_ubicacion(nivel="estado")` | Ventas por estado o ciudad del cliente | `ubicacion`, `clientes`, `ventas`, `unidades`, `ingresos`, `ticket_promedio` |
| `ventas_por_vendedor(desde, hasta)` | Desempeño de cada usuario que vende | `vendedor`, `ventas`, `ingresos`, `ticket_promedio`, `participacion` (%) |
| `clientes_nuevos_vs_recurrentes(periodo)` | Clientes que compran por primera vez vs los que regresan | `periodo`, `etiqueta`, `nuevos`, `recurrentes` |

### `patrones.py`: cuándo y cuánto se compra

| Función | Qué calcula | Devuelve |
|:---|:---|:---|
| `ventas_por_dia_semana(columna)` | Total y promedio por día de la semana (Lun..Dom) | `dia`, `total`, `promedio` |
| `mapa_calor_dia_hora(columna="ventas")` | Matriz 7 días × 24 horas | DataFrame 7 × 24 |
| `distribucion_tickets(intervalos=8)` | Cuántas ventas caen en cada rango de importe | `rango`, `desde`, `hasta`, `ventas` |
| `estadisticas_tickets()` | Media, mediana, mínimo, máximo y desviación del importe | `dict` |

### `graficas.py`: gráficas para las vistas

Cada función devuelve **bytes PNG** o `None`. Aceptan los mismos parámetros que el análisis en el que se basan.

**Líneas de tiempo y comparaciones**

| Función | Qué dibuja |
|:---|:---|
| `grafica_tendencia(periodo, columna, ventana=3)` | Valor real (línea naranja), media móvil (morada discontinua) y tendencia (gris punteada); la leyenda dice cuánto sube o baja por periodo |
| `grafica_comparacion_grupos(grupo, periodo, columna, top=5)` | Una línea por grupo (por ejemplo, las 5 categorías principales) en la misma línea de tiempo |
| `grafica_comparacion_anual(columna)` | Una línea por año sobre Ene..Dic (año contra año) |
| `grafica_variacion(periodo, columna)` | Barras verdes (sube) y rojas (baja) con el % de cambio contra el periodo anterior |
| `grafica_acumulada(periodo, columna)` | Área con el total acumulado |
| `grafica_entradas_salidas(periodo, producto_id=None)` | Barras de entradas y salidas de inventario con la línea del neto |
| `grafica_evolucion_stock(producto_id)` | Stock diario de un producto contra su stock mínimo; sombrea en rojo cuando queda por debajo |
| `grafica_clientes_nuevos(periodo)` | Barras apiladas de clientes nuevos y recurrentes |

**Productos, patrones y rankings**

| Función | Qué dibuja |
|:---|:---|
| `grafica_pareto(criterio, top=20)` | Diagrama de Pareto: barras por producto coloreadas por clase ABC y línea del % acumulado con la marca del 80 % |
| `grafica_mapa_calor(columna="ventas")` | Mapa de calor día × hora (horas pico) |
| `grafica_dia_semana(columna)` | Promedio por día de la semana, con el día más fuerte resaltado |
| `grafica_distribucion_tickets(intervalos=8)` | Histograma del importe por venta con la media y la mediana |
| `grafica_top_clientes(n, columna)` | Ranking horizontal de clientes |
| `grafica_ubicacion(nivel, columna, top)` | Ranking horizontal por estado o ciudad |
| `grafica_vendedores(columna)` | Ranking horizontal de vendedores |

### `estilo.py`: colores y formato

Paleta del logo (`NARANJA`, `MORADO`, `ROJO`, `DORADO`, `VERDE`, `GRIS`), `nueva_figura()`, `a_png()`, `formato_moneda()`, `etiqueta_periodo()` y `ejes_de_periodo()`. Este último escribe solo una de cada *k* etiquetas cuando hay muchos periodos, para que no se encimen.

---

## 4. Cómo mostrarlas en una vista

El patrón es el mismo que ya usan el dashboard y los reportes: **la vista llama al controlador y el controlador llama a `analytics`**.

**Controlador** (por ejemplo, `controllers/reporte_controller.py`):

```python
from analytics import graficas
from analytics import productos


def grafica_tendencia(periodo: str = "Mes"):
    return graficas.grafica_tendencia(periodo, columna="ingresos", ventana=3)


def clasificacion_abc() -> list[dict]:
    # Las vistas trabajan con listas de diccionarios, no con DataFrames
    return productos.analisis_abc().to_dict(orient="records")
```

**Vista** (por ejemplo, `views/reportes_view.py`):

```python
from views.componentes import imagen_grafica, moneda, panel, tabla

panel(imagen_grafica(controlador.grafica_tendencia("Mes")), "Tendencia de ingresos")

filas = [[f["producto"], moneda(f["valor"]), f"{f['acumulado']:.0f}%", f["clase"]]
         for f in controlador.clasificacion_abc()]
panel(tabla(["Producto", "Ingresos", "% acumulado", "Clase"], filas, numericas=(1, 2)), "Análisis ABC")
```

`imagen_grafica()` ya muestra un aviso ("Aún no hay datos suficientes...") cuando la gráfica es `None`.

**Tarjetas KPI con comparación**: `comparar_periodo_actual()` devuelve el valor actual y el % de cambio, listos para una tarjeta:

```python
kpi = series_tiempo.comparar_periodo_actual(dias=30)["metricas"]["ingresos"]
texto = moneda(kpi["actual"])
cambio = "—" if kpi["variacion_pct"] is None else f"{kpi['variacion_pct']:+.1f} % vs. periodo anterior"
```

**Selector de periodo**: igual que el `SegmentedButton` de la vista de reportes, usa `list(series_tiempo.PERIODOS)` como opciones y pasa la opción elegida como `periodo`.

---

## 5. Cómo leer cada análisis

| Análisis | Pregunta que responde | Cómo leerlo |
|:---|:---|:---|
| Media móvil | ¿Cuál es la tendencia real, sin picos sueltos? | Si la línea morada sube, el negocio crece aunque un mes haya sido malo |
| Tendencia lineal | ¿Subimos o bajamos en general? | La pendiente indica cuánto cambia la medida por periodo, en promedio |
| Variación entre periodos | ¿Este mes fue mejor que el anterior? | Verde = mejoró, rojo = empeoró. Si el periodo anterior fue 0, no hay % |
| Año contra año | ¿Este marzo fue mejor que el marzo pasado? | Compara meses equivalentes y elimina el efecto de la temporada |
| Comparación por grupos | ¿Qué categoría impulsa las ventas y cuándo? | Una línea por grupo en el mismo eje de tiempo |
| ABC / Pareto | ¿Qué pocos productos generan la mayor parte del dinero? | Los de clase A merecen prioridad de stock; los de clase C son candidatos a revisar |
| Rotación | ¿Cuántas veces se vende y repone el inventario? | Más alta = el stock se mueve rápido. `dias_inventario` alto = producto estancado |
| Cobertura | ¿Para cuántos días me alcanza el stock? | Menos de `umbral_dias` = hay que reponer pronto (`en_riesgo`) |
| Entradas vs salidas | ¿Estoy comprando más de lo que vendo? | Neto positivo = el inventario crece; negativo = se consume |
| Mapa de calor | ¿A qué hora y qué día se vende más? | Cuadros oscuros = horas pico |
| Distribución de tickets | ¿Las ventas son de importe parecido o hay unas pocas muy grandes? | Si la media es mucho mayor que la mediana, unas pocas ventas grandes inflan el promedio |
| Nuevos vs recurrentes | ¿Los clientes regresan? | Una barra morada que crece = clientes fieles |

---

## 6. Limitaciones y decisiones

- **Fecha de referencia**: `comparar_periodo_actual()` y `cobertura_inventario()` toman como "hoy" la **fecha de la última venta** si no se indica `hasta`. Los datos de demostración son de 2017-2018; usar la fecha real daría todo en 0.
- **Stock histórico**: se reconstruye sumando entradas y restando salidas. Todo cambio de stock de la aplicación registra un movimiento, así que el resultado coincide con el stock actual (comprobado con los datos de demostración). Si algún stock se cambiara sin movimiento, la diferencia se suma a toda la serie.
- **Periodos completos**: las series rellenan con 0 los periodos sin ventas. Sin ese paso, una línea uniría dos meses lejanos como si fueran seguidos, y la media móvil y la variación saldrían mal.
- **Variación desde 0**: si el periodo anterior vale 0, el % no se calcula (queda `NaN` o `None`), porque no se puede dividir entre 0.
- **Filtro de fechas en Pandas**: las fechas se filtran después de leer la base de datos. Con el volumen de este proyecto es rápido (todas las gráficas tardan menos de 0.2 s con los datos de demostración); con cientos de miles de ventas convendría filtrar en la consulta SQL.
- **Datos de demostración**: hay un solo vendedor y cada cliente compró una vez, así que `ventas_por_vendedor()` muestra una barra y `clientes_nuevos_vs_recurrentes()` no tiene recurrentes. Las funciones ya están listas para cuando haya más datos reales.
- **Sin `pyplot`**: las figuras se crean con `matplotlib.figure.Figure`, porque `pyplot` guarda estado global y no es seguro cuando el servidor web de Flet atiende varias sesiones.

### Por qué estos análisis

Se eligieron los indicadores que más se repiten en tableros de ventas e inventario de ERP: rotación de inventario, días de cobertura (*days of supply*), clasificación ABC y comparaciones contra el periodo anterior y el mismo periodo del año pasado. Fuentes consultadas:

- [Klipfolio: Inventory Dashboard](https://www.klipfolio.com/dashboards/supply-chain/inventory-dashboard)
- [Sigma Computing: Inventory management dashboard](https://www.sigmacomputing.com/blog/inventory-management-dashboard)
- [Infor: Inventory Turnover Analysis dashboard](https://docs.infor.com/csdis/2023.x/en-us/useradminlib_birst_cloud/sxdabug/dax1572269076339.html)
- [InetSoft: What metrics are tracked on ERP dashboards?](https://www.inetsoft.com/info/metrics-tracked-on-erp-dashboards/)
- [Odoo Apps: Inventory analytics (clasificación ABC)](https://apps.odoo.com/apps/modules/17.0/codeerts_inventory_analytics)
