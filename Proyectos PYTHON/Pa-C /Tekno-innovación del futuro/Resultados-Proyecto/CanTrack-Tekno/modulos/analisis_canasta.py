import pandas as pd


def analizar_canasta(detalle, totales):
    mensual = totales.sort_values(["año", "mes"]).copy()
    mensual["fecha"] = pd.to_datetime(
        dict(year=mensual["año"], month=mensual["mes"], day=1)
    )
    mensual["variacion_mensual_pct"] = (
        mensual.groupby("categoria")["costo_balboas"].pct_change() * 100
    )
    mensual["variacion_interanual_pct"] = (
        mensual.groupby("categoria")["costo_balboas"].pct_change(periods=12) * 100
    )

    anual = (
        mensual.groupby("año")["costo_balboas"]
        .agg(
            costo_promedio="mean",
            costo_minimo="min",
            costo_maximo="max",
            desviacion_estandar="std",
            meses_registrados="count",
        )
        .reset_index()
        .sort_values("año")
    )
    anual["variacion_anual_pct"] = anual["costo_promedio"].pct_change() * 100

    categorias = detalle[detalle["tipo"] == "categoria"].copy()
    categorias_mensuales = (
        categorias.groupby(["año", "mes", "categoria"], as_index=False)["costo_balboas"]
        .mean()
        .sort_values(["año", "mes", "categoria"])
    )
    categorias_mensuales["fecha"] = pd.to_datetime(
        dict(year=categorias_mensuales["año"], month=categorias_mensuales["mes"], day=1)
    )

    productos = detalle[detalle["tipo"] == "producto"]
    resumen_productos = (
        productos.groupby(["categoria", "producto"], as_index=False)
        .agg(
            costo_promedio=("costo_balboas", "mean"),
            costo_minimo=("costo_balboas", "min"),
            costo_maximo=("costo_balboas", "max"),
            registros=("costo_balboas", "count"),
        )
        .sort_values(["categoria", "costo_promedio"], ascending=[True, False])
    )

    # Comparación de total.csv con las filas tipo=total del archivo detallado.
    detalle_totales = detalle.loc[
        detalle["tipo"] == "total", ["año", "mes", "costo_balboas"]
    ].rename(columns={"costo_balboas": "total_dataset"})
    control = totales[["año", "mes", "costo_balboas"]].merge(
        detalle_totales, on=["año", "mes"], how="outer", indicator=True
    ).rename(columns={"costo_balboas": "total_archivo_total"})
    control["diferencia_total_dataset"] = (
        control["total_dataset"] - control["total_archivo_total"]
    )
    control["alerta_total_no_coincide"] = (
        control["_merge"].ne("both")
        | control["diferencia_total_dataset"].abs().gt(0.005)
    )

    # Comparación independiente: suma de categorías contra el total de canasta.
    suma_cat = (
        categorias.groupby(["año", "mes"], as_index=False)["costo_balboas"]
        .sum().rename(columns={"costo_balboas": "suma_categorias"})
    )
    control = control.merge(suma_cat, on=["año", "mes"], how="left")
    control["diferencia_categoria_total"] = (
        control["suma_categorias"] - control["total_archivo_total"]
    )

    catalogo = set(categorias["categoria"].dropna().unique())
    categorias_por_mes = categorias.groupby(["año", "mes"])["categoria"].agg(set)
    faltantes = []
    for _, fila in control.iterrows():
        presentes = categorias_por_mes.get((fila["año"], fila["mes"]), set())
        faltantes.append(", ".join(sorted(catalogo - presentes)))
    control["categorias_ausentes"] = faltantes
    control["alerta_categorias_ausentes"] = control["categorias_ausentes"].str.len() > 0
    control["alerta_diferencia_categoria_total"] = (
        control["diferencia_categoria_total"].abs() > 0.05
    )
    control = control.drop(columns=["_merge"]).sort_values(["año", "mes"])

    return {
        "variaciones_mensuales": mensual,
        "resumen_anual": anual,
        "categorias_mensuales": categorias_mensuales,
        "resumen_productos": resumen_productos,
        "reconciliacion": control.reset_index(drop=True),
    }
