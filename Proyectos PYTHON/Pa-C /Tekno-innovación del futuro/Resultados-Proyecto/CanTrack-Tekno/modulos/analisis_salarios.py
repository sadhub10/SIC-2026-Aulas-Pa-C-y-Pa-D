import pandas as pd


def analizar_salarios(salarios_largos):
    tabla = salarios_largos.pivot_table(
        index=["año", "sector"],
        columns="indicador",
        values="valor",
        aggfunc="first",
    ).reset_index()
    tabla.columns.name = None
    tabla = tabla.rename(columns={
        "Empleados": "cantidad_empleados",
        "Monto de sueldos mensual": "monto_sueldos_mensual",
        "Sueldo medio mensual": "sueldo_medio_mensual",
    })

    if {"cantidad_empleados", "monto_sueldos_mensual"}.issubset(tabla.columns):
        tabla["sueldo_medio_calculado"] = (
            tabla["monto_sueldos_mensual"] / tabla["cantidad_empleados"]
        )
        if "sueldo_medio_mensual" in tabla.columns:
            tabla["diferencia_sueldo_medio"] = (
                tabla["sueldo_medio_mensual"] - tabla["sueldo_medio_calculado"]
            )
    return {"resumen_sector": tabla.sort_values(["año", "sector"]).reset_index(drop=True)}


def comparar_canasta_salarios(resumen_anual_canasta, resumen_salarios_sector):
    if "sueldo_medio_mensual" not in resumen_salarios_sector.columns:
        raise ValueError("No se encontró el indicador Sueldo medio mensual.")

    canasta = resumen_anual_canasta[["año", "costo_promedio"]]
    salarios = resumen_salarios_sector[["año", "sector", "sueldo_medio_mensual"]]
    comparacion = salarios.merge(canasta, on="año", how="inner")
    comparacion["porcentaje_salario_destinado_canasta"] = (
        comparacion["costo_promedio"] / comparacion["sueldo_medio_mensual"] * 100
    )
    comparacion["salario_despues_de_canasta"] = (
        comparacion["sueldo_medio_mensual"] - comparacion["costo_promedio"]
    )
    comparacion["veces_costo_canasta_cubierto"] = (
        comparacion["sueldo_medio_mensual"] / comparacion["costo_promedio"]
    )
    return comparacion.sort_values(["año", "sector"]).reset_index(drop=True)
