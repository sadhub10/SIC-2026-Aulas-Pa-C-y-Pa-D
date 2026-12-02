"""Acceso único; el rol se obtiene de SQLite tras validar las credenciales."""
import time

import flet as ft

from controllers.auth_controller import iniciar_sesion
from views.componentes import (
    AMARILLO,
    BORDE_CAMPO_LOGIN,
    BORDE_LOGIN,
    CAMPO_LOGIN,
    ERROR_LOGIN,
    FONDO_ACENTO_LOGIN,
    FONDO_BENEFICIO_LOGIN,
    FONDO_LOGIN,
    OSCURO,
    SOMBRA_LOGIN,
    SUPERFICIE,
    TAMANO_CUERPO,
    TAMANO_CUERPO_LOGIN,
    TAMANO_ETIQUETA,
    TAMANO_MARCA_LOGIN,
    TAMANO_MARCA_LOGIN_NOMBRE,
    TAMANO_BENEFICIO_LOGIN,
    TAMANO_MICRO,
    TAMANO_TITULO_LOGIN,
    TARJETA_LOGIN,
    TEXTO_SUAVE_LOGIN,
    TIPOGRAFIA_FAMILIA,
    TIPOGRAFIA_TEMA,
)


# sustituye este archivo en assets/ para personalizar el fondo del login
LOGIN_BACKGROUND = "imagen-login-copy.png"
BLANCO = SUPERFICIE
def construir_login_view(page: ft.Page, al_iniciar_sesion) -> ft.Control:
    """Construye el inicio de sesion de administrador y vendedor."""
    estado = {"fallos": 0, "bloqueado_hasta": 0.0, "ocupado": False}

    estilo_campo = dict(
        height=56,
        border_radius=10,
        filled=True,
        bgcolor=CAMPO_LOGIN,
        border_color=BORDE_CAMPO_LOGIN,
        focused_border_color=AMARILLO,
        color=BLANCO,
        label_style=ft.TextStyle(color=TEXTO_SUAVE_LOGIN),
        cursor_color=AMARILLO,
        text_size=TAMANO_CUERPO_LOGIN,
        content_padding=ft.Padding.symmetric(horizontal=14, vertical=12),
    )
    campo_usuario = ft.TextField(
        label="Usuario o correo electrónico",
        prefix_icon=ft.Icon(ft.Icons.PERSON_OUTLINE, color=TEXTO_SUAVE_LOGIN),
        autofocus=True,
        **estilo_campo,
    )
    campo_password = ft.TextField(
        label="Contraseña",
        prefix_icon=ft.Icon(ft.Icons.LOCK_OUTLINE, color=TEXTO_SUAVE_LOGIN),
        password=True,
        can_reveal_password=True,
        **estilo_campo,
    )
    mensaje = ft.Text("", size=TAMANO_CUERPO, color=ERROR_LOGIN)
    titulo_formulario = ft.Text("Inicia sesión", size=TAMANO_TITULO_LOGIN, weight=ft.FontWeight.BOLD, color=BLANCO)
    descripcion_formulario = ft.Text(
        "Ingresa tus credenciales para acceder a tu espacio de trabajo.", size=TAMANO_CUERPO_LOGIN, color=TEXTO_SUAVE_LOGIN
    )

    def estilo_boton(color):
        return ft.ButtonStyle(
            bgcolor=color,
            color=FONDO_LOGIN,
            shape=ft.RoundedRectangleBorder(radius=10),
        )

    boton_ingreso = ft.FilledButton(
        "Iniciar sesión",
        icon=ft.Icons.LOGIN,
        height=48,
        width=float("inf"),
        style=estilo_boton(AMARILLO),
    )

    def limpiar_error(e):
        if mensaje.value:
            mensaje.value = ""
            page.update()

    def ingresar(e):
        if estado["ocupado"]:
            return

        tiempo_restante = int(estado["bloqueado_hasta"] - time.monotonic() + 0.999)
        if tiempo_restante > 0:
            mensaje.value = f"Demasiados intentos. Intenta de nuevo en {tiempo_restante} s."
            page.update()
            return

        identificador = (campo_usuario.value or "").strip()
        password = campo_password.value or ""
        if not identificador:
            mensaje.value = "Escribe tu usuario o correo electrónico."
            page.update()
            return
        if not password:
            mensaje.value = "Escribe tu contraseña."
            page.update()
            return

        estado["ocupado"] = True
        boton_ingreso.disabled = True
        try:
            # el perfil tambien se comprueba contra el rol real de la base SQLite
            usuario, error = iniciar_sesion(identificador, password)
            if error:
                estado["fallos"] += 1
                campo_password.value = ""
                if estado["fallos"] >= 5:
                    estado["bloqueado_hasta"] = time.monotonic() + 30
                    estado["fallos"] = 0
                    mensaje.value = "Demasiados intentos. Acceso pausado por 30 segundos."
                else:
                    mensaje.value = error
                return
            estado["fallos"] = 0
            estado["bloqueado_hasta"] = 0
            campo_password.value = ""
            al_iniciar_sesion(usuario)
        except Exception:
            # la interfaz no expone trazas SQL ni datos internos a los usuarios
            mensaje.value = "No se pudo iniciar sesión. Intenta nuevamente."
            campo_password.value = ""
        finally:
            estado["ocupado"] = False
            boton_ingreso.disabled = False
            page.update()

    campo_usuario.on_change = limpiar_error
    campo_password.on_change = limpiar_error
    campo_usuario.on_submit = ingresar
    campo_password.on_submit = ingresar
    boton_ingreso.on_click = ingresar

    formulario = ft.Container(
        width=460,
        padding=32,
        border_radius=20,
        bgcolor=TARJETA_LOGIN,
        border=ft.Border.all(1, BORDE_LOGIN),
        shadow=ft.BoxShadow(blur_radius=35, color=SOMBRA_LOGIN),
        theme=ft.Theme(
            color_scheme_seed=AMARILLO,
            font_family=TIPOGRAFIA_FAMILIA,
            text_theme=TIPOGRAFIA_TEMA,
        ),
        theme_mode=ft.ThemeMode.LIGHT,
        content=ft.Column(
            [
                ft.Row(
                    [
                        ft.Container(
                            content=ft.Icon(ft.Icons.LOCK_OUTLINE, color=AMARILLO, size=20),
                            bgcolor=FONDO_ACENTO_LOGIN, border_radius=11, padding=10,
                        ),
                        ft.Column(
                            [ft.Text("ACCESO SEGURO", size=TAMANO_ETIQUETA, color=AMARILLO, weight=ft.FontWeight.BOLD),
                             ft.Text("GUMMY ERP", size=TAMANO_MARCA_LOGIN_NOMBRE, color=BLANCO, weight=ft.FontWeight.BOLD)],
                            spacing=1,
                        ),
                    ],
                    spacing=12,
                ),
                ft.Container(height=2),
                titulo_formulario,
                descripcion_formulario,
                campo_usuario,
                campo_password,
                mensaje,
                boton_ingreso,
                ft.Row(
                    [ft.Icon(ft.Icons.INFO_OUTLINE, size=TAMANO_MICRO + 3, color=TEXTO_SUAVE_LOGIN),
                     ft.Text("Tus permisos se asignan automáticamente según tu cuenta.",
                             size=TAMANO_CUERPO, color=TEXTO_SUAVE_LOGIN, expand=True)],
                    spacing=8,
                ),
            ],
            spacing=14,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            tight=True,
        ),
    )

    def beneficio(icono, titulo, descripcion):
        return ft.Row([
            ft.Container(
                content=ft.Icon(icono, color=AMARILLO, size=20),
                bgcolor=FONDO_BENEFICIO_LOGIN, padding=12, border_radius=12,
            ),
            ft.Column([
                ft.Text(titulo, size=TAMANO_BENEFICIO_LOGIN, color=BLANCO, weight=ft.FontWeight.W_600),
                ft.Text(descripcion, size=TAMANO_CUERPO_LOGIN, color=TEXTO_SUAVE_LOGIN),
            ], spacing=2, expand=True),
        ], spacing=14)

    lateral = ft.Container(
        col={"xs": 12, "xl": 7},
        padding=ft.Padding.symmetric(horizontal=48, vertical=36),
        alignment=ft.Alignment.CENTER_LEFT,
        content=ft.Column(
            [
                ft.Image(src="Logo.png", width=180, height=150, fit=ft.BoxFit.CONTAIN),
                ft.Text("Tu negocio, bajo control.", size=TAMANO_MARCA_LOGIN, weight=ft.FontWeight.BOLD, color=BLANCO),
                ft.Container(
                    content=ft.Text(
                        "Una plataforma sencilla para administrar tu operación comercial, "
                        "hacer seguimiento a tus ventas y tomar mejores decisiones.",
                        size=TAMANO_CUERPO_LOGIN + 2,
                        color=TEXTO_SUAVE_LOGIN,
                    ),
                    width=620,
                ),
                ft.Container(height=10),
                beneficio(ft.Icons.SPACE_DASHBOARD_OUTLINED, "Información en un solo lugar",
                          "Consulta el estado de tu negocio."),
                beneficio(ft.Icons.PEOPLE_OUTLINE, "Roles diferenciados",
                          "Cada colaborador ve las funciones de su perfil."),
                beneficio(ft.Icons.INSIGHTS_OUTLINED, "Decisiones con datos",
                          "Revisa ventas, productos y tendencias."),
            ],
            spacing=16,
            horizontal_alignment=ft.CrossAxisAlignment.START,
        ),
    )

    derecha = ft.Container(
        col={"xs": 12, "xl": 5},
        alignment=ft.Alignment.CENTER,
        padding=ft.Padding.symmetric(horizontal=24, vertical=28),
        content=formulario,
    )

    contenido = ft.ResponsiveRow(
        controls=[lateral, derecha],
        columns=12,
        spacing=24,
        run_spacing=20,
        alignment=ft.MainAxisAlignment.CENTER,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    return ft.Stack(
        controls=[
            ft.Image(
                src=LOGIN_BACKGROUND,
                fit=ft.BoxFit.COVER,
                opacity=0.62,
                expand=True,
                width=float("inf"),
                height=float("inf"),
            ),
            ft.Container(
                expand=True,
                bgcolor=ft.Colors.with_opacity(0.58, OSCURO),
            ),
            ft.Container(
                content=contenido,
                padding=ft.Padding.symmetric(horizontal=28, vertical=24),
                expand=True,
            ),
        ],
        expand=True,
    )
