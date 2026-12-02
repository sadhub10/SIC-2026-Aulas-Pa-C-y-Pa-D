"""Gráficas con controles nativos de Flet y datos provenientes de Pandas/SQLite."""
import flet as ft

from views.componentes import (AZUL, COLOR_PISTA_GRAFICA, DORADO, NARANJA, ROJO,
                               SUPERFICIE_SUAVE, TAMANO_AUXILIAR, TAMANO_CUERPO,
                               TAMANO_ETIQUETA, TEXTO_PRIMARIO, TEXTO_SUAVE, VERDE, moneda)

COLORES = [NARANJA, AZUL, ROJO, DORADO, VERDE]


def barras(filas, etiqueta, valor, formato=moneda, colores=None):
    """Barras horizontales proporcionales con etiquetas, valores y escala común."""
    filas = list(filas)
    if not filas:
        return ft.Container(
            ft.Text("No hay datos para este período.", size=TAMANO_CUERPO, color=TEXTO_SUAVE),
            padding=20,
        )

    colores = colores or COLORES
    maximo = max(abs(float(fila[valor])) for fila in filas) or 1
    elementos = []
    for indice, fila in enumerate(filas):
        numero = float(fila[valor])
        proporcion = max(0, min(1000, round(abs(numero) / maximo * 1000)))
        color = colores[indice % len(colores)]
        segmentos = []
        if proporcion:
            segmentos.append(
                ft.Container(expand=proporcion, bgcolor=color, height=12, border_radius=6)
            )
        if proporcion < 1000:
            segmentos.append(ft.Container(expand=1000 - proporcion, height=12))

        elementos.append(
            ft.Column(
                [
                    ft.Row(
                        [
                            ft.Text(
                                str(fila[etiqueta]),
                                size=TAMANO_ETIQUETA,
                                color=TEXTO_PRIMARIO,
                                expand=True,
                                max_lines=1,
                                overflow=ft.TextOverflow.ELLIPSIS,
                            ),
                            ft.Text(
                                formato(numero),
                                size=TAMANO_ETIQUETA,
                                weight=ft.FontWeight.W_600,
                                text_align=ft.TextAlign.RIGHT,
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        spacing=12,
                    ),
                    ft.Container(
                        ft.Row(segmentos, spacing=0),
                        bgcolor=COLOR_PISTA_GRAFICA,
                        border_radius=6,
                        tooltip=f"{fila[etiqueta]}: {formato(numero)}",
                    ),
                ],
                spacing=6,
            )
        )

    return ft.Column(
        elementos,
        spacing=14,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )


def unidades(n):
    return f"{n:,.0f} unidades"


def tendencia(filas, page=None):
    """Columnas nativas con base común y desplazamiento para períodos largos."""
    filas = list(filas)
    if not filas:
        return barras([], "periodo", "ingresos")

    maximo = max((max(0, float(fila["ingresos"])) for fila in filas), default=0) or 1
    columnas = []
    detalle = ft.Text("Selecciona un período para consultar sus ingresos.",
                      size=TAMANO_ETIQUETA, color=TEXTO_SUAVE)
    for fila in filas:
        monto = float(fila["ingresos"])
        altura = max(0, 180 * max(0, monto) / maximo)
        periodo = str(fila["periodo"])
        barra = ft.Container(
                ft.Column(
                    [
                        ft.Text(
                            f"${monto:,.0f}",
                            size=TAMANO_AUXILIAR,
                            color=TEXTO_SUAVE,
                            text_align=ft.TextAlign.CENTER,
                            max_lines=1,
                        ),
                        ft.Container(
                            content=ft.Container(
                                width=34,
                                height=altura,
                                bgcolor=NARANJA,
                                border_radius=ft.BorderRadius.only(
                                    top_left=6, top_right=6
                                ),
                            ),
                            width=52,
                            height=190,
                            alignment=ft.Alignment.BOTTOM_CENTER,
                            bgcolor=SUPERFICIE_SUAVE,
                            border_radius=6,
                            tooltip=f"Seleccionar {periodo}: {moneda(monto)}",
                        ),
                        ft.Text(
                            str(fila["periodo"]),
                            size=TAMANO_AUXILIAR,
                            color=TEXTO_SUAVE,
                            text_align=ft.TextAlign.CENTER,
                            max_lines=1,
                        ),
                    ],
                    spacing=8,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                width=76,
                height=238,
            )

        def seleccionar(e, periodo=periodo, monto=monto, barra=barra):
            detalle.value = f"{periodo}: {moneda(monto)}"
            for control in columnas:
                control.opacity = 0.65 if control is not barra else 1
            if page is not None:
                page.update()

        barra.on_click = seleccionar
        barra.ink = True
        columnas.append(barra)

    return ft.Column(
        [
            ft.Text("Ingresos · USD", size=TAMANO_ETIQUETA, color=TEXTO_SUAVE),
            detalle,
            ft.Row(
                columnas,
                spacing=8,
                scroll=ft.ScrollMode.AUTO,
                vertical_alignment=ft.CrossAxisAlignment.END,
            ),
        ],
        spacing=10,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
    )
