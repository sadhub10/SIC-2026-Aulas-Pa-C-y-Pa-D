# 🕰️ Aletheia Analytics · Antes y después de la tecnología

Extensión del proyecto sugerida por la profesora: ¿cambió la reprobación desde que los celulares y las redes sociales llegaron a los hogares?

Se compara la **misma región (Maule, Chile)** en tres años del dataset oficial *Rendimiento por Estudiante* del Mineduc:

| Año | Periodo | Estudiantes |
|---|---|---|
| **2007** | Antes: sin smartphones ni redes sociales masivas | 193,567 |
| **2019** | Después: tecnología en todas partes, antes de la pandemia | 178,593 |
| **2025** | Hoy | 190,745 |

## 📊 Resultados

| Indicador | 2007 | 2019 | 2025 |
|---|---|---|---|
| Reprobación | 5.9 % | 2.7 % | 1.8 % |
| Retiro | 2.6 % | 1.0 % | 0.9 % |
| Promedio de notas | 5.60 | 5.86 | 6.07 |
| Inasistencia crónica (menos de 90 %) | 15.2 % | 22.0 % | 27.4 % |

- La reprobación **bajó**, pero los estudiantes que faltan mucho **casi se duplicaron**.
- Faltar sigue pesando en todas las épocas: con menos de 70 % de asistencia reprobó el 68 % en 2007 y el 24 % hoy.
- ⚠️ Estos datos **no miden el uso de tecnología**: muestran qué cambió entre épocas, no prueban la causa (también cambiaron reglas de promoción y hubo pandemia).

![Comparación](reportes/c1_evolucion.png)
![Reprobación por asistencia](reportes/c2_reprobacion_por_asistencia.png)

## ▶️ Cómo ejecutarlo
Doble clic en **`ABRIR_APP.bat`**, o:
```bash
pip install -r requirements.txt
# Descomprimir los tres archivos de data/*.zip dentro de data/
python src/app_grafica.py     # interfaz gráfica con botones
python src/main.py            # menú en la terminal
```

## 🧰 Contenidos de clase usados
POO (`Periodo`, `ComparadorTecnologia`, `AppAletheia`), diccionarios, listas, condicionales `if/elif`, Quick Sort, JSON, pandas (`groupby`, `mean`, `median`, `mode`, `std`, `var`, `describe`), matplotlib (`plot`, `title`, `xlabel`, `ylabel`, `legend`, `widgets.Button`) y seaborn (`set_theme`).
