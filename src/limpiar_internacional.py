"""Etapa 2 · Limpieza de las bases internacionales (HIBP, VCDB y CISA KEV).

Lee data/raw y guarda tablas limpias y en español en data/clean.
Uso:  python -m src.limpiar_internacional
"""
import json
import zipfile

import pandas as pd

from src.categorias import ACCIONES, DATOS_HIBP, NAICS
from src.config import ANIO_FIN, ANIO_INICIO, DATA_CLEAN, DATA_RAW, PAISES


def es_verdadero(serie):
    """VCDB guarda sus banderas como texto 'True'/'False'."""
    return serie.astype(str).str.lower().eq("true")


# ------------------------------------------------------------------ HIBP
def limpiar_hibp():
    """Una fila por brecha: año, cuentas expuestas y tipos de datos expuestos."""
    brechas = pd.DataFrame(json.loads((DATA_RAW / "hibp_breaches.json").read_text()))
    brechas["fecha"] = pd.to_datetime(brechas["BreachDate"], errors="coerce")
    brechas["anio"] = brechas["fecha"].dt.year
    brechas = brechas.drop_duplicates(subset="Name")

    for clase, nombre in DATOS_HIBP.items():
        brechas[nombre] = brechas["DataClasses"].apply(lambda datos, c=clase: c in datos)

    limpia = brechas.rename(columns={"Title": "brecha", "PwnCount": "cuentas",
                                     "Domain": "dominio", "IsVerified": "verificada"})
    columnas = ["brecha", "dominio", "fecha", "anio", "cuentas", "verificada"] + list(DATOS_HIBP.values())
    limpia = limpia[columnas]
    limpia.to_csv(DATA_CLEAN / "hibp_brechas.csv", index=False)
    return limpia


# ------------------------------------------------------------------ VCDB
def leer_vcdb():
    with zipfile.ZipFile(DATA_RAW / "vcdb.csv.zip") as archivo:
        nombre = [n for n in archivo.namelist() if n.endswith(".csv")][0]
        with archivo.open(nombre) as csv:
            return pd.read_csv(csv, low_memory=False)


def limpiar_vcdb():
    """Una fila por incidente confirmado: año, sector, país, tipo de ataque y si es de MOVEit."""
    vcdb = leer_vcdb()
    datos = pd.DataFrame({
        "id": vcdb["incident_id"],
        "anio": pd.to_numeric(vcdb["timeline.incident.year"], errors="coerce"),
        "sector": pd.to_numeric(vcdb["victim.industry2"], errors="coerce").map(NAICS).fillna("Desconocido"),
        "confirmado": es_verdadero(vcdb["security_incident.Confirmed"]),
        "moveit": vcdb["summary"].fillna("").str.contains("MOVEit", case=False),
        "ransomware": es_verdadero(vcdb["action.malware.variety.Ransomware"]),
        "phishing": es_verdadero(vcdb["action.social.variety.Phishing"]),
        "credenciales_robadas": es_verdadero(vcdb["action.hacking.variety.Use of stolen creds"]),
    })

    # Tipo de ataque: una columna por acción (un incidente puede tener varias).
    for clave, nombre in ACCIONES.items():
        columnas = [c for c in vcdb.columns if c.startswith(f"action.{clave}.variety.")]
        datos[nombre] = vcdb[columnas].apply(es_verdadero).any(axis=1)

    # País de la víctima: nos interesa marcar a Latinoamérica.
    datos["pais"] = "Otro"
    for codigo, pais in PAISES.items():
        columna = f"victim.country.{codigo}"
        if columna in vcdb:
            datos.loc[es_verdadero(vcdb[columna]), "pais"] = pais
    datos["latam"] = datos["pais"] != "Otro"

    datos = datos.drop_duplicates(subset="id")
    datos = datos[datos["confirmado"] & datos["anio"].between(ANIO_INICIO, ANIO_FIN)]
    datos["anio"] = datos["anio"].astype(int)
    datos.to_csv(DATA_CLEAN / "vcdb_incidentes.csv", index=False)
    return datos


# ------------------------------------------------------------------ KEV
def limpiar_kev():
    """Una fila por vulnerabilidad explotada: fabricante, producto, año y uso en ransomware."""
    kev = pd.DataFrame(json.loads((DATA_RAW / "cisa_kev.json").read_text())["vulnerabilities"])
    limpia = pd.DataFrame({
        "cve": kev["cveID"],
        "fabricante": kev["vendorProject"].str.strip(),
        "producto": kev["product"].str.strip(),
        "vulnerabilidad": kev["vulnerabilityName"],
        "fecha": pd.to_datetime(kev["dateAdded"], errors="coerce"),
        "usada_en_ransomware": kev["knownRansomwareCampaignUse"].eq("Known"),
    })
    limpia["anio"] = limpia["fecha"].dt.year
    limpia = limpia.drop_duplicates(subset="cve")
    limpia.to_csv(DATA_CLEAN / "kev_vulnerabilidades.csv", index=False)
    return limpia


if __name__ == "__main__":
    print("HIBP:", len(limpiar_hibp()), "brechas")
    v = limpiar_vcdb()
    print("VCDB:", len(v), "incidentes confirmados;", int(v["latam"].sum()), "de Latinoamérica")
    print("KEV:", len(limpiar_kev()), "vulnerabilidades")
