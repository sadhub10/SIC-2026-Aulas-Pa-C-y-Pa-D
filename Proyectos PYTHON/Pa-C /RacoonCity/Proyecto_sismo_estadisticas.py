# SISMO-IMPACTO | Distrito de Penonomé, Coclé
from pathlib import Path
import csv
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

RUTA = Path(__file__).resolve().parent

ARCHIVO = RUTA / "Dataset_SISMO_IMPACTO.csv"

if not ARCHIVO.exists():
    raise FileNotFoundError(f"No se encontró el dataset: {ARCHIVO}")

SALIDA = RUTA / "resultados_sismo"

MIN_EVALUACIONES = 10
PESO_POBREZA = 0.5
PESO_DANOS = 0.5

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.titlesize": 14,
    "figure.facecolor": "white"
})

graficas, tablas, estadisticas = [], [], []

# ============================================================
# 1. LECTURA Y LIMPIEZA DEL DATASET
# ============================================================

df = pd.read_csv(ARCHIVO, encoding="utf-8-sig")

# Limpiar nombres de las columnas
df.columns = df.columns.str.strip()

# Normalizar columnas de texto
for c in ["categoria", "subcategoria", "desagregacion", "unidad"]:
    df[c] = df[c].fillna("").astype(str).str.strip()

# Convertir los valores a formato numérico
df["valor"] = pd.to_numeric(df["valor"], errors="coerce")

def categoria(nombre):
    return df[df["categoria"].eq(nombre)].copy()

def registrar(fig, nombre, grupo="01_Visualizaciones_Dataset"):
    fig.tight_layout(rect=(0,.12,1,1) if nombre=="15_reconstruccion_actualizada" else None)
    if nombre in {"territorio", "ipmc_referencial", "cocle_danos", "emergencia", "infraestructura", "cobertura"}:
        plt.close(fig)
        return
    graficas.append((fig, nombre, grupo))

def tabla(datos, nombre, grupo="01_Visualizaciones_Dataset"):
    tablas.append((datos.copy(), nombre, grupo))

def mostrar(titulo, datos):
    print("\n" + "=" * 65)
    print(titulo)
    print("=" * 65)
    print(datos.to_string(index=False, na_rep="Sin dato", float_format=lambda x: f"{x:.2f}"))


def barras(datos, etiqueta, valor, titulo, unidad, nombre, color="#2878A0"):
    datos = datos.dropna(subset=[valor]).sort_values(valor)
    if datos.empty:
        return
    fig, ax = plt.subplots(figsize=(11,max(4,len(datos)*.42+2)))
    b = ax.barh(datos[etiqueta], datos[valor], color=color)
    ax.bar_label(b, fmt="%.2f" if unidad=="%" else "%.0f", padding=4)
    ax.set(title=titulo,xlabel=unidad)
    ax.margins(x=.2)
    ax.grid(axis="x",alpha=.2)
    registrar(fig,nombre)

def resumen(valores, nombre, unidad):
    nombres = {
        "Viviendas evaluadas (registros EDAN)": "Viviendas evaluadas",
        "Personas en viviendas evaluadas (registros EDAN)": "Personas registradas",
        "IPM por corregimiento": "Pobreza multidimensional (%)",
        "Gravedad de daños": "Gravedad de daños",
        "Prioridad de intervención": "Prioridad de intervención",
    }
    if nombre not in nombres:
        return
    v = pd.Series(valores).dropna()
    if len(v) < 2:
        return
    estadisticas.append({"Variable": nombres[nombre],
        "Promedio general": v.mean(), "Mediana": v.median(),
        "Desv. estándar": v.std()})

def panel(datos,titulo,nombre):
    if datos.empty:
        return
    t=datos[["subcategoria","desagregacion","valor","unidad"]].copy()
    tabla(t,nombre)
    fig,ax=plt.subplots(figsize=(15,max(3,len(t)*.55+2)))
    ax.axis("off")
    ax.set_title(titulo,pad=15)
    visual=ax.table(cellText=t.fillna("Sin dato").values,
        colLabels=["Indicador","Detalle","Valor","Unidad"],
        colWidths=[.42,.30,.12,.16],cellLoc="center",loc="center")
    visual.auto_set_font_size(False)
    visual.set_fontsize(9)
    visual.scale(1,1.8)
    for (r,c),celda in visual.get_celld().items():
        celda.set_facecolor("#174A65" if r==0 else "#EAF2F8")
        if r==0: celda.set_text_props(color="white",weight="bold")
    registrar(fig,nombre)

# 2. Visualizaciones descriptivas de Penonomé
niveles=["Daño total","Daño moderado","Daño parcial","Daño leve","Daño menor"]
pesos=pd.Series([5,4,3,2,1],index=niveles)
colores=["#B91C1C","#EA580C","#EAB308","#65A30D","#15803D"]
edan=categoria("EDAN por corregimiento (Penonomé)")
ed=edan.pivot(index="subcategoria",columns="desagregacion",values="valor")
ed.index.name="Corregimiento"
ed=ed.reset_index()
indicadores=["Viviendas evaluadas","Personas en viviendas evaluadas",
             "Adultos mayores","Viviendas con coordenada compartida"]
for i,c in enumerate(indicadores,1):
    barras(ed,"Corregimiento",c,c+" - Penonomé",
           "Personas" if c in indicadores[1:3] else "Viviendas",f"penonome_{i}")
    resumen(ed[c],c+" (registros EDAN)","Personas" if c in indicadores[1:3] else "Viviendas")
tot=ed[niveles].sum(min_count=1)
por=pd.DataFrame({"Nivel":niveles,"Viviendas":tot.values,
                  "Porcentaje":tot.values/tot.sum()*100})
tabla(por.round(2),"porcentajes_danos_penonome","03_Estadistica_Descriptiva")
fig,ax=plt.subplots(figsize=(10,7))
ax.pie(tot,labels=niveles,colors=colores,autopct="%1.1f%%",startangle=90,
       wedgeprops={"width":.45,"edgecolor":"white"})
ax.set_title("Distribución de daños registrados - Penonomé")
registrar(fig,"penonome_niveles_dano")
orden=ed.set_index("Corregimiento")
orden=orden.loc[orden[niveles].sum(axis=1).sort_values().index]
ax=orden[niveles].plot.barh(stacked=True,color=colores,figsize=(12,9))
ax.set(title="Daños registrados por corregimiento - Penonomé",xlabel="Viviendas")
registrar(ax.figure,"penonome_danos_corregimiento")
for c in niveles:
    resumen(ed[c],c+" (registros EDAN)","Viviendas")
tabla(ed,"edan_penonome")

ipm=categoria("Pobreza IPM por corregimiento (Penonomé)")[["subcategoria","valor"]]
ipm=ipm.rename(columns={"subcategoria":"Corregimiento","valor":"IPM"})
ipm["Corregimiento"]=ipm["Corregimiento"].replace({"Coclé (corregimiento)":"Coclé"})
barras(ipm,"Corregimiento","IPM","Pobreza multidimensional - Penonomé","%","penonome_ipm")
resumen(ipm.IPM,"IPM por corregimiento","%")
panel(categoria("Territorio y carencias (Penonomé)"),"Territorio y carencias - Penonomé","territorio")
panel(categoria("IPM-C referencial por corregimiento (Penonomé)"),"IPM-C referencial (no utilizado en el índice)","ipmc_referencial")

# 3. Contexto provincial, sin usarlo en el índice
prov=categoria("Viviendas por nivel de daño")
prov["subcategoria"]=prov["subcategoria"].replace({"Total":"Daño total"})
barras(prov,"subcategoria","valor","Daños registrados - Provincia de Coclé","Viviendas","cocle_danos")
prov["Porcentaje"]=prov.valor/prov.valor.sum()*100
tabla(prov[["subcategoria","valor","Porcentaje"]].round(2),"porcentajes_cocle","03_Estadistica_Descriptiva")
edad=categoria("Edad y sexo")
if not edad.empty:
    t=edad.pivot(index="subcategoria",columns="desagregacion",values="valor")
    ax=t.plot.bar(figsize=(11,6),color=["#2878A0","#D97706"],rot=20)
    ax.set(title="Edad y sexo - Provincia de Coclé",xlabel="Grupo de edad",ylabel="Personas")
    registrar(ax.figure,"cocle_edad_sexo")
    tabla((t.sum()/t.sum().sum()*100).rename("Porcentaje").reset_index(),"porcentaje_sexo","03_Estadistica_Descriptiva")
    for sexo in t.columns: resumen(t[sexo],"Grupos de edad - "+sexo+" - Coclé","Personas")
otras=categoria("Otras afectaciones")
otras=otras[~otras.subcategoria.str.contains("IMA",case=False)]
emerg=["Lesionados","Albergues activos","Personas albergadas"]
panel(otras[otras.subcategoria.isin(emerg)],"Indicadores de emergencia - Coclé","emergencia")
barras(otras[~otras.subcategoria.isin(emerg)&otras.unidad.eq("unidades")],
       "subcategoria","valor","Infraestructura afectada - Coclé","Instalaciones","infraestructura")
panel(categoria("Cobertura de la evaluación"),"Cobertura provincial - Coclé","cobertura")
# Actualización de reconstrucción; no se suma a cortes anteriores.
recon = categoria("Reconstrucción de viviendas")[["subcategoria", "valor", "fuente", "fecha_corte"]]
recon = recon.rename(columns={"subcategoria": "Etapa", "valor": "Viviendas",
                              "fuente": "Fuente", "fecha_corte": "Fecha de corte"})
total_recon = recon["Viviendas"].sum()
recon["Porcentaje"] = recon["Viviendas"] / total_recon * 100
recon = recon[["Etapa", "Viviendas", "Porcentaje", "Fuente", "Fecha de corte"]]
tabla(recon.round(2), "reconstruccion_actualizada")
fig, ax = plt.subplots(figsize=(12,6))
b = ax.barh(recon.Etapa, recon.Viviendas, color=["#2878A0", "#D97706"])
ax.bar_label(b, labels=[f"{v:.0f} viviendas ({p:.1f}%)" for v,p in zip(recon.Viviendas,recon.Porcentaje)], padding=5)
ax.set(title=f"Reconstrucción de viviendas: provincia de Coclé\n{total_recon:.0f} residencias intervenidas",
       xlabel="Viviendas")
ax.margins(x=.5)
ax.grid(axis="x",alpha=.2)
fig.text(.5,.03,"Fuente: Miviot (24 de noviembre de 2026), recogido por Metro Libre y La República.\nLas 127 viviendas en demolición y remoción de escombros son parte del total de 214; los distritos con obra son Penonomé, Natá, La Pintada, Aguadulce y Olá.",ha="center",fontsize=9)
fig.subplots_adjust(bottom=.22)
registrar(fig,"15_reconstruccion_actualizada")
barras(categoria("Salud mental complementaria"),"desagregacion","valor",
       "Atenciones de salud registradas - Coclé","Atenciones","salud_mental")

# 4. viviendas
a=ipm.merge(ed,on="Corregimiento",how="outer",validate="one_to_one",indicator=True)
a["Viviendas afectadas"]=a[niveles].sum(axis=1,min_count=5)
v=a["Viviendas evaluadas"]
coherente=(a[niveles].notna().all(axis=1)&a[niveles].ge(0).all(axis=1)
           &a["Viviendas afectadas"].le(v))
a["IGD"]=np.nan
validos=coherente & v.gt(0)
a.loc[validos,"IGD"]=a.loc[validos,niveles].mul(pesos).sum(axis=1)/(5*v[validos])*100
a["Estado"]=np.select([a.IPM.isna(),v.isna(),v.eq(0),~coherente,v.lt(MIN_EVALUACIONES)],
    ["Sin IPM","Sin información EDAN","Sin evaluaciones","Revisar consistencia","Evaluación limitada"],
    default="Evaluaciones registradas")
i=a[a.Estado.eq("Evaluaciones registradas")&a.IPM.between(0,100)].copy()
e=a.loc[~a.index.isin(i.index)].copy()
i["Prioridad"]=PESO_POBREZA*i.IPM+PESO_DANOS*i.IGD
i=i.sort_values("Prioridad",ascending=False)
e=e.sort_values("IPM",ascending=False)
grupo="02_Resultados_Investigacion"
tabla(i.round(2),"prioridad_intervencion",grupo)
tabla(e.round(2),"prioridad_evaluacion",grupo)
tabla(a.round(2),"datos_integrados",grupo)
pearson=i.IPM.corr(i.IGD) if len(i)>=3 else np.nan
spearman=i.IPM.rank().corr(i.IGD.rank()) if len(i)>=3 else np.nan
tabla(pd.DataFrame({"Método":["Pearson","Spearman"],"Coeficiente":[pearson,spearman],"n":[len(i)]*2}),"correlacion",grupo)
resumen(i.IGD,"Gravedad de daños","Puntos")
resumen(i.Prioridad,"Prioridad de intervención","Puntos")

# Resultado 1: relación entre variables originales
fig,ax=plt.subplots(figsize=(12,8))
ax.scatter(i.IPM,i.IGD,s=90,color="#2878A0")
for _,r in i.iterrows():
    ax.annotate(r.Corregimiento,(r.IPM,r.IGD),xytext=(5,5),textcoords="offset points",fontsize=8)
if len(i)>=3 and i.IPM.nunique()>1:
    m,b=np.polyfit(i.IPM,i.IGD,1)
    x=np.linspace(i.IPM.min(),i.IPM.max(),100)
    ax.plot(x,m*x+b,"--",color="#D97706")
ax.set(title="Relación entre pobreza multidimensional y gravedad de daños - Penonomé",
       xlabel="IPM (%)",ylabel="Índice de gravedad de daños (0–100)",xlim=(0,105),ylim=(0,105))
ax.text(.02,.98,f"Pearson: {pearson:.3f} | Spearman: {spearman:.3f} | n={len(i)}",
        transform=ax.transAxes,va="top")
registrar(fig,"01_relacion_pobreza_danos",grupo)

# Resultado 2: dos paneles, sin comparar puntuaciones de naturaleza diferente
fig,(ax1,ax2)=plt.subplots(1,2,figsize=(17,9))
t=i.sort_values("Prioridad")
p=t.IPM*PESO_POBREZA
ax1.barh(t.Corregimiento,p,color="#2878A0",label="Pobreza")
b=ax1.barh(t.Corregimiento,t.IGD*PESO_DANOS,left=p,color="#D97706",label="Daños")
ax1.bar_label(b,labels=[f"{z:.1f}" for z in t.Prioridad],padding=3)
ax1.set(title="Prioridad de intervención",xlabel="Puntuación combinada (0–100)",xlim=(0,110))
ax1.legend()
t=e.dropna(subset=["IPM"]).sort_values("IPM")
b=ax2.barh(t.Corregimiento,t.IPM,color="#64748B")
ax2.bar_label(b,labels=[f"{r.IPM:g}% | {r['Estado']}" for _,r in t.iterrows()],padding=3,fontsize=8)
ax2.set(title="Prioridad de evaluación",xlabel="IPM (%) — sin puntuación de daños",xlim=(0,155))
fig.suptitle("Prioridades territoriales - Penonomé",fontsize=17)
registrar(fig,"02_prioridades_territoriales",grupo)

# 5. Estadística descriptiva y vista previa
tabla(pd.DataFrame(estadisticas).round(2),"estadistica_descriptiva","03_Estadistica_Descriptiva")
# df 
cob = categoria("Cobertura de la evaluación")
for numero, indicador in [(1,"Viviendas evaluadas"),(2,"Personas en las viviendas evaluadas")]:
    vista = cob.loc[cob.subcategoria.eq(indicador), ["subcategoria","valor"]].rename(columns={"subcategoria":"Indicador","valor":"Cantidad"})
    mostrar(f"{numero}. {indicador.upper()} - COCLÉ", vista)
    tabla(vista, f"terminal_{numero}")
sexo = edad.pivot(index="subcategoria",columns="desagregacion",values="valor").reset_index().rename(columns={"subcategoria":"Grupo de edad"})
sexo = sexo[["Grupo de edad","Hombres","Mujeres"]]
sexo.loc[len(sexo)] = ["Total",sexo.Hombres.sum(),sexo.Mujeres.sum()]
mostrar("3. DISTRIBUCIÓN POR EDAD Y SEXO - COCLÉ",sexo)
por_sexo = pd.DataFrame({"Sexo":["Hombres","Mujeres"],"Cantidad":[sexo.iloc[-1].Hombres,sexo.iloc[-1].Mujeres]})
por_sexo["Porcentaje (%)"] = por_sexo.Cantidad / por_sexo.Cantidad.sum()*100
mostrar("3.1 PORCENTAJE POR SEXO",por_sexo)
if sexo.iloc[-1].Hombres + sexo.iloc[-1].Mujeres != cob.loc[cob.subcategoria.eq("Personas en las viviendas evaluadas"),"valor"].sum():
    print("Nota: el total por edad y sexo difiere del total de cobertura; se conservan ambos registros.")
vista = ed[["Corregimiento","Viviendas evaluadas"]].sort_values("Viviendas evaluadas",ascending=False).copy()
vista["Corregimiento"] = vista.Corregimiento.replace({"Coclé":"Coclé (corregimiento)"})
vista["Porcentaje (%)"] = vista["Viviendas evaluadas"] / vista["Viviendas evaluadas"].sum()*100
vista.loc[len(vista)+100] = ["TOTAL",vista["Viviendas evaluadas"].sum(),100]
mostrar("4. VIVIENDAS EVALUADAS - PENONOMÉ",vista)
vista = ipm.sort_values("IPM",ascending=False).copy().rename(columns={"IPM":"IPM (%)"})
vista["Corregimiento"] = vista.Corregimiento.replace({"Coclé":"Coclé (corregimiento)"})
mostrar("5. POBREZA MULTIDIMENSIONAL - PENONOMÉ",vista)
infra = otras.loc[~otras.subcategoria.isin(emerg)&otras.unidad.eq("unidades"),["subcategoria","valor"]].rename(columns={"subcategoria":"Entidad o infraestructura","valor":"Cantidad"})
mostrar("6. ENTIDADES E INFRAESTRUCTURA AFECTADAS - COCLÉ",infra)
est = pd.DataFrame(estadisticas).round(2)
mostrar("7. ESTADÍSTICA DESCRIPTIVA - PENONOMÉ", est)
print(f"Nota: viviendas, personas e IPM: {len(ed)} corregimientos; gravedad y prioridad: {len(i)} en el análisis de intervención.")
print("El promedio del IPM es un promedio simple de corregimientos, no de habitantes.")
por_terminal = por.copy()
por_terminal.loc[len(por_terminal)] = ["Total general", por_terminal["Viviendas"].sum(), por_terminal["Porcentaje"].sum()]
mostrar("7.1 PORCENTAJES DE DAÑOS - PENONOMÉ", por_terminal.round(2))
print("\nCierra las ventanas para decidir si deseas guardar.")
# Eliminar las figuras solicitadas según su numeración original.
figuras_eliminar = {1, 2, 4, 5, 7, 8, 11}
graficas_conservar = []
for fig, nombre, grupo in graficas:
    if fig.number in figuras_eliminar:
        plt.close(fig)
    else:
        graficas_conservar.append((fig, nombre, grupo))
graficas = graficas_conservar
plt.show()
if input("¿Guardar gráficas y tablas? (s/n): ").strip().lower() in ("s","si","sí"):
    for fig,nombre,grupo in graficas:
        carpeta=SALIDA/grupo
        carpeta.mkdir(parents=True,exist_ok=True)
        fig.savefig(carpeta/(nombre+".png"),dpi=300,bbox_inches="tight")
    for datos,nombre,grupo in tablas:
        carpeta=SALIDA/grupo
        carpeta.mkdir(parents=True,exist_ok=True)
        datos.to_csv(carpeta/(nombre+".csv"),index=False,encoding="utf-8-sig")
    df.to_csv(SALIDA/"dataset_utilizado.csv",index=False,encoding="utf-8-sig")
    print("Guardado en:",SALIDA)
else:
    print("No se guardaron resultados.")
plt.close("all")
