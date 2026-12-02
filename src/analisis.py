"""Etapa 3 · Análisis descriptivo y gráficos.

Lee las tablas limpias de data/clean, calcula los indicadores del proyecto
y guarda los gráficos en graphs/. Lo usan el notebook y el tablero.
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from src.categorias import ACCIONES, DATOS_HIBP
from src.config import AMARILLO, AZUL, DATA_CLEAN, DATA_MANUAL, GRAFICOS, GRIS, ROJO

sns.set_theme(style="whitegrid", font_scale=0.95)
plt.rcParams.update({"figure.dpi": 130, "axes.spines.top": False, "axes.spines.right": False})


# ------------------------------------------------------------------ carga
def cargar():
    """Devuelve un diccionario con todas las tablas limpias."""
    return {
        "hibp": pd.read_csv(DATA_CLEAN / "hibp_brechas.csv", parse_dates=["fecha"]),
        "vcdb": pd.read_csv(DATA_CLEAN / "vcdb_incidentes.csv"),
        "kev": pd.read_csv(DATA_CLEAN / "kev_vulnerabilidades.csv", parse_dates=["fecha"]),
        "ransomware": pd.read_csv(DATA_CLEAN / "ransomware_latam.csv", parse_dates=["fecha"]),
        "organismos": pd.read_csv(DATA_MANUAL / "cifras_organismos.csv"),
    }


# ------------------------------------------------------------------ indicadores
def ransomware_por_pais(r):
    return r["pais"].value_counts().rename_axis("pais").reset_index(name="victimas")


def ransomware_por_anio(r, desde=2020):
    t = r[r["anio"] >= desde].groupby(["anio", "pais"]).size().unstack(fill_value=0)
    return t


def ransomware_por_sector(r, top=10):
    s = r[r["sector"] != "Desconocido"]["sector"].value_counts().head(top)
    return s.rename_axis("sector").reset_index(name="victimas")


def grupos_mas_activos(r, top=8):
    return r["grupo"].value_counts().head(top).rename_axis("grupo").reset_index(name="victimas")


def vcdb_por_anio(v):
    t = v.groupby("anio").agg(total=("id", "size"), moveit=("moveit", "sum"))
    t["otros"] = t["total"] - t["moveit"]
    return t


def vcdb_sectores(v, top=10):
    s = v[(~v["moveit"]) & (v["sector"] != "Desconocido")]["sector"].value_counts().head(top)
    return s.rename_axis("sector").reset_index(name="incidentes")


def vcdb_tendencia(v):
    sin = v[~v["moveit"]]
    t = sin.groupby("anio")[["ransomware", "phishing", "credenciales_robadas"]].mean() * 100
    return t.round(1)


def hibp_por_anio(h, desde=2015, hasta=2025):
    ok = h[h["anio"].between(desde, hasta)]
    t = ok.groupby("anio").agg(brechas=("brecha", "size"), cuentas=("cuentas", "sum"),
                               con_contrasenas=("Contraseñas", "mean"))
    t["millones_cuentas"] = (t["cuentas"] / 1e6).round(1)
    t["con_contrasenas"] = (t["con_contrasenas"] * 100).round(1)
    return t


def hibp_datos_expuestos(h, top=10):
    pct = h[list(DATOS_HIBP.values())].mean().mul(100).sort_values(ascending=False).head(top)
    return pct.round(1).rename_axis("dato").reset_index(name="pct_brechas")


def kev_fabricantes(k, top=10):
    return k["fabricante"].value_counts().head(top).rename_axis("fabricante").reset_index(name="vulnerabilidades")


def resumen(d):
    """Cifras clave para el informe, el pitch y el tablero."""
    v, h, k, r = d["vcdb"], d["hibp"], d["kev"], d["ransomware"]
    a2023 = v[v["anio"] == 2023]
    return {
        "victimas_ransomware_latam": len(r),
        "paises_ransomware": r["pais"].nunique(),
        "pais_mas_afectado": r["pais"].value_counts().idxmax(),
        "sector_mas_afectado_latam": r[r["sector"] != "Desconocido"]["sector"].value_counts().idxmax(),
        "grupo_mas_activo": r["grupo"].value_counts().idxmax(),
        "incidentes_vcdb": len(v),
        "incidentes_vcdb_latam": int(v["latam"].sum()),
        "pct_vcdb_latam": round(v["latam"].mean() * 100, 2),
        "incidentes_2023": len(a2023),
        "incidentes_2023_moveit": int(a2023["moveit"].sum()),
        "brechas_hibp": len(h),
        "cuentas_hibp_millones": round(h["cuentas"].sum() / 1e6),
        "pct_brechas_con_contrasenas": round(h["Contraseñas"].mean() * 100, 1),
        "vulnerabilidades_kev": len(k),
        "kev_usadas_en_ransomware": int(k["usada_en_ransomware"].sum()),
    }


# ------------------------------------------------------------------ gráficos
def _guardar(nombre):
    plt.tight_layout()
    plt.savefig(GRAFICOS / nombre)
    plt.close()


def generar_graficos(d):
    r, v, h, k = d["ransomware"], d["vcdb"], d["hibp"], d["kev"]

    # 1. Víctimas de ransomware por país
    fig, ax = plt.subplots(figsize=(8, 4.2))
    rp = ransomware_por_pais(r)
    sns.barplot(data=rp, y="pais", x="victimas", color=AZUL, ax=ax)
    ax.set(title="Víctimas de ransomware anunciadas por país (ransomware.live)", xlabel="Víctimas", ylabel="")
    _guardar("01_ransomware_por_pais.png")

    # 2. Evolución por año
    fig, ax = plt.subplots(figsize=(8, 4.2))
    ransomware_por_anio(r).plot(ax=ax, marker="o")
    ax.set(title="Víctimas de ransomware por año en Latinoamérica", xlabel="", ylabel="Víctimas")
    ax.legend(ncol=4, fontsize=8)
    _guardar("02_ransomware_por_anio.png")

    # 3. Sectores más afectados por ransomware en la región
    fig, ax = plt.subplots(figsize=(8, 4.2))
    sns.barplot(data=ransomware_por_sector(r), y="sector", x="victimas", color=ROJO, ax=ax)
    ax.set(title="Sectores más afectados por ransomware en Latinoamérica", xlabel="Víctimas", ylabel="")
    _guardar("03_ransomware_por_sector.png")

    # 4. VCDB: incidentes por año con la campaña MOVEit resaltada
    t = vcdb_por_anio(v)
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(t.index, t["otros"], color=AZUL, label="Otros incidentes")
    ax.bar(t.index, t["moveit"], bottom=t["otros"], color=ROJO, label="Campaña MOVEit")
    ax.set(title="VCDB: incidentes confirmados por año (referencia internacional)", xlabel="")
    ax.set_xticks(t.index)
    ax.legend()
    _guardar("04_vcdb_por_anio_moveit.png")

    # 5. VCDB: tendencia de métodos
    fig, ax = plt.subplots(figsize=(8, 4))
    tend = vcdb_tendencia(v)
    for col, nombre, color in [("ransomware", "Ransomware", ROJO), ("phishing", "Phishing", AZUL),
                               ("credenciales_robadas", "Credenciales robadas", AMARILLO)]:
        ax.plot(tend.index, tend[col], marker="o", label=nombre, color=color)
    ax.set(title="Métodos de ataque por año (VCDB, sin MOVEit)", ylabel="% de incidentes del año", xlabel="")
    ax.legend()
    _guardar("05_vcdb_metodos.png")

    # 6. HIBP: datos expuestos
    fig, ax = plt.subplots(figsize=(8, 4.2))
    sns.barplot(data=hibp_datos_expuestos(h), y="dato", x="pct_brechas", color=AZUL, ax=ax)
    ax.set(title="Datos que se exponen en las brechas (Have I Been Pwned)", xlabel="% de brechas", ylabel="")
    _guardar("06_hibp_datos_expuestos.png")

    # 7. KEV: fabricantes
    fig, ax = plt.subplots(figsize=(8, 4.2))
    sns.barplot(data=kev_fabricantes(k), y="fabricante", x="vulnerabilidades", color=GRIS, ax=ax)
    ax.set(title="Fabricantes con más vulnerabilidades explotadas (CISA KEV)", xlabel="Vulnerabilidades", ylabel="")
    _guardar("07_kev_fabricantes.png")

    return sorted(p.name for p in GRAFICOS.glob("*.png"))
