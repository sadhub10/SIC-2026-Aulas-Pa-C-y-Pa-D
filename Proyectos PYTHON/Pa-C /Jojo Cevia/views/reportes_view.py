"""Reportes: resumen de ventas, ingresos por periodo, productos mas vendidos,
rotacion, reposicion y resumen de movimientos (analisis con Pandas)."""
import flet as ft

from controllers import reporte_controller as controlador
from views.componentes import (AZUL, BORDE, DORADO, NARANJA, SUPERFICIE,
                               TAMANO_ETIQUETA, TAMANO_TITULO_SECCION, TEXTO_SUAVE, VERDE)
from views.componentes import (encabezado, fecha_texto, moneda, panel, tabla,
                               tarjeta_indicador)


from views.graficas_view import barras, tendencia, unidades

def construir_reportes_view(page: ft.Page, usuario: dict) -> ft.Control:
    resumen = controlador.resumen_ventas()

    indicadores = [
        tarjeta_indicador("Ventas", f"{resumen['ventas']:,}", ft.Icons.RECEIPT_LONG, NARANJA),
        tarjeta_indicador("Ingresos", moneda(resumen["ingresos"]), ft.Icons.PAYMENTS, DORADO),
        tarjeta_indicador("Ticket promedio", moneda(resumen["ticket_promedio"]), ft.Icons.SHOPPING_BAG, AZUL),
        tarjeta_indicador("Unidades vendidas", f"{resumen['unidades']:,}", ft.Icons.INVENTORY, VERDE),
    ]
    tarjetas = ft.ResponsiveRow(
        controls=[
            ft.Container(content=tarjeta, col={"xs": 12, "sm": 6, "lg": 3})
            for tarjeta in indicadores
        ],
        spacing=16,
        run_spacing=16,
    )
    rango = (f"Datos del {fecha_texto(resumen['primera'])[:10]} al {fecha_texto(resumen['ultima'])[:10]}"
             if resumen["primera"] is not None else "Todavía no hay ventas registradas.")

    # ---------- Ingresos por periodo (con selector) ----------
    grafica_periodo = ft.Container()
    tabla_periodo = ft.Column(height=320, scroll=ft.ScrollMode.AUTO, horizontal_alignment=ft.CrossAxisAlignment.STRETCH)
    selector = ft.SegmentedButton(
        selected=["Mes"],
        segments=[ft.Segment(value=p, label=ft.Text(p, size=TAMANO_ETIQUETA, weight=ft.FontWeight.W_600))
                  for p in controlador.PERIODOS],
        show_selected_icon=False,
        padding=4,
        style=ft.ButtonStyle(
            bgcolor={ft.ControlState.SELECTED: NARANJA, ft.ControlState.DEFAULT: SUPERFICIE},
            color={ft.ControlState.SELECTED: ft.Colors.WHITE, ft.ControlState.DEFAULT: TEXTO_SUAVE},
            side=ft.BorderSide(1, BORDE),
            shape=ft.RoundedRectangleBorder(radius=9),
        ),
    )

    def cambiar_periodo(e=None):
        periodo = list(selector.selected)[0] if selector.selected else "Mes"
        grafica_periodo.content = tendencia(controlador.ingresos_por_periodo(periodo), page)
        filas = [[f["periodo"], f["ventas"], f["unidades"], moneda(f["ingresos"])]
                 for f in reversed(controlador.ingresos_por_periodo(periodo))]
        tabla_periodo.controls = [tabla(["Periodo", "Ventas", "Unidades", "Ingresos"], filas, numericas=(1, 2, 3))]
        if e is not None:
            page.update()

    selector.on_change = cambiar_periodo

    # ---------- Tablas de analisis ----------
    top = [[i + 1, f["producto"], f["unidades"], moneda(f["ingresos"])]
           for i, f in enumerate(controlador.productos_mas_vendidos(10))]
    mayor, menor = controlador.rotacion_productos(5)
    reponer = [[f["producto"], f["stock"], f["stock_minimo"], f["sugerido"]]
               for f in controlador.productos_para_reponer()]
    movimientos = [[f["tipo"].capitalize(), f["movimientos"], f["unidades"]]
                   for f in controlador.resumen_movimientos()]

    def tabla_rotacion(datos):
        return tabla(["Producto", "Vendidas", "Stock"], [[f["producto"], f["unidades"], f["stock"]] for f in datos],
                     numericas=(1, 2))

    vista = ft.Column(
        [
            encabezado("Reportes", rango),
            tarjetas,
            panel(ft.Column([
                ft.ResponsiveRow(
                    [
                        ft.Container(
                            ft.Text("Ingresos por período", size=TAMANO_TITULO_SECCION, weight=ft.FontWeight.W_600),
                            col={"xs": 12, "md": 4},
                        ),
                        ft.Container(selector, col={"xs": 12, "md": 8}),
                    ],
                    spacing=12,
                    run_spacing=8,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                grafica_periodo, tabla_periodo,
            ])),
            ft.ResponsiveRow(
                controls=[
                    ft.Container(
                        panel(
                            barras(controlador.productos_mas_vendidos(10), "producto", "unidades", unidades, [AZUL]),
                            "Productos más vendidos",
                        ),
                        col={"xs": 12, "xl": 5},
                    ),
                    ft.Container(
                        panel(
                            ft.Column(
                                [tabla(["#", "Producto", "Unidades", "Ingresos"], top, numericas=(0, 2, 3))],
                                height=480,
                                scroll=ft.ScrollMode.AUTO,
                            ),
                            "Top 10 por unidades",
                        ),
                        col={"xs": 12, "xl": 7},
                    ),
                ],
                spacing=16,
                run_spacing=16,
            ),
            ft.ResponsiveRow(
                controls=[
                    ft.Container(content=panel(tabla_rotacion(mayor), "Mayor rotación"), col={"xs": 12, "lg": 6}),
                    ft.Container(content=panel(tabla_rotacion(menor), "Menor rotación"), col={"xs": 12, "lg": 6}),
                ],
                spacing=16,
                run_spacing=16,
            ),
            ft.ResponsiveRow(
                controls=[
                    ft.Container(
                        content=panel(
                            ft.Column(
                                [tabla(["Producto", "Stock", "Mínimo", "Pedir"], reponer, numericas=(1, 2, 3),
                                       mensaje_vacio="Ningún producto necesita reposición.")],
                                height=300,
                                scroll=ft.ScrollMode.AUTO,
                            ),
                            "Productos que necesitan reposición",
                        ),
                        col={"xs": 12, "lg": 7},
                    ),
                    ft.Container(
                        content=panel(
                            tabla(["Tipo", "Movimientos", "Unidades"], movimientos, numericas=(1, 2),
                                  mensaje_vacio="Sin movimientos."),
                            "Movimientos de inventario",
                        ),
                        col={"xs": 12, "lg": 5},
                    ),
                ],
                spacing=16,
                run_spacing=16,
            ),
        ],
        spacing=22, scroll=ft.ScrollMode.AUTO, expand=True, horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )
    cambiar_periodo()
    return vista
