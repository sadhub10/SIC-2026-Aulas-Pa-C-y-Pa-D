"""
Modelo de datos de Aletheia Analytics (POO, capítulo 3) y motor de análisis con pandas
(capítulo 6).

Escala de notas de Chile: 1.0 a 7.0, mínimo de aprobación 4.0.
Asistencia: porcentaje anual de 0 a 100. En Chile se exige 85 % para ser promovido y
bajo 90 % se habla de inasistencia crónica.
"""
import json

import pandas as pd

from estructuras import ColaAlertas, TablaHash, busqueda_binaria, merge_sort, quick_sort

NOTA_APROBACION = 4.0
NOTA_ALERTA = 5.0
ASISTENCIA_MINIMA = 85
ASISTENCIA_CRONICA = 90

ORDEN_SEMAFORO = {"Rojo": 0, "Amarillo": 1, "Verde": 2}


def _limpio(d):
    """Convierte los números de numpy en números normales de Python para mostrarlos."""
    return {k: (v.item() if hasattr(v, "item") else v) for k, v in d.items()}


class Estudiante:
    """Un estudiante con sus indicadores y su nivel de riesgo."""

    def __init__(self, id_estudiante, promedio, asistencia, situacion_final,
                 nivel="", grado=None, establecimiento="", genero=""):
        self.id_estudiante = str(id_estudiante)
        self.promedio = None if pd.isna(promedio) else float(promedio)
        self.asistencia = None if pd.isna(asistencia) else float(asistencia)
        self.situacion_final = situacion_final
        self.nivel = nivel
        self.grado = grado
        self.establecimiento = establecimiento
        self.genero = genero
        self.motivos = []
        self.semaforo = self._clasificar()
        self.puntaje_riesgo = self._calcular_puntaje()

    def _clasificar(self):
        """Reglas del semáforo. Guarda los motivos para explicar cada alerta."""
        rojo, amarillo = False, False
        if self.situacion_final in ("Reprobado", "Retirado"):
            rojo = True
            self.motivos.append(f"Situación final: {self.situacion_final.lower()}")
        if self.promedio is not None:
            if self.promedio < NOTA_APROBACION:
                rojo = True
                self.motivos.append(f"Promedio {self.promedio:.1f} bajo {NOTA_APROBACION}")
            elif self.promedio < NOTA_ALERTA:
                amarillo = True
                self.motivos.append(f"Promedio {self.promedio:.1f} bajo {NOTA_ALERTA}")
        # Un retirado no tiene asistencia comparable (queda en 0): su alerta ya es la situación final.
        if self.asistencia is not None and self.situacion_final != "Retirado":
            if self.asistencia < ASISTENCIA_MINIMA:
                rojo = True
                self.motivos.append(f"Asistencia {self.asistencia:.0f} % bajo el mínimo de {ASISTENCIA_MINIMA} %")
            elif self.asistencia < ASISTENCIA_CRONICA:
                amarillo = True
                self.motivos.append(f"Inasistencia crónica ({self.asistencia:.0f} %)")
        if rojo:
            return "Rojo"
        return "Amarillo" if amarillo else "Verde"

    def _calcular_puntaje(self):
        """Puntaje de 0 (sin riesgo) a 100 (riesgo máximo) para ordenar las alertas."""
        prom = self.promedio if self.promedio is not None else 1.0
        asis = self.asistencia if self.asistencia is not None else 0.0
        riesgo_nota = (7.0 - prom) / 6.0          # 0 con un 7.0, 1 con un 1.0
        riesgo_asis = (100.0 - asis) / 100.0      # 0 con 100 %, 1 con 0 %
        puntaje = 100 * (0.6 * riesgo_nota + 0.4 * riesgo_asis)
        if self.situacion_final == "Retirado":
            puntaje = max(puntaje, 90)
        return round(min(max(puntaje, 0), 100), 1)

    def a_diccionario(self):
        return {
            "id_estudiante": self.id_estudiante,
            "establecimiento": self.establecimiento,
            "nivel": self.nivel,
            "grado": self.grado,
            "promedio": self.promedio,
            "asistencia": self.asistencia,
            "situacion_final": self.situacion_final,
            "semaforo": self.semaforo,
            "puntaje_riesgo": self.puntaje_riesgo,
            "motivos": "; ".join(self.motivos),
        }

    def __str__(self):
        prom = "s/n" if self.promedio is None else f"{self.promedio:.1f}"
        asis = "s/d" if self.asistencia is None else f"{self.asistencia:.0f} %"
        return (f"[{self.semaforo}] ID {self.id_estudiante} | promedio {prom} | asistencia {asis} | "
                f"riesgo {self.puntaje_riesgo} | {', '.join(self.motivos) or 'sin alertas'}")

    def __repr__(self):
        return f"Estudiante({self.id_estudiante!r}, semaforo={self.semaforo!r})"

    def __eq__(self, otro):
        return isinstance(otro, Estudiante) and self.id_estudiante == otro.id_estudiante


class AnalizadorRendimiento:
    """Carga el CSV preparado y genera estadísticas, alertas y reportes."""

    def __init__(self, ruta_csv):
        self.ruta_csv = ruta_csv
        self.df = pd.read_csv(ruta_csv, dtype={"id_estudiante": str})
        self.estudiantes = []
        self.indice = TablaHash(capacidad=max(1024, len(self.df) // 4))
        self.ids_ordenados = []
        self.cola_alertas = ColaAlertas()
        self._construir_estudiantes()

    # ---------- construcción ----------
    def _construir_estudiantes(self):
        for fila in self.df.itertuples(index=False):
            e = Estudiante(fila.id_estudiante, fila.promedio, fila.asistencia, fila.situacion_final,
                           getattr(fila, "nivel", ""), getattr(fila, "grado", None),
                           getattr(fila, "establecimiento", ""), getattr(fila, "genero", ""))
            self.estudiantes.append(e)
            self.indice.put(e.id_estudiante, e)
        self.df["semaforo"] = [e.semaforo for e in self.estudiantes]
        self.df["puntaje_riesgo"] = [e.puntaje_riesgo for e in self.estudiantes]
        # Lista ordenada de IDs para la búsqueda binaria (sorted de Python sobre texto).
        self.ids_ordenados = sorted(e.id_estudiante for e in self.estudiantes)
        # Cola de alertas: estudiantes en rojo ordenados por riesgo (Quick Sort).
        rojos = [e for e in self.estudiantes if e.semaforo == "Rojo"]
        for e in quick_sort(rojos, clave=lambda x: x.puntaje_riesgo, descendente=True):
            self.cola_alertas.encolar(e)

    def __len__(self):
        return len(self.estudiantes)

    def __str__(self):
        return f"AnalizadorRendimiento({len(self):,} estudiantes, {len(self.cola_alertas):,} alertas rojas)"

    # ---------- estadísticas (pandas) ----------
    def resumen_general(self):
        total = len(self.df)
        situacion = self.df["situacion_final"].value_counts()
        return _limpio({
            "total_estudiantes": int(total),
            "promovidos": int(situacion.get("Promovido", 0)),
            "reprobados": int(situacion.get("Reprobado", 0)),
            "retirados": int(situacion.get("Retirado", 0)),
            "tasa_reprobacion_%": round(100 * situacion.get("Reprobado", 0) / total, 2),
            "tasa_retiro_%": round(100 * situacion.get("Retirado", 0) / total, 2),
            "promedio_media": round(self.df["promedio"].mean(), 2),
            "promedio_mediana": round(self.df["promedio"].median(), 2),
            "promedio_moda": round(self.df["promedio"].mode().iloc[0], 2),
            "promedio_desv_std": round(self.df["promedio"].std(), 2),
            "asistencia_media_%": round(self.df["asistencia"].mean(), 1),
            "asistencia_varianza": round(self.df["asistencia"].var(), 1),
        })

    def describir(self):
        return self.df[["promedio", "asistencia", "edad"]].describe().round(2)

    def tasas_por(self, columna):
        """Tasa de reprobación, retiro y promedios agrupados por una columna (groupby)."""
        g = self.df.groupby(columna)
        tabla = pd.DataFrame({
            "estudiantes": g.size(),
            "promedio": g["promedio"].mean().round(2),
            "asistencia_%": g["asistencia"].mean().round(1),
            "reprobacion_%": (g["situacion_final"].apply(lambda s: (s == "Reprobado").mean()) * 100).round(2),
            "retiro_%": (g["situacion_final"].apply(lambda s: (s == "Retirado").mean()) * 100).round(2),
        })
        return tabla.sort_values("reprobacion_%", ascending=False)

    def tramos_asistencia(self):
        """Relación entre asistencia y fracaso: el hallazgo central del proyecto."""
        cortes = [0, 70, 80, 85, 90, 95, 100.1]
        etiquetas = ["<70 %", "70–79 %", "80–84 %", "85–89 %", "90–94 %", "95–100 %"]
        # Sin retirados: su asistencia queda en 0 y distorsiona el tramo más bajo.
        df = self.df[self.df["situacion_final"] != "Retirado"].copy()
        df["tramo_asistencia"] = pd.cut(df["asistencia"], bins=cortes, labels=etiquetas, right=False)
        g = df.groupby("tramo_asistencia", observed=False)
        return pd.DataFrame({
            "estudiantes": g.size(),
            "promedio": g["promedio"].mean().round(2),
            "reprobacion_%": (g["situacion_final"].apply(lambda s: (s == "Reprobado").mean()) * 100).round(2),
        })

    def correlacion(self):
        return float(round(self.df["asistencia"].corr(self.df["promedio"]), 3))

    def conteo_semaforo(self):
        conteo = self.df["semaforo"].value_counts()
        return {s: int(conteo.get(s, 0)) for s in ["Rojo", "Amarillo", "Verde"]}

    def validar_alerta_asistencia(self):
        """
        ¿La asistencia sirve como señal temprana? De los que reprobaron, ¿qué porcentaje ya
        tenía asistencia bajo 90 %? (tasa de detección). Y de los marcados por asistencia,
        ¿cuántos sí aprobaron? (falsas alarmas). Los retirados se excluyen porque su
        asistencia queda registrada en 0 y harían ver la alerta mejor de lo que es.
        """
        df = self.df[self.df["situacion_final"] != "Retirado"]
        reprobo = df["situacion_final"] == "Reprobado"
        alerta = df["asistencia"] < ASISTENCIA_CRONICA
        detectados = (reprobo & alerta).sum()
        return _limpio({
            "estudiantes_reprobados": int(reprobo.sum()),
            "detectados_por_asistencia": int(detectados),
            "tasa_deteccion_%": round(100 * detectados / max(reprobo.sum(), 1), 1),
            "falsas_alarmas_%": round(100 * (alerta & ~reprobo).sum() / max(alerta.sum(), 1), 1),
        })

    # ---------- búsquedas y rankings (algoritmos de clase) ----------
    def buscar(self, id_estudiante):
        """Búsqueda O(1) con la tabla hash."""
        return self.indice.get(str(id_estudiante).strip())

    def existe(self, id_estudiante):
        """Búsqueda binaria sobre la lista ordenada de IDs."""
        return busqueda_binaria(self.ids_ordenados, str(id_estudiante).strip()) != -1

    def top_riesgo(self, n=10):
        candidatos = [e for e in self.estudiantes if e.semaforo != "Verde"]
        return quick_sort(candidatos, clave=lambda e: e.puntaje_riesgo, descendente=True)[:n]

    def ranking_establecimientos(self, n=10, minimo=30):
        """Establecimientos con mayor % de alertas rojas, ordenados con Merge Sort."""
        g = self.df.groupby("establecimiento")
        datos = [(nombre, len(grupo), float(round(100 * (grupo["semaforo"] == "Rojo").mean(), 1)))
                 for nombre, grupo in g if len(grupo) >= minimo]
        ordenados = merge_sort(datos, clave=lambda t: -t[2])
        return ordenados[:n]

    def atender_siguiente_alerta(self):
        return self.cola_alertas.desencolar()

    # ---------- exportación ----------
    def exportar_alertas(self, ruta_csv):
        filas = [e.a_diccionario() for e in self.estudiantes if e.semaforo != "Verde"]
        filas = merge_sort(filas, clave=lambda d: (ORDEN_SEMAFORO[d["semaforo"]], -d["puntaje_riesgo"]))
        pd.DataFrame(filas).to_csv(ruta_csv, index=False, encoding="utf-8-sig")
        return len(filas)

    def exportar_reporte_json(self, ruta_json):
        reporte = {
            "fuente": self.ruta_csv,
            "resumen": self.resumen_general(),
            "semaforo": self.conteo_semaforo(),
            "correlacion_asistencia_promedio": self.correlacion(),
            "validacion_asistencia": self.validar_alerta_asistencia(),
            "tramos_asistencia": self.tramos_asistencia().reset_index().astype({"tramo_asistencia": str}).to_dict("records"),
        }
        with open(ruta_json, "w", encoding="utf-8") as f:
            json.dump(reporte, f, ensure_ascii=False, indent=2, default=float)
        return reporte
