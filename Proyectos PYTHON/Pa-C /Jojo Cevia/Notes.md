# GUMMY ERP — Notas de implementación y estado

## Resumen
- **main.py**: punto de entrada web (`http://localhost:8550`). `ft.run(main, AppView.WEB_BROWSER)`.
- **Entrada**: `mostrar_login()` → pantalla oscura (`#101014`), foco en campos del centro de sesión. Al autenticar → `mostrar_aplicacion(usuario)`.
- **Menú**: `NavigationRail` extendido (260px mínimo) con logo, usuario y rol. `on_change` abre sección con `ProgressRing` de carga.
- **Tema**: `theme_mode=LIGHT`, `color_scheme_seed=NARANJA`, fuente `Inter` (`fonts/Inter-Regular.ttf`). Fondo del workspace `#EEF1F5`.
- **Assets**: `assets/` (Logo.png, Banner.png, imagen-login-copy.png, fonts/Inter-Regular.ttf, fonts/OFL.txt).

## Estructura de carpetas (tipo módulo, 0 flet)
(None)

## Gráficas (`graficas_view.py`)
- `barras(filas, etiqueta, valor, formato, colores)`: **barras horizontales proporcionales**, con etiqueta, valor escalado y escala común. `colores` opcional (por defecto la paleta `COLORES`).
- `tendencia(filas)`: **columnas verticales** con base común y desplazamiento para períodos largos. Cada barra incluye:
  - tooltip con `periodo: $valor`
  - label de período debajo
  - `tooltip` nativo de Flet para detalle
- Error detectado y corregido en `tendencia()`: la versión original usaba solo un color fijo y no mostraba etiqueta/valor por columna. Ahora muestra el monto y el período en cada barra.

## Reporte (`reportes_view.py`)
- Filtros: ` periodo`, ` cliente`, `producto`, `estado` (SelectDropdowns).
- Tabla de ventas: `tabla(columnas, filas, numericas, mensaje_vacio)` con alternancia y fondo de celdas.
- Exportación: botón `Gastos` (filtra por estado) y `CSV` (descarga los datos filtrados).
- Resumen: lista de compras, controles de búsqueda en cliente y producto.

## UI (`componentes.py`)
- Colores: `NARANJA`, `ROJO`, `AZUL`, `MORADO`, `DORADO`, `AMARILLO`, `VERDE`, `OSCURO`, `FONDO`, `TEXTO_SUAVE`, `TEXTO_PRIMARIO`, `SUPERFICIE`, `SUPERFICIE_SUAVE`, `BORDE`, `COLOR_PISTA_GRAFICA`, `FONDO_LOGIN`, `TARJETA_LOGIN`, `CAMPO_LOGIN`, `BORDE_LOGIN`, `BORDE_CAMPO_LOGIN`, `TEXTO_SUAVE_LOGIN`, `ERROR_LOGIN`, `SOMBRA_LOGIN`, `FONDO_ACENTO_LOGIN`, `FONDO_BENEFICIO_LOGIN`.
- Componentes: `encabezado`, `panel`, `tarjeta_indicador`, `tabla`, `etiqueta`, `campo`, `buscador`, `boton_principal`, `mostrar_mensaje`, `dialogo_formulario`, `confirmar`.

## Estados de datos
- `data_demo.json`: semilla de datos (usuarios, departamentos, empleados, clientes, productos, pedidos, ventas, compras).
- `gummy_erp.db`: SQLite de la aplicación (se crea con `init_db()` si no existe).
