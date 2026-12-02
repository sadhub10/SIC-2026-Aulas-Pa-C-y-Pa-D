"""Componentes visuales reutilizados por todas las vistas (colores, tarjetas, tablas, dialogos)."""
import flet as ft

TIPOGRAFIA_FAMILIA = "Inter"
TAMANO_TITULO_VISTA = 30
TAMANO_TITULO_SECCION = 18
TAMANO_TITULO_SECUNDARIO = 16
TAMANO_CUERPO = 14
TAMANO_ETIQUETA = 13
TAMANO_AUXILIAR = 12
TAMANO_MICRO = 11
TAMANO_INDICADOR = 26
TAMANO_TOTAL_VENTA = 34
TAMANO_TITULO_LOGIN = 32
TAMANO_MARCA_LOGIN = 40
TAMANO_MARCA_LOGIN_NOMBRE = 20
TAMANO_BENEFICIO_LOGIN = 19
TAMANO_CUERPO_LOGIN = 16
TAMANO_NAVEGACION = 16

TIPOGRAFIA_TEMA = ft.TextTheme(
    display_large=ft.TextStyle(size=34, weight=ft.FontWeight.BOLD),
    display_medium=ft.TextStyle(size=TAMANO_TITULO_VISTA, weight=ft.FontWeight.BOLD),
    headline_large=ft.TextStyle(size=28, weight=ft.FontWeight.BOLD),
    headline_medium=ft.TextStyle(size=24, weight=ft.FontWeight.BOLD),
    headline_small=ft.TextStyle(size=20, weight=ft.FontWeight.W_600),
    title_large=ft.TextStyle(size=TAMANO_TITULO_SECCION, weight=ft.FontWeight.W_600),
    title_medium=ft.TextStyle(size=TAMANO_TITULO_SECUNDARIO, weight=ft.FontWeight.W_600),
    title_small=ft.TextStyle(size=TAMANO_CUERPO, weight=ft.FontWeight.W_600),
    body_large=ft.TextStyle(size=16),
    body_medium=ft.TextStyle(size=TAMANO_CUERPO),
    body_small=ft.TextStyle(size=TAMANO_AUXILIAR),
    label_large=ft.TextStyle(size=TAMANO_CUERPO, weight=ft.FontWeight.W_600),
    label_medium=ft.TextStyle(size=TAMANO_ETIQUETA, weight=ft.FontWeight.W_600),
    label_small=ft.TextStyle(size=TAMANO_AUXILIAR, weight=ft.FontWeight.W_600),
)

# Colores de la identidad visual de GUMMY ERP (tomados del logo)
NARANJA = "#C45112"
ROJO = "#D72638"
AZUL = "#315D80"
MORADO = AZUL  # alias legado para conservar compatibilidad con vistas existentes
DORADO = "#A66B00"
AMARILLO = "#F2A900"  # acento del login, tomado de la paleta original
VERDE = "#2A9D8F"
OSCURO = "#171D27"      # fondo del menu lateral
FONDO = "#EEF1F5"       # fondo del area de trabajo
TEXTO_SUAVE = "#6B7280"
TEXTO_PRIMARIO = "#1C2533"
SUPERFICIE = "#FFFFFF"
SUPERFICIE_SUAVE = "#F7F8FA"
BORDE = "#E3E7ED"
COLOR_PISTA_GRAFICA = "#E5EAF0"
FONDO_LOGIN = "#101014"
TARJETA_LOGIN = "#1D2028"
CAMPO_LOGIN = "#262A34"
BORDE_LOGIN = "#353945"
BORDE_CAMPO_LOGIN = "#414653"
TEXTO_SUAVE_LOGIN = "#ABB3C2"
ERROR_LOGIN = "#FF9292"
SOMBRA_LOGIN = "#08090D"
FONDO_ACENTO_LOGIN = "#373125"
FONDO_BENEFICIO_LOGIN = "#292924"


def moneda(valor) -> str:
    return f"${float(valor or 0):,.2f}"


def fecha_texto(fecha) -> str:
    return fecha.strftime("%d/%m/%Y %H:%M") if fecha else "-"


def encabezado(titulo: str, subtitulo: str = "", acciones=None) -> ft.Control:
    acciones = list(acciones or [])
    controles = [
        ft.Container(
            ft.Column(
                [
                    ft.Text(titulo, size=TAMANO_TITULO_VISTA, weight=ft.FontWeight.BOLD, color=TEXTO_PRIMARIO),
                    ft.Text(subtitulo, size=TAMANO_CUERPO, color=TEXTO_SUAVE),
                ],
                spacing=2,
            ),
            col={"xs": 12, "lg": 7} if acciones else 12,
        )
    ]
    if acciones:
        controles.append(
            ft.Container(
                ft.Row(acciones, spacing=8, alignment=ft.MainAxisAlignment.END),
                col={"xs": 12, "lg": 5},
                alignment=ft.Alignment.CENTER_RIGHT,
            )
        )
    return ft.ResponsiveRow(
        controls=controles,
        spacing=16,
        run_spacing=10,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )


def panel(contenido: ft.Control, titulo: str = "", expand=None, padding=20) -> ft.Container:
    """Tarjeta blanca con titulo opcional."""
    hijos = [ft.Text(titulo, size=TAMANO_TITULO_SECCION, weight=ft.FontWeight.W_600, color=TEXTO_PRIMARIO)] if titulo else []
    hijos.append(contenido)
    return ft.Container(
        content=ft.Column(hijos, spacing=16, expand=True if expand else None,
                          horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
        bgcolor=SUPERFICIE,
        border_radius=14,
        padding=padding,
        expand=expand,
        border=ft.Border.all(1, BORDE),
        shadow=ft.BoxShadow(blur_radius=14, color=ft.Colors.with_opacity(0.04, ft.Colors.BLACK)),
    )


def tarjeta_indicador(titulo: str, valor: str, icono, color: str) -> ft.Container:
    return ft.Container(
        content=ft.Row([
            ft.Container(
                content=ft.Icon(icono, color=color, size=TAMANO_INDICADOR),
                bgcolor=ft.Colors.with_opacity(0.12, color),
                border_radius=10, padding=10,
            ),
            ft.Column([
                ft.Text(titulo, size=TAMANO_ETIQUETA, color=TEXTO_SUAVE),
                ft.Text(valor, size=TAMANO_INDICADOR, weight=ft.FontWeight.BOLD, color=TEXTO_PRIMARIO),
            ], spacing=0, expand=True),
        ], spacing=12),
        bgcolor=SUPERFICIE,
        border_radius=14,
        padding=18,
        expand=True,
        border=ft.Border.only(left=ft.BorderSide(4, color)),
        shadow=ft.BoxShadow(blur_radius=14, color=ft.Colors.with_opacity(0.04, ft.Colors.BLACK)),
    )


def tabla(columnas: list[str], filas: list[list], numericas: tuple = (), mensaje_vacio="Sin registros.",
          espacio: int = 28) -> ft.Control:
    """Crea una tabla a partir de una lista de filas (cada celda puede ser texto o un control)."""
    if not filas:
        return ft.Container(ft.Text(mensaje_vacio, color=TEXTO_SUAVE, size=TAMANO_CUERPO, italic=True), padding=20)

    # las celdas comparten el ancho disponible mediante pesos de columna
    pesos = {"ID": 1, "#": 1, "Nombre": 3, "Producto": 4, "Categoría": 3,
             "Correo": 4, "Ciudad": 2, "Fecha": 3, "Periodo": 3,
             "Motivo": 3, "Acciones": 3, "Estado": 3, "Cliente": 2,
             "Teléfono": 2, "": 1}
    def fila_visual(valores, cabecera=False, alterna=False):
        celdas = []
        for i, valor in enumerate(valores):
            texto = valor if isinstance(valor, ft.Control) else ft.Text(
                str(valor if valor not in (None, "") else "-"), size=TAMANO_CUERPO,
                weight=ft.FontWeight.W_600 if cabecera else ft.FontWeight.NORMAL,
                color=TEXTO_SUAVE if cabecera else TEXTO_PRIMARIO,
                text_align=ft.TextAlign.RIGHT if i in numericas else ft.TextAlign.LEFT)
            celdas.append(ft.Container(texto, expand=pesos.get(columnas[i], 2),
                alignment=ft.Alignment.CENTER_RIGHT if i in numericas else ft.Alignment.CENTER_LEFT))
        return ft.Container(ft.Row(celdas, spacing=14, vertical_alignment=ft.CrossAxisAlignment.CENTER),
            padding=ft.Padding.symmetric(horizontal=12, vertical=10),
            bgcolor=SUPERFICIE_SUAVE if cabecera or alterna else SUPERFICIE,
            border=ft.Border.only(bottom=ft.BorderSide(1, BORDE)))
    return ft.Column([fila_visual(columnas, True),
                      *[fila_visual(f, alterna=i % 2 == 1) for i, f in enumerate(filas)]],
                     spacing=0, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)


def etiqueta(texto: str, color: str) -> ft.Container:
    """Pequena 'pastilla' de color, por ejemplo para 'Bajo stock'."""
    return ft.Container(
        ft.Text(texto, size=TAMANO_AUXILIAR, color=color, weight=ft.FontWeight.W_600),
        bgcolor=ft.Colors.with_opacity(0.12, color),
        border_radius=20,
        padding=ft.Padding.symmetric(horizontal=9, vertical=4),
    )


def campo(etiqueta_campo: str, valor="", ancho=None, **kwargs) -> ft.TextField:
    return ft.TextField(label=etiqueta_campo, value="" if valor is None else str(valor),
                        width=ancho, border_radius=10, text_size=TAMANO_CUERPO, dense=False,
                        border_color=BORDE, focused_border_color=NARANJA, cursor_color=NARANJA,
                        color=TEXTO_PRIMARIO, label_style=ft.TextStyle(color=TEXTO_SUAVE), **kwargs)


def buscador(al_cambiar, texto="Buscar...") -> ft.TextField:
    return ft.TextField(hint_text=texto, prefix_icon=ft.Icons.SEARCH, expand=True, text_size=TAMANO_CUERPO, dense=False,
                        border_radius=10, on_change=al_cambiar, bgcolor=SUPERFICIE,
                        border_color=BORDE, focused_border_color=NARANJA, cursor_color=NARANJA)


def boton_principal(texto: str, icono, al_hacer_clic) -> ft.FilledButton:
    return ft.FilledButton(
        texto,
        icon=icono,
        height=44,
        on_click=al_hacer_clic,
        style=ft.ButtonStyle(
            bgcolor=NARANJA,
            color=ft.Colors.WHITE,
            shape=ft.RoundedRectangleBorder(radius=10),
        ),
    )


def mostrar_mensaje(page: ft.Page, texto: str, error: bool = False) -> None:
    page.show_dialog(ft.SnackBar(
        ft.Text(texto, color=ft.Colors.WHITE),
        bgcolor=ROJO if error else VERDE,
    ))


def dialogo_formulario(page: ft.Page, titulo: str, controles: list, al_guardar, ancho=540) -> None:
    """Abre un dialogo con campos. al_guardar() devuelve (ok, mensaje)."""
    error = ft.Text("", color=ROJO, size=TAMANO_ETIQUETA)
    ancho_disponible = page.width - 48 if page.width and page.width > 96 else ancho

    def guardar(e):
        ok, mensaje = al_guardar()
        if ok:
            page.pop_dialog()
            mostrar_mensaje(page, mensaje)
        else:
            error.value = mensaje
            error.update()

    page.show_dialog(ft.AlertDialog(
        modal=True,
        title=ft.Text(titulo, weight=ft.FontWeight.BOLD),
        content=ft.Container(ft.Column([*controles, error], tight=True, spacing=14,
                                       horizontal_alignment=ft.CrossAxisAlignment.STRETCH),
                              width=min(ancho, ancho_disponible)),
        actions=[
            ft.TextButton("Cancelar", on_click=lambda e: page.pop_dialog()),
            boton_principal("Guardar", ft.Icons.SAVE, guardar),
        ],
    ))


def confirmar(page: ft.Page, mensaje: str, al_confirmar) -> None:
    def si(e):
        page.pop_dialog()
        al_confirmar()

    page.show_dialog(ft.AlertDialog(
        modal=True,
        title=ft.Text("Confirmar"),
        content=ft.Text(mensaje),
        actions=[
            ft.TextButton("Cancelar", on_click=lambda e: page.pop_dialog()),
            ft.FilledButton("Sí, continuar", on_click=si,
                            style=ft.ButtonStyle(
                                bgcolor=ROJO,
                                color=ft.Colors.WHITE,
                                shape=ft.RoundedRectangleBorder(radius=10),
                            )),
        ],
    ))
