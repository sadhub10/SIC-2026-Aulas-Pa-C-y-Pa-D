"""
Modelo de Aletheia Analytics: compara el rendimiento escolar ANTES y DESPUÉS de que la
tecnología y las redes sociales llegaran de forma masiva a los hogares.

  2007 -> antes   (todavía sin smartphones ni redes sociales masivas)
  2019 -> después (tecnología en todas partes; mismas reglas de promoción que 2007,
                   y antes de la pandemia)
  2025 -> hoy     (después de la pandemia y de las nuevas reglas de 2020)

Contenidos de clase: POO (clases, __init__, __str__), diccionarios, listas,
funciones, condicionales, ordenamiento (Quick Sort) y pandas (DataFrame, groupby,
mean, median, mode, std, var, describe).
"""
import pandas as pd

PERIODOS = {2007: "Antes de la tecnología", 2019: "Después de la tecnología", 2025: "Hoy"}
NOTA_APROBACION = 4.0
ASISTENCIA_CRONICA = 90   # menos de 90 % = inasistencia crónica


def tramo_asistencia(asistencia):
    """Clasifica la asistencia anual en tramos (condicionales if/elif)."""
    if asistencia < 70:
        return "1. Menos de 70 %"
    elif asistencia < 85:
        return "2. 70 a 84 %"
    elif asistencia < 90:
        return "3. 85 a 89 %"
    elif asistencia < 95:
        return "4. 90 a 94 %"
    else:
        return "5. 95 a 100 %"


def quick_sort(lista, clave):
    """Quick Sort (capítulo 5): ordena de mayor a menor según 'clave'."""
    if len(lista) <= 1:
        return lista
    pivote = lista[0]
    mayores = [x for x in lista[1:] if clave(x) > clave(pivote)]
    menores = [x for x in lista[1:] if clave(x) <= clave(pivote)]
    return quick_sort(mayores, clave) + [pivote] + quick_sort(menores, clave)


class Periodo:
    """Los datos de un año escolar de la Región del Maule."""

    def __init__(self, anio, ruta_csv):
        self.anio = anio
        self.nombre = PERIODOS[anio]
        self.df = pd.read_csv(ruta_csv)
        # Columnas auxiliares: 100 si reprobó / se retiró, 0 si no (así la media es un %)
        self.df["reprobo"] = [100 if s == "Reprobado" else 0 for s in self.df["situacion"]]
        self.df["retiro"] = [100 if s == "Retirado" else 0 for s in self.df["situacion"]]
        # Los retirados no tienen asistencia comparable (figura en 0): se analizan aparte
        self.activos = self.df[self.df["situacion"] != "Retirado"].copy()
        self.activos["cronica"] = [100 if a < ASISTENCIA_CRONICA else 0 for a in self.activos["asistencia"]]
        self.activos["tramo"] = [tramo_asistencia(a) for a in self.activos["asistencia"]]

    def __str__(self):
        return f"{self.anio} · {self.nombre} · {len(self.df):,} estudiantes"

    def resumen(self):
        prom = self.df["promedio"]
        asis = self.activos["asistencia"]
        return {
            "Año": self.anio,
            "Periodo": self.nombre,
            "Estudiantes": len(self.df),
            "Reprobación (%)": round(self.df["reprobo"].mean(), 2),
            "Retiro (%)": round(self.df["retiro"].mean(), 2),
            "Promedio general (media)": round(prom.mean(), 2),
            "Promedio general (mediana)": round(prom.median(), 2),
            "Promedio general (moda)": round(prom.mode()[0], 2),
            "Promedio general (desv. estándar)": round(prom.std(), 2),
            "Asistencia media (%)": round(asis.mean(), 1),
            "Asistencia (varianza)": round(asis.var(), 1),
            "Inasistencia crónica (%)": round(self.activos["cronica"].mean(), 1),
        }

    def reprobacion_por(self, columna):
        """Porcentaje de reprobación por grupo (groupby + mean)."""
        return self.df.groupby(columna)["reprobo"].mean().round(2)

    def reprobacion_por_tramo(self):
        return self.activos.groupby("tramo")["reprobo"].mean().round(2)


class ComparadorTecnologia:
    """Reúne los tres periodos y los compara."""

    def __init__(self, rutas):
        # rutas: diccionario {año: ruta del CSV}
        self.periodos = {}
        for anio in rutas:
            self.periodos[anio] = Periodo(anio, rutas[anio])

    def __str__(self):
        return "Comparador: " + " | ".join(str(p) for p in self.periodos.values())

    def tabla_resumen(self):
        filas = [p.resumen() for p in self.periodos.values()]
        return pd.DataFrame(filas).set_index("Año").T

    def tabla_por(self, columna):
        tabla = {}
        for anio, periodo in self.periodos.items():
            tabla[anio] = periodo.reprobacion_por(columna)
        return pd.DataFrame(tabla)

    def tabla_tramos(self):
        tabla = {}
        for anio, periodo in self.periodos.items():
            tabla[anio] = periodo.reprobacion_por_tramo()
        return pd.DataFrame(tabla)

    def cambios(self, antes=2007, despues=2019):
        """Cambio de cada indicador entre dos años, ordenado con Quick Sort."""
        r1 = self.periodos[antes].resumen()
        r2 = self.periodos[despues].resumen()
        indicadores = ["Reprobación (%)", "Retiro (%)", "Promedio general (media)",
                       "Asistencia media (%)", "Inasistencia crónica (%)"]
        lista = []
        for ind in indicadores:
            diferencia = round(r2[ind] - r1[ind], 2)
            relativo = round(100 * diferencia / r1[ind], 1)
            lista.append({"indicador": ind, antes: r1[ind], despues: r2[ind],
                          "diferencia": diferencia, "cambio_%": relativo})
        return quick_sort(lista, clave=lambda d: abs(d["cambio_%"]))

    def conclusion(self):
        a, d = self.periodos[2007].resumen(), self.periodos[2019].resumen()
        texto = []
        if d["Reprobación (%)"] < a["Reprobación (%)"]:
            texto.append(f"La reprobación NO subió con la tecnología: bajó de "
                         f"{a['Reprobación (%)']} % (2007) a {d['Reprobación (%)']} % (2019).")
        else:
            texto.append(f"La reprobación subió de {a['Reprobación (%)']} % a {d['Reprobación (%)']} %.")
        if d["Inasistencia crónica (%)"] > a["Inasistencia crónica (%)"]:
            texto.append(f"Pero la inasistencia crónica aumentó de {a['Inasistencia crónica (%)']} % "
                         f"a {d['Inasistencia crónica (%)']} % de los estudiantes.")
        texto.append("Estos datos no miden el uso de tecnología: muestran qué cambió entre "
                     "épocas, no prueban que la tecnología sea la causa.")
        return texto
