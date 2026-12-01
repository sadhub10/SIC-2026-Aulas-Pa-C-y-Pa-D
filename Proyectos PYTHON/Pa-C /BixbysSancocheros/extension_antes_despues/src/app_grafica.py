"""
ALETHEIA ANALYTICS · Versión gráfica (ventana con botones)
El menú se hace con matplotlib, la misma biblioteca de las gráficas del capítulo 4:
matplotlib.widgets.Button crea los botones y cada botón llama a una función.
No se usa ninguna biblioteca nueva.

Uso:  python src/app_grafica.py
"""
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.widgets import Button

from modelos import ComparadorTecnologia

RUTAS = {2007: "data/maule_2007.csv", 2019: "data/maule_2019.csv", 2025: "data/maule_2025.csv"}
AZUL, NARANJA, VERDE, GRIS = "#3A5BD9", "#D2601F", "#2E9150", "#5F6B7A"
COLORES_ANIO = {2007: NARANJA, 2019: AZUL, 2025: VERDE}
ETIQUETAS_ANIO = ["2007\nAntes", "2019\nDespués", "2025\nHoy"]

sns.set_theme(style="whitegrid")


class AppAletheia:
    """Ventana principal: botones a la izquierda y el contenido a la derecha."""

    def __init__(self, comparador):
        self.comp = comparador
        self.anios = list(comparador.periodos.keys())
        self.fig = plt.figure(figsize=(14, 7.8))
        self.fig.canvas.manager.set_window_title("Aletheia Analytics · Antes y después de la tecnología")
        self.fig.text(0.02, 0.95, "ALETHEIA ANALYTICS", fontsize=18, fontweight="bold", color=AZUL)
        self.fig.text(0.02, 0.915, "Antes y después de la tecnología · Región del Maule",
                      fontsize=10, color=GRIS)
        # Área de contenido (a la derecha)
        self.ax = self.fig.add_axes([0.30, 0.10, 0.66, 0.78])
        # Botones (a la izquierda): diccionario {texto: función}
        opciones = {
            "1. Resumen de cada año": self.ver_resumen,
            "2. ¿Qué cambió? 2007 → 2019": self.ver_cambios,
            "3. Reprobación y asistencia": self.ver_evolucion,
            "4. Reprobación por tramo": self.ver_tramos,
            "5. Reprobación por nivel": self.ver_niveles,
            "6. Por género y zona": self.ver_genero_zona,
            "7. Conclusión": self.ver_conclusion,
            "Guardar gráfica (PNG)": self.guardar,
        }
        self.botones = []          # se guardan en una lista para que no se borren
        y = 0.80
        for texto, funcion in opciones.items():
            eje_boton = self.fig.add_axes([0.02, y, 0.24, 0.065])
            color = "#E8EEFC" if not texto.startswith("Guardar") else "#E6F4EA"
            boton = Button(eje_boton, texto, color=color, hovercolor="#C9D6F7")
            boton.label.set_fontsize(10.5)
            boton.on_clicked(funcion)
            self.botones.append(boton)
            y -= 0.085
        self.contador_png = 0
        self.ver_resumen(None)

    # ---------- utilidades ----------
    def limpiar(self, titulo):
        self.ax.clear()
        self.ax.set_axis_on()
        self.ax.set_title(titulo, fontsize=14, fontweight="bold", loc="left")

    def texto(self, lineas, tamano=11.5):
        """Muestra una lista de líneas de texto en el área de contenido."""
        self.ax.set_axis_off()
        y = 0.95
        for linea in lineas:
            negrita = "bold" if linea.startswith("■") else "normal"
            self.ax.text(0.0, y, linea, fontsize=tamano, family="monospace",
                         fontweight=negrita, va="top", transform=self.ax.transAxes)
            y -= 0.062
        self.fig.canvas.draw_idle()

    # ---------- opciones del menú ----------
    def ver_resumen(self, evento):
        self.limpiar("Resumen de cada año")
        resumenes = [self.comp.periodos[a].resumen() for a in self.anios]
        filas = ["Estudiantes", "Reprobación (%)", "Retiro (%)", "Promedio general (media)",
                 "Promedio general (mediana)", "Promedio general (desv. estándar)",
                 "Asistencia media (%)", "Inasistencia crónica (%)"]
        lineas = [f"{'Indicador':<34}{'2007':>10}{'2019':>10}{'2025':>10}",
                  "-" * 64]
        for fila in filas:
            valores = "".join(f"{r[fila]:>10,}" if fila == "Estudiantes" else f"{r[fila]:>10}"
                              for r in resumenes)
            lineas.append(f"{fila:<34}{valores}")
        lineas += ["", "2007 = antes de los smartphones y redes sociales masivas",
                   "2019 = después (antes de la pandemia)   ·   2025 = hoy"]
        self.texto(lineas)

    def ver_cambios(self, evento):
        self.limpiar("¿Qué cambió entre 2007 y 2019? (ordenado con Quick Sort)")
        lineas = [f"{'Indicador':<30}{'2007':>8}{'2019':>8}{'Cambio':>10}{'%':>9}", "-" * 65]
        for c in self.comp.cambios():
            signo = "+" if c["diferencia"] > 0 else ""
            lineas.append(f"{c['indicador']:<30}{c[2007]:>8}{c[2019]:>8}"
                          f"{signo + str(c['diferencia']):>10}{signo + str(c['cambio_%']):>8} %")
        self.texto(lineas)

    def ver_evolucion(self, evento):
        self.limpiar("Reprobación e inasistencia crónica a lo largo del tiempo")
        plt.sca(self.ax)
        reprob = [self.comp.periodos[a].resumen()["Reprobación (%)"] for a in self.anios]
        cronica = [self.comp.periodos[a].resumen()["Inasistencia crónica (%)"] for a in self.anios]
        plt.plot(self.anios, reprob, marker="o", linewidth=3, color=NARANJA, label="Reprobación")
        plt.plot(self.anios, cronica, marker="o", linewidth=3, color=AZUL,
                 label="Inasistencia crónica (menos de 90 %)")
        for x, y in zip(self.anios, reprob):
            plt.text(x, y + 1, f"{y:.1f} %", ha="center", fontsize=11)
        for x, y in zip(self.anios, cronica):
            plt.text(x, y + 1, f"{y:.1f} %", ha="center", fontsize=11)
        plt.xticks(self.anios, ETIQUETAS_ANIO)
        plt.ylim(0, max(cronica) * 1.25)
        plt.xlabel("Año escolar")
        plt.ylabel("Porcentaje de estudiantes (%)")
        plt.legend(loc="upper left")
        self.fig.canvas.draw_idle()

    def ver_tramos(self, evento):
        self.limpiar("Reprobación según la asistencia, en cada año")
        plt.sca(self.ax)
        tabla = self.comp.tabla_tramos()
        etiquetas = ["Menos de 70 %", "70 a 84 %", "85 a 89 %", "90 a 94 %", "95 a 100 %"]
        for anio in tabla.columns:
            plt.plot(etiquetas, tabla[anio].values, marker="o", linewidth=3,
                     color=COLORES_ANIO[anio], label=str(anio))
        plt.xlabel("Asistencia anual")
        plt.ylabel("Estudiantes que reprobaron (%)")
        plt.legend(title="Año")
        self.fig.canvas.draw_idle()

    def ver_niveles(self, evento):
        self.limpiar("Reprobación por nivel de enseñanza")
        plt.sca(self.ax)
        tabla = self.comp.tabla_por("nivel")
        colores = [AZUL, NARANJA, VERDE]
        for i, nivel in enumerate(tabla.index):
            plt.plot(self.anios, tabla.loc[nivel].values, marker="o", linewidth=3,
                     color=colores[i], label=nivel)
        plt.xticks(self.anios, ETIQUETAS_ANIO)
        plt.xlabel("Año escolar")
        plt.ylabel("Estudiantes que reprobaron (%)")
        plt.legend()
        self.fig.canvas.draw_idle()

    def ver_genero_zona(self, evento):
        self.limpiar("Reprobación por género y por zona")
        plt.sca(self.ax)
        genero = self.comp.tabla_por("genero")
        zona = self.comp.tabla_por("zona")
        plt.plot(self.anios, genero.loc["Hombre"].values, marker="o", linewidth=3, color=AZUL, label="Hombres")
        plt.plot(self.anios, genero.loc["Mujer"].values, marker="o", linewidth=3, color=NARANJA, label="Mujeres")
        plt.plot(self.anios, zona.loc["Rural"].values, marker="s", linewidth=2, linestyle="--",
                 color=VERDE, label="Zona rural")
        plt.plot(self.anios, zona.loc["Urbana"].values, marker="s", linewidth=2, linestyle="--",
                 color=GRIS, label="Zona urbana")
        plt.xticks(self.anios, ETIQUETAS_ANIO)
        plt.xlabel("Año escolar")
        plt.ylabel("Estudiantes que reprobaron (%)")
        plt.legend()
        self.fig.canvas.draw_idle()

    def ver_conclusion(self, evento):
        self.limpiar("Conclusión")
        lineas = []
        for frase in self.comp.conclusion():
            palabras, linea = frase.split(), "■ "
            for p in palabras:                      # parte la frase en líneas cortas
                if len(linea) + len(p) > 68:
                    lineas.append(linea)
                    linea = "  "
                linea += p + " "
            lineas.append(linea)
            lineas.append("")
        self.texto([l.replace("■ ", "• ") if not l.startswith("■") else l for l in lineas], 12)

    def guardar(self, evento):
        self.contador_png += 1
        nombre = f"reportes/captura_{self.contador_png}.png"
        self.fig.savefig(nombre, dpi=150, facecolor="white")
        self.fig.text(0.30, 0.03, f"Guardado: {nombre}", fontsize=9, color=VERDE)
        self.fig.canvas.draw_idle()


if __name__ == "__main__":
    print("Cargando los tres años escolares (unos segundos)...")
    app = AppAletheia(ComparadorTecnologia(RUTAS))
    plt.show()
