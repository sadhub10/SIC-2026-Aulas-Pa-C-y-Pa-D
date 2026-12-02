<p align="center">
  <img src="assets/Logo.png" alt="Logotipo de GUMMY ERP" width="260">
</p>

<h1 align="center">GUMMY ERP: gestión y análisis de datos para pequeños negocios (2026)</h1>

<p align="center">
  <strong>Python Data System</strong><br>
  Proyecto académico del equipo <strong>Jojo Sevilla</strong>.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Estado-Funcional-FF6B00?style=for-the-badge" alt="Estado: funcional">
  <img src="https://img.shields.io/badge/Equipo-Jojo%20Sevilla-7137C8?style=for-the-badge" alt="Equipo Jojo Sevilla">
  <img src="https://img.shields.io/badge/A%C3%B1o-2026-D72638?style=for-the-badge" alt="Año 2026">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python 3.12">
  <img src="https://img.shields.io/badge/Flet-1.1.3-101014?style=flat-square&logo=flutter&logoColor=white" alt="Flet 1.1.3">
  <img src="https://img.shields.io/badge/SQLAlchemy-2.1.9-D71F00?style=flat-square" alt="SQLAlchemy 2.1.9">
  <img src="https://img.shields.io/badge/Pandas-3.1.1-150458?style=flat-square&logo=pandas&logoColor=white" alt="Pandas 3.1.1">
  <img src="https://img.shields.io/badge/Matplotlib-3.11.2-11557C?style=flat-square" alt="Matplotlib 3.11.2">
  <img src="https://img.shields.io/badge/SQLite-sqlite3-003B57?style=flat-square&logo=sqlite&logoColor=white" alt="SQLite">
  <img src="https://img.shields.io/badge/bcrypt-5.0.0-4B4B4B?style=flat-square" alt="bcrypt 5.0.0">
  <img src="https://img.shields.io/badge/Arquitectura-MVC-C7CBD1?style=flat-square" alt="Arquitectura MVC">
</p>

---

## Contenido

| | | |
|:---|:---|:---|
| [Equipo](#equipo) | [Planteamiento](#planteamiento) | [Objetivos](#objetivos) |
| [Herramientas](#herramientas) | [Resultado](#resultado) | [Límites](#límites) |
| [Estado](#estado) | [Cómo ejecutarlo](#cómo-ejecutarlo) | [Credenciales de prueba](#credenciales-de-prueba) |
| [Arquitectura](#arquitectura) | [Estructura](#estructura) | [Base de datos](#base-de-datos) |
| [Análisis de datos](#análisis-de-datos) | [Fuentes de datos](#fuentes-de-datos) | [Valores UNESCO](#valores-unesco) |
| [Recursos gráficos](#recursos-gráficos) | | |

---

## Equipo

**Equipo Jojo Sevilla**

* Víctor Montes (apellido 2 pendiente): líder del equipo
* Jim (apellidos pendientes)
* Jorge Rodas
* Celinet (apellidos pendientes)
* Aaron (apellidos pendientes)

> Los apellidos que faltan y el rol de cada integrante se completan más adelante.

---

## Planteamiento

Un pequeño negocio suele registrar sus ventas, su inventario y sus clientes en cuadernos u hojas sueltas. Los datos existen, pero nadie los mira juntos, así que cuesta responder preguntas básicas: qué se vende más, cuánto se ingresa por período, qué productos casi no rotan y cuáles hay que reponer ya.

**GUMMY ERP** es un pequeño sistema ERP web desarrollado **completamente en Python**. No solo registra información: la convierte en indicadores y gráficas que cualquier persona puede leer sin saber programar.

Y mirar un solo número también engaña. En los datos de demostración (71 productos, 36 clientes y 36 ventas, de enero de 2017 a agosto de 2018) las ventas suman 53 148, pero:

* **Una sola venta de 16 128 es el 30 % de todo lo vendido.** Es de "Telefonía fija 01": solo 8 unidades, pero 30 % de los ingresos. Por unidades vendidas ese producto ni aparece entre los primeros (los primeros son "Accesorios de cómputo 06" y "Automotriz 01", con 20 unidades cada uno).
* **Septiembre de 2017 concentra el 33,5 % de los ingresos** por esa misma venta. El ticket promedio es 1 476, pero la mediana es 923: el promedio solo no describe una venta típica.
* **17 de los 71 productos (24 %) están en o bajo su stock mínimo** y 3 están en cero. Sin un reporte, nadie lo ve hasta que el cliente pide algo que no hay.

GUMMY ERP pone las ventas, el inventario y los clientes en una sola base de datos y las compara de varias formas, para que el negocio decida con la imagen completa y no con un solo conteo.

---

## Objetivos

1. Registrar productos, clientes, ventas y movimientos de inventario en una sola aplicación, con reglas que eviten errores (no vender sin stock, no borrar un producto que ya se vendió).
2. Comparar con Pandas qué se vende más **por unidades y por ingresos** (no solo uno de los dos), cuánto se ingresa por mes, trimestre o año, y qué productos rotan poco.
3. Dejar todo en un dashboard y en reportes que cualquier persona pueda usar desde el navegador sin saber programar.
4. Separar los roles: el **administrador** ve y modifica todo; el **vendedor** vende y consulta, pero no cambia precios ni borra datos.
5. Que cada número tenga origen claro: los datos de demostración son públicos y cada reporte sale de funciones que cualquiera puede leer (ver [Valores UNESCO](#valores-unesco)).

---

## Herramientas

* Python 3.12, Pandas para calcular todos los números.
* Matplotlib para las gráficas en PNG de `services/` y `analytics/` (dibujadas sin `pyplot`, que no es seguro en un servidor web). La interfaz muestra barras y tendencias con widgets propios de Flet (`views/graficas_view.py`).
* Flet (+ flet-web) para la interfaz web (`main.py` y `views/`).
* SQLAlchemy y SQLite para los modelos y la base local (`data/gummy_erp.db`).
* bcrypt para guardar las contraseñas como hash.
* Fuente de los datos de demostración: dataset público de Olist (Kaggle).

| Tecnología | Versión | Uso en el proyecto |
|:---|:---:|:---|
| Python | 3.12 | Lenguaje principal |
| Flet (+ flet-web) | 1.1.3 | Interfaz web (vistas) |
| SQLAlchemy | 2.1.9 | Modelos y conexión a la base de datos |
| SQLite | Incluido en Python | Base de datos local |
| Pandas | 3.1.1 | Análisis de datos (agrupaciones, totales, rankings) |
| Matplotlib | 3.11.2 | Gráficas del dashboard y de los reportes |
| bcrypt | 5.0.0 | Hash seguro de contraseñas |

---

## Resultado

Una aplicación web con una pantalla de login y siete módulos:

| Módulo | Qué hace |
|:---|:---|
| **Login** | Fondo `imagen-login.png`, formulario con el logo, validación de campos y mensajes de error. Se entra con usuario o con correo. |
| **Dashboard** | Cuatro tarjetas (ventas registradas, productos, productos con bajo stock e ingresos acumulados) y gráficas con selector de período: mes, trimestre o año. Si no hay datos muestra ceros y un aviso. |
| **Productos** | Registrar, consultar (con búsqueda), editar y eliminar. Campos: nombre, categoría, precio, cantidad disponible y stock mínimo. No se puede eliminar un producto que aparece en ventas. |
| **Inventario** | Existencias, productos con bajo stock, historial de movimientos y registro de entradas y salidas. Cada cambio de stock queda registrado como movimiento. |
| **Ventas** | Seleccionar cliente (opcional), agregar varios productos con su cantidad, ver subtotales y total, y registrar. La venta descuenta el inventario automáticamente y valida que haya stock suficiente. Historial con detalle de cada venta. |
| **Clientes** | Registrar, consultar (con búsqueda), editar y eliminar. No se puede eliminar un cliente que tiene ventas. |
| **Reportes** (solo administrador) | Resumen de ventas (ventas, ingresos, ticket promedio, unidades) con el rango de fechas de los datos, ingresos por período (selector de mes, trimestre o año), top 10 de productos por unidades, mayor y menor rotación, productos que necesitan reposición con la cantidad sugerida y resumen de movimientos de inventario. |

Lo que muestran los datos de demostración (calculados con las mismas tablas de la aplicación):

* **El ranking cambia según lo que se mida.** Por unidades lideran "Accesorios de cómputo 06" y "Automotriz 01" (20 cada uno); por ingresos lidera "Telefonía fija 01" (16 128, con solo 8 unidades), seguido de "Bebidas 01" (3 420).
* **Una categoría domina.** Telefonía fija aporta el 30,3 % de los ingresos, accesorios de cómputo el 14,3 % y muebles de oficina el 10,8 %. En total hay 17 categorías.
* **Los ingresos están muy concentrados en el tiempo.** Septiembre de 2017 (33,5 %), noviembre de 2017 (13,0 %) y abril de 2018 (10,6 %) suman más de la mitad de las ventas de 15 meses con actividad. 2017 tiene 18 ventas por 34 382 y 2018 otras 18 por 18 766.
* **El promedio engaña un poco.** Ticket promedio de 1 476, mediana de 923 y una venta máxima de 16 128.
* **El inventario pide atención.** 17 productos están en o bajo el stock mínimo y 3 en cero; el reporte sugiere cuánto pedir (mínimo × 2 − stock actual). Los 71 productos tienen al menos una venta, y el historial tiene 71 entradas (1 252 unidades) y 73 salidas (407 unidades).
* **Los clientes están concentrados en pocas ciudades.** São Paulo (9 clientes) y Río de Janeiro (4) encabezan la lista; las 36 ventas tienen cliente asignado.

Estas cifras describen la muestra de demostración, no un negocio real, y un ranking o una correlación no prueban una causa.

> Los datos de demostración vienen de pedidos reales de 2017 y 2018 (Olist). Las ventas que se registren ahora aparecerán con la fecha actual.

---

## Límites

* Es un proyecto académico: la base es SQLite local, pensada para un solo negocio y pocos usuarios a la vez, no para producción.
* Los datos de demostración son una muestra pequeña (36 ventas), así que los rankings y las tendencias sirven para ilustrar, no para sacar conclusiones de negocio.
* El stock de cada producto es la suma de sus entradas menos sus salidas; si alguien edita la base fuera de la aplicación, ese control se pierde.
* Las contraseñas de prueba están en este README solo para la demostración y deben cambiarse en cualquier uso real.
* Una sola venta (16 128) pesa el 30 % de los ingresos de la muestra: promedios y rankings se distorsionan, y por eso mostramos también la mediana y comparamos por unidades y por ingresos.
* El paquete `analytics/` (tendencias, media móvil, año contra año, ABC, cobertura de inventario) está programado y documentado, pero **todavía no está conectado a las pantallas**; hoy las pantallas usan `services/analisis_service.py`.
* `models/vendedor_model.py` y `controllers/vendedor_controller.py` están vacíos: "vendedor" es hoy un rol de usuario, no una tabla.
* El análisis es descriptivo: una tendencia o un ranking no prueba una causa.

---

## Estado

1. Modelos y base de datos (6 tablas) con carga inicial desde CSV (listo).
2. Login con roles administrador y vendedor, y contraseñas con bcrypt (listo).
3. CRUD de productos y clientes, con reglas de integridad (listo).
4. Inventario con entradas, salidas e historial de movimientos (listo).
5. Ventas con descuento automático de stock y transacción única (listo).
6. Dashboard y reportes con Pandas, con selector de período (listo).
7. Paquete de análisis `analytics/` con series de tiempo, productos, clientes y patrones de compra (programado; falta conectarlo a las pantallas).
8. Pruebas automáticas, exportación de reportes (CSV o PDF) y presentación final (pendiente).

---

## Cómo ejecutarlo

**Requisitos:** Python 3.12.

```bash
# 1. Crear y activar el entorno virtual
python -m venv venv
venv\Scripts\Activate.ps1          # Windows (PowerShell)
# source venv/bin/activate         # Linux / macOS

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Ejecutar
python main.py
```

La aplicación se abre en el navegador en **http://localhost:8550**.

En la primera ejecución, `main.py`:

1. Crea `data/gummy_erp.db` y sus tablas si no existen (`init_db()`).
2. Crea los dos usuarios de prueba si no hay usuarios.
3. Si la base no tiene productos ni ventas, carga datos de demostración desde `data/raw/*.csv`.

La base `data/gummy_erp.db` viene incluida con los datos cargados del proyecto, y nunca se borra ni se sobrescribe una base existente. Para empezar de cero, cierra la app y borra `data/gummy_erp.db`: se volverá a crear con los datos de demostración.

---

## Credenciales de prueba

| Rol | Usuario | Correo | Contraseña |
|:---|:---|:---|:---|
| Administrador | `admin` | `admin@gummy.com` | `admin123` |
| Vendedor | `vendedor` | `vendedor@gummy.com` | `vendedor123` |

Las contraseñas se guardan como hash **bcrypt** (`controllers/auth_controller.py`).

| Permiso | Administrador | Vendedor |
|:---|:---:|:---:|
| Dashboard | Sí | Sí |
| Productos: consultar | Sí | Sí |
| Productos: registrar, editar y eliminar | Sí | No |
| Inventario: consultar existencias y movimientos | Sí | Sí |
| Inventario: registrar entradas y salidas | Sí | No |
| Ventas: registrar y consultar | Sí | Sí |
| Clientes: registrar, consultar y editar | Sí | Sí |
| Clientes: eliminar | Sí | No |
| Reportes | Sí | No |

---

## Arquitectura

El proyecto sigue el patrón **MVC** con una capa extra de servicios y análisis:

| Capa | Carpeta | Responsabilidad |
|:---|:---|:---|
| **Model** | `models/` | Clases SQLAlchemy (tablas) y conexión a SQLite |
| **View** | `views/` | Pantallas Flet. No acceden a la base de datos |
| **Controller** | `controllers/` | Validan datos, aplican las reglas del negocio y usan los modelos |
| **Service** | `services/` | Análisis con Pandas, gráficas con Matplotlib y carga inicial de datos |
| **Analytics** | `analytics/` | Análisis de series de tiempo, productos, clientes y patrones de compra, y sus gráficas (solo lectura; aún no conectado a las vistas) |

```mermaid
flowchart LR
    subgraph V["View - views/"]
        LV["login_view"]
        DV["dashboard_view"]
        OV["productos, inventario,<br/>ventas, clientes, reportes"]
    end
    subgraph C["Controller - controllers/"]
        AC["auth_controller"]
        DC["dashboard / reporte"]
        OC["producto, inventario,<br/>venta, cliente"]
    end
    subgraph S["Service - services/"]
        AS["analisis_service<br/>(Pandas + Matplotlib)"]
    end
    subgraph M["Model - models/"]
        MM["Usuario, Producto, Cliente,<br/>Venta, DetalleVenta,<br/>MovimientoInventario"]
    end
    DB[("data/gummy_erp.db")]
    LV --> AC
    DV --> DC
    OV --> OC
    DC --> AS
    AC --> MM
    OC --> MM
    AS --> DB
    MM --> DB
```

### Flujo de una venta

```mermaid
flowchart TD
    A["ventas_view: el usuario agrega productos y pulsa Registrar"] --> B["venta_controller.registrar_venta()"]
    B --> C{"¿Hay stock suficiente<br/>de cada producto?"}
    C -- "No" --> D["Mensaje de error, no se guarda nada"]
    C -- "Sí" --> E["Se crea Venta + un DetalleVenta por producto"]
    E --> F["Se descuenta Producto.stock"]
    F --> G["Se registra un MovimientoInventario de salida"]
    G --> H["commit(): todo se guarda en una sola transacción"]
```

---

## Estructura

```text
ERP-GUMMY/
├── main.py                  Punto de entrada y menú lateral
├── requirements.txt
├── README.md
├── Banner.png
├── assets/                  Logo, fondo del login, fuentes y diagrama de Olist
├── analytics/               Análisis y gráficas (ver analytics/README.md)
│   ├── datos.py             Lectura de la base a DataFrames
│   ├── series_tiempo.py     Tendencia, media móvil, año contra año
│   ├── productos.py         Productos e inventario
│   ├── clientes.py          Clientes, ubicación y vendedores
│   ├── patrones.py          Cuándo y cuánto se compra
│   ├── graficas.py          Gráficas Matplotlib (bytes PNG)
│   └── estilo.py            Colores y formato
├── controllers/             Reglas del negocio
│   ├── auth_controller.py       Login y hash bcrypt
│   ├── cliente_controller.py    CRUD de clientes
│   ├── dashboard_controller.py  Indicadores y gráficas del dashboard
│   ├── inventario_controller.py Existencias, entradas, salidas y movimientos
│   ├── producto_controller.py   CRUD de productos
│   ├── reporte_controller.py    Datos de la pantalla de reportes
│   ├── vendedor_controller.py   (vacío, reservado)
│   └── venta_controller.py      Registro y consulta de ventas
├── data/
│   ├── raw/                 CSV de demostración (ver data/raw/README.md)
│   └── gummy_erp.db         Base SQLite con los datos cargados (se versiona)
├── models/                  Tablas SQLAlchemy (ver models/README.md; vendedor_model.py vacío)
├── services/
│   ├── analisis_service.py  Análisis con Pandas y gráficas con Matplotlib
│   └── carga_inicial.py     Usuarios de prueba y datos de demostración
└── views/                   Pantallas Flet
    ├── componentes.py       Colores, tarjetas, tablas y diálogos comunes
    ├── graficas_view.py     Gráficas de barras y tendencia
    └── login, dashboard, productos, inventario, ventas, clientes y reportes
```

---

## Base de datos

Seis tablas, creadas automáticamente por `init_db()`:

```mermaid
erDiagram
    USUARIO ||--o{ VENTA : registra
    CLIENTE ||--o{ VENTA : compra
    VENTA ||--|{ DETALLE_VENTA : contiene
    PRODUCTO ||--o{ DETALLE_VENTA : "se vende en"
    PRODUCTO ||--o{ MOVIMIENTO_INVENTARIO : tiene
    VENTA ||--o{ MOVIMIENTO_INVENTARIO : genera

    USUARIO {
        int id
        string nombre
        string usuario
        string correo
        string password_hash
        string rol
    }
    PRODUCTO {
        int id
        string nombre
        string categoria
        float precio
        int stock
        int stock_minimo
    }
    CLIENTE {
        int id
        string nombre
        string telefono
        string correo
        string ciudad
        string estado
    }
    VENTA {
        int id
        datetime fecha
        int cliente_id
        int usuario_id
        float total
    }
    DETALLE_VENTA {
        int id
        int venta_id
        int producto_id
        int cantidad
        float precio_unitario
        float subtotal
    }
    MOVIMIENTO_INVENTARIO {
        int id
        int producto_id
        string tipo
        int cantidad
        datetime fecha
        string motivo
        int venta_id
    }
```

* `DetalleVenta` guarda el precio del momento de la venta, aunque el precio del producto cambie después.
* `MovimientoInventario.tipo` es `entrada` o `salida`. El stock de cada producto es igual a la suma de sus entradas menos sus salidas.

---

## Análisis de datos

Las funciones principales están en `services/analisis_service.py`. Cada una lee las tablas con `pd.read_sql()` y devuelve un resultado sencillo. El paquete `analytics/` amplía el análisis con comparaciones en líneas de tiempo.

| Función | Resultado | Operación de Pandas |
|:---|:---|:---|
| `indicadores()` | Tarjetas del dashboard | `nunique`, `sum`, filtro por condición |
| `resumen_ventas()` | Ventas, ingresos, ticket promedio, unidades | `groupby("venta_id").sum()`, `mean` |
| `productos_mas_vendidos()` | Ranking por unidades | `groupby().agg()`, `sort_values`, `head` |
| `ventas_por_categoria()` | Ingresos por categoría | `groupby("categoria").sum()` |
| `ingresos_por_periodo()` | Ingresos por día, semana, mes o año | `dt.to_period()` + `groupby` |
| `rotacion_productos()` | Productos con mayor y menor rotación | `map` de unidades vendidas (incluye los que no se venden) |
| `productos_para_reponer()` | Productos en o bajo el stock mínimo y cantidad sugerida | filtro + `clip` (sugerido = mínimo × 2 − stock) |
| `resumen_movimientos()` | Entradas y salidas totales | `groupby("tipo").agg()` |

Las gráficas en PNG se dibujan con `matplotlib.figure.Figure` y se guardan en memoria (`services/analisis_service.py` y `analytics/graficas.py`). La interfaz actual muestra los mismos datos con barras y tendencias de Flet (`views/graficas_view.py`). Ninguna función de análisis modifica la base de datos.

---

## Fuentes de datos

Los datos de demostración son públicos y anonimizados. El origen, los filtros aplicados y los cambios hechos a cada archivo están en `data/raw/README.md`.

* Pedidos, clientes, productos y vendedores: **Brazilian E-Commerce Public Dataset by Olist** (Kaggle): https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
* Se usó una muestra de 71 productos, 36 clientes y 36 ventas de 2017 y 2018.

---

## Valores UNESCO

Tomamos como guía la Recomendación sobre la Ética de la Inteligencia Artificial de la UNESCO (2021). GUMMY ERP no usa un modelo de IA, pero maneja datos de personas y ayuda a tomar decisiones, así que aplicamos los mismos principios:

* **Diversidad e inclusión:** el ranking no depende de un solo criterio; comparamos por unidades y por ingresos para que un producto pequeño pero constante no quede invisible detrás de una sola venta grande. La interfaz está en español y los clientes vienen de varias ciudades.
* **Transparencia:** cada cifra sale de funciones de Pandas que se pueden leer (`services/analisis_service.py`, `analytics/`), y los datos de demostración tienen origen, filtros y cambios documentados en `data/raw/README.md`.
* **Supervisión humana:** el sistema solo sugiere (por ejemplo, cuánto reponer); la persona decide. Registrar o editar depende del rol, y borrar productos o clientes con historial está bloqueado.
* **Privacidad y seguridad:** los datos de demostración son públicos y anonimizados, las contraseñas se guardan con hash bcrypt y los permisos están separados por rol.
* **Rendición de cuentas:** cada venta y cada cambio de stock quedan registrados como movimientos, así que siempre se puede reconstruir qué pasó.

---

## Recursos gráficos

| Recurso | Ruta | Uso |
|:---|:---|:---|
| Logotipo oficial | [`assets/Logo.png`](assets/Logo.png) | Login, menú lateral y cabecera de este README |
| Fondo del login | [`assets/imagen-login.png`](assets/imagen-login.png) | Fondo de la pantalla de inicio de sesión |
| Banner | [`Banner.png`](Banner.png) | Banner promocional del proyecto |

Los colores de la interfaz (naranja `#FF6B00`, rojo `#D72638`, morado `#7137C8` y dorado `#F2A900`) salen del logo y están definidos en `views/componentes.py` y `services/analisis_service.py`.

<p align="center">
  <img src="Banner.png" alt="Banner de GUMMY ERP" width="100%">
</p>

---

<p align="center">
  <strong>GUMMY ERP</strong> · Equipo Jojo Sevilla · 2026<br>
  <sub>Proyecto académico</sub>
</p>
