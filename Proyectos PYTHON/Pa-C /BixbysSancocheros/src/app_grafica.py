"""
ALETHEIA ANALYTICS · Versión gráfica (ventana con botones)
Sistema de alerta temprana del rendimiento académico (Mineduc 2025, Región del Maule).

El menú se hace con matplotlib, la misma biblioteca de las gráficas (capítulo 4):
  - matplotlib.widgets.Button  -> botones del menú
  - matplotlib.widgets.TextBox -> casilla para buscar un estudiante por ID
No se usa ninguna biblioteca nueva.

Uso:  python src/app_grafica.py
"""
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.widgets import Button, TextBox

from estructuras import quick_sort
from modelos import AnalizadorRendimiento

RUTA_CSV = "data/rendimiento_estudiantes.csv"
AZUL, GRIS = "#1A4E8A", "#5F6B7A"
COLORES_SEMAFORO = {"Rojo": "#D64545", "Amarillo": "#E8B931", "Verde": "#3BA55D"}

sns.set_theme(style="whitegrid")


class AppAletheia:
    """Ventana principal: menú de botones a la izquierda y contenido a la derecha."""

    def __init__(self, analizador):
        self.an = analizador
        self.fig = plt.figure(figsize=(14, 8))
        self.fig.canvas.manager.set_window_title("Aletheia Analytics · Alerta temprana")
        self.fig.text(0.02, 0.95, "ALETHEIA ANALYTICS", fontsize=18, fontweight="bold", color=AZUL)
        self.fig.text(0.02, 0.918, "La verdad detrás de los datos académicos · Maule 2025",
                      fontsize=10, color=GRIS)
        self.ax = self.fig.add_axes([0.36, 0.11, 0.61, 0.77])
        self.mensaje = self.fig.text(0.36, 0.015, "", fontsize=9, color="#2E9150")

        # Menú: diccionario {texto del botón: función que se ejecuta}
        opciones = {
            "1. Resumen general": self.ver_resumen,
            "2. Asistencia y reprobación": self.ver_asistencia,
            "3. Semáforo de riesgo": self.ver_semaforo,
            "4. Reprobación por nivel": self.ver_nivel,
            "5. Por dependencia": self.ver_dependencia,
            "6. Por género y zona": self.ver_genero_zona,
            "7. Top 10 en riesgo": self.ver_top,
            "8. Atender siguiente alerta": self.ver_siguiente_alerta,
            "9. Escuelas con más alertas": self.ver_escuelas,
            "Guardar captura (PNG)": self.guardar,
        }
        self.botones = []
        y = 0.83
        for texto, funcion in opciones.items():
            eje = self.fig.add_axes([0.02, y, 0.25, 0.055])
            color = "#E6F4EA" if texto.startswith("Guardar") else "#E8EEFC"
            boton = Button(eje, texto, color=color, hovercolor="#C9D6F7")
            boton.label.set_fontsize(10.5)
            boton.on_clicked(funcion)
            self.botones.append(boton)
            y -= 0.068

        # Casilla de búsqueda (TextBox): se escribe el ID y se presiona Enter
        self.fig.text(0.02, 0.135, "Buscar estudiante por ID (Enter):", fontsize=9.5, color=GRIS)
        eje_caja = self.fig.add_axes([0.02, 0.08, 0.25, 0.045])
        self.caja = TextBox(eje_caja, "", initial="")
        self.caja.on_submit(self.buscar)
        self.contador_png = 0
        self.ver_resumen(None)

    # ---------- utilidades ----------
    def limpiar(self, titulo):
        self.ax.clear()
        self.ax.set_axis_on()
        self.ax.set_title(titulo, fontsize=14, fontweight="bold", loc="left")
        self.mensaje.set_text("")

    def texto(self, lineas, tamano=11):
        self.ax.set_axis_off()
        y = 0.97
        for linea in lineas:
            self.ax.text(0.0, y, linea, fontsize=tamano, family="monospace",
                         va="top", transform=self.ax.transAxes)
            y -= 0.058
        self.fig.canvas.draw_idle()

    def barras(self, etiquetas, valores, colores, xlabel, ylabel, formato="{:.1f} %"):
        plt.sca(self.ax)
        barras = plt.bar(etiquetas, valores, color=colores)
        for b, v in zip(barras, valores):
            plt.text(b.get_x() + b.get_width() / 2, v, formato.format(v),
                     ha="center", va="bottom", fontsize=11, fontweight="bold")
        plt.ylim(0, max(valores) * 1.18)
        plt.xlabel(xlabel)
        plt.ylabel(ylabel)
        self.fig.canvas.draw_idle()

    # ---------- opciones del menú ----------
    def ver_resumen(self, evento):
        self.limpiar("Resumen general")
        r = self.an.resumen_general()
        lineas = [
            f"Estudiantes analizados     {r['total_estudiantes']:>10,}",
            f"Promovidos                 {r['promovidos']:>10,}",
            f"Reprobados                 {r['reprobados']:>10,}   ({r['tasa_reprobacion_%']} %)",
            f"Retirados                  {r['retirados']:>10,}   ({r['tasa_retiro_%']} %)",
            "",
            f"Promedio general (media)   {r['promedio_media']:>10}",
            f"Promedio (mediana / moda)  {r['promedio_mediana']:>5} / {r['promedio_moda']}",
            f"Desviación estándar        {r['promedio_desv_std']:>10}",
            f"Asistencia media           {r['asistencia_media_%']:>9} %",
            "",
            "Escala de notas 1.0 a 7.0 · se aprueba con 4.0",
            "Fuente: Mineduc Chile, Rendimiento por estudiante 2025",
        ]
        self.texto(lineas, 12)

    def ver_asistencia(self, evento):
        self.limpiar("Reprobación según la asistencia anual")
        tabla = self.an.tramos_asistencia()
        etiquetas = [str(t) for t in tabla.index]
        valores = list(tabla["reprobacion_%"])
        colores = [COLORES_SEMAFORO["Rojo"] if v >= 10 else AZUL for v in valores]
        self.barras(etiquetas, valores, colores, "Asistencia anual", "Estudiantes que reprobaron (%)")

    def ver_semaforo(self, evento):
        self.limpiar("Semáforo de riesgo")
        conteo = self.an.conteo_semaforo()
        etiquetas = list(conteo.keys())
        valores = list(conteo.values())
        self.barras(etiquetas, valores, [COLORES_SEMAFORO[s] for s in etiquetas],
                    "Nivel de riesgo", "Estudiantes", formato="{:,}")
        v = self.an.validar_alerta_asistencia()
        self.mensaje.set_text(f"El {v['tasa_deteccion_%']} % de quienes reprobaron ya tenía "
                              f"asistencia menor a 90 %: una señal que se ve desde las primeras semanas.")
        self.mensaje.set_color(AZUL)

    def _por(self, columna, titulo, xlabel):
        self.limpiar(titulo)
        tabla = self.an.tasas_por(columna)
        self.barras(list(tabla.index), list(tabla["reprobacion_%"]), AZUL,
                    xlabel, "Estudiantes que reprobaron (%)")
        plt.xticks(rotation=10)

    def ver_nivel(self, evento):
        self._por("nivel", "Reprobación por nivel de enseñanza", "Nivel")

    def ver_dependencia(self, evento):
        self._por("dependencia", "Reprobación por tipo de establecimiento", "Dependencia")

    def ver_genero_zona(self, evento):
        self.limpiar("Reprobación por género y por zona")
        genero = self.an.tasas_por("genero")["reprobacion_%"]
        zona = self.an.tasas_por("zona")["reprobacion_%"]
        etiquetas = list(genero.index) + list(zona.index)
        valores = list(genero.values) + list(zona.values)
        colores = [AZUL] * len(genero) + ["#2E9150"] * len(zona)
        self.barras(etiquetas, valores, colores, "Grupo", "Estudiantes que reprobaron (%)")

    def ver_top(self, evento):
        self.limpiar("Top 10 en riesgo que siguen en la escuela (Quick Sort)")
        # Los retirados ya se fueron: se muestran los que todavía se pueden apoyar
        activos = [e for e in self.an.estudiantes
                   if e.semaforo == "Rojo" and e.situacion_final != "Retirado"]
        top = quick_sort(activos, clave=lambda e: e.puntaje_riesgo, descendente=True)[:10]
        lineas = [f"{'#':>2}  {'ID':<10}{'Prom.':>6}{'Asist.':>8}{'Riesgo':>8}  Motivo principal", "-" * 78]
        for i, e in enumerate(top, start=1):
            prom = "s/n" if e.promedio is None else f"{e.promedio:.1f}"
            asis = "s/d" if e.asistencia is None else f"{e.asistencia:.0f} %"
            motivo = e.motivos[0] if e.motivos else ""
            lineas.append(f"{i:>2}  {e.id_estudiante:<10}{prom:>6}{asis:>8}{e.puntaje_riesgo:>8}  {motivo[:34]}")
        self.texto(lineas, 10.5)

    def ver_siguiente_alerta(self, evento):
        self.limpiar("Atender la siguiente alerta (cola)")
        e = self.an.atender_siguiente_alerta()
        if e is None:
            self.texto(["No quedan alertas pendientes."])
            return
        lineas = [f"Estudiante ID {e.id_estudiante}",
                  f"Semáforo: {e.semaforo}   ·   Puntaje de riesgo: {e.puntaje_riesgo}",
                  f"Escuela: {e.establecimiento}",
                  f"Nivel: {e.nivel}",
                  f"Promedio: {e.promedio if e.promedio is not None else 's/n'}   ·   Asistencia: {e.asistencia} %",
                  f"Situación final: {e.situacion_final}",
                  "", "Motivos de la alerta:"]
        lineas += ["  • " + m for m in e.motivos]
        lineas += ["", f"Alertas rojas que quedan en la cola: {len(self.an.cola_alertas):,}"]
        self.texto(lineas, 11.5)

    def ver_escuelas(self, evento):
        self.limpiar("Escuelas con más alertas rojas (Merge Sort)")
        lineas = [f"{'% rojo':>7}  {'Estudiantes':>11}  Escuela", "-" * 70]
        for nombre, total, pct in self.an.ranking_establecimientos():
            lineas.append(f"{pct:>6.1f} %  {total:>11,}  {nombre[:45]}")
        self.texto(lineas, 10.5)

    def buscar(self, texto):
        self.limpiar("Buscar estudiante")
        id_buscado = texto.strip()
        if id_buscado == "":
            self.texto(["Escribe un ID en la casilla y presiona Enter."])
        elif self.an.existe(id_buscado):                      # búsqueda binaria
            e = self.an.buscar(id_buscado)                    # tabla hash
            lineas = [f"Estudiante ID {e.id_estudiante}",
                      f"Semáforo: {e.semaforo}   ·   Puntaje de riesgo: {e.puntaje_riesgo}",
                      f"Escuela: {e.establecimiento}", f"Nivel: {e.nivel}",
                      f"Promedio: {e.promedio if e.promedio is not None else 's/n'}   ·   Asistencia: {e.asistencia} %",
                      f"Situación final: {e.situacion_final}", "", "Motivos:"]
            lineas += ["  • " + m for m in e.motivos] or ["  • sin alertas"]
            self.texto(lineas, 11.5)
        else:
            self.texto([f"No existe un estudiante con el ID {id_buscado}."])

    def guardar(self, evento):
        self.contador_png += 1
        nombre = f"reportes/captura_app_{self.contador_png}.png"
        self.fig.savefig(nombre, dpi=150, facecolor="white")
        self.mensaje.set_text(f"Captura guardada: {nombre}")
        self.mensaje.set_color("#2E9150")
        self.fig.canvas.draw_idle()


if __name__ == "__main__":
    print("Cargando 190,745 estudiantes y clasificándolos (unos segundos)...")
    app = AppAletheia(AnalizadorRendimiento(RUTA_CSV))
    plt.show()
