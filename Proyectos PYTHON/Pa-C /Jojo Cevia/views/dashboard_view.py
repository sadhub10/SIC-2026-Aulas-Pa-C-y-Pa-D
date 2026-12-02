"""Resumen comercial con controles de gráficos nativos de Flet."""
import flet as ft

from controllers.dashboard_controller import obtener_indicadores
from services import analisis_service as analisis
from views.componentes import (
    BORDE,
    DORADO,
    AZUL,
    NARANJA,
    ROJO,
    SUPERFICIE,
    TAMANO_CUERPO,
    TAMANO_ETIQUETA,
    TAMANO_TITULO_VISTA,
    TEXTO_SUAVE,
    moneda,
    panel,
    tarjeta_indicador,
)
from views.graficas_view import barras, tendencia, unidades


def construir_dashboard_view(page: ft.Page, usuario: dict) -> ft.Control:
    datos = obtener_indicadores()
    indicadores = [
        tarjeta_indicador(
            "Ventas registradas",
            f"{datos['total_ventas']:,}",
            ft.Icons.RECEIPT_LONG,
            NARANJA,
        ),
        tarjeta_indicador(
            "Productos en catálogo",
            f"{datos['productos']:,}",
            ft.Icons.INVENTORY_2,
            AZUL,
        ),
        tarjeta_indicador(
            "Productos con bajo stock",
            f"{datos['bajo_stock']:,}",
            ft.Icons.WARNING_AMBER,
            ROJO,
        ),
        tarjeta_indicador(
            "Ingresos acumulados",
            moneda(datos["ingresos"]),
            ft.Icons.PAYMENTS,
            DORADO,
        ),
    ]
    tarjetas = ft.ResponsiveRow(
        controls=[ft.Container(content=tarjeta, col={"xs": 12, "sm": 6, "lg": 3}) for tarjeta in indicadores],
        spacing=16,
        run_spacing=16,
    )

    grafica = ft.Container()
    selector = ft.SegmentedButton(
        selected=["Mes"],
        segments=[
            ft.Segment(value=periodo, label=ft.Text(periodo, size=TAMANO_ETIQUETA, weight=ft.FontWeight.W_600))
            for periodo in ("Mes", "Trimestre", "Año")
        ],
        show_selected_icon=False,
        padding=4,
        style=ft.ButtonStyle(
            bgcolor={ft.ControlState.SELECTED: NARANJA, ft.ControlState.DEFAULT: SUPERFICIE},
            color={ft.ControlState.SELECTED: ft.Colors.WHITE, ft.ControlState.DEFAULT: TEXTO_SUAVE},
            side=ft.BorderSide(1, BORDE),
            shape=ft.RoundedRectangleBorder(radius=9),
        ),
    )

    def actualizar(e=None):
        periodo = next(iter(selector.selected), "Mes")
        grafica.content = tendencia(
            analisis.ingresos_por_periodo(periodo).to_dict("records"), page
        )
        if e is not None:
            page.update()

    selector.on_change = actualizar
    actualizar()

    paneles_secundarios = ft.ResponsiveRow(
        controls=[
            ft.Container(
                content=panel(
                    barras(
                        analisis.ventas_por_categoria().to_dict("records"),
                        "categoria",
                        "ingresos",
                    ),
                    "Ingresos por categoría",
                ),
                col={"xs": 12, "lg": 6},
            ),
            ft.Container(
                content=panel(
                    barras(
                        analisis.productos_mas_vendidos(8).to_dict("records"),
                        "producto",
                        "unidades",
                        unidades,
                        [NARANJA],
                    ),
                    "Productos más vendidos",
                ),
                col={"xs": 12, "lg": 6},
            ),
        ],
        spacing=18,
        run_spacing=18,
    )

    return ft.Column(
        controls=[
            ft.Column(
                [
                    ft.Text("Dashboard", size=TAMANO_TITULO_VISTA, weight=ft.FontWeight.BOLD),
                    ft.Text(
                        f"Hola, {usuario['nombre']} · Resumen comercial",
                        size=TAMANO_CUERPO,
                        color=TEXTO_SUAVE,
                    ),
                ],
                spacing=2,
            ),
            tarjetas,
            panel(
                ft.Column(
                    [
                        ft.ResponsiveRow(
                            controls=[
                                ft.Container(
                                    ft.Text("Agrupar por", size=TAMANO_CUERPO, color=TEXTO_SUAVE),
                                    col={"xs": 12, "md": 3},
                                ),
                                ft.Container(
                                    selector,
                                    col={"xs": 12, "md": 9},
                                    alignment=ft.Alignment.CENTER_RIGHT,
                                ),
                            ],
                            spacing=12,
                            run_spacing=8,
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        grafica,
                    ],
                    spacing=16,
                ),
                "Evolución de ingresos",
            ),
            paneles_secundarios,
        ],
        spacing=20,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )
