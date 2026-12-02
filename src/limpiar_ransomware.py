"""Etapa 2 · Limpieza de ransomware.live por país.

ransomware.live recopila los anuncios que publican los propios grupos de
ransomware. Son afirmaciones de criminales que la empresa no ha confirmado,
por eso aquí se eliminan nombres, sitios web y descripciones: solo se
conservan país, sector, grupo y fecha, para mostrar resultados agregados.

Uso:  python -m src.limpiar_ransomware
"""
import json

import pandas as pd

from src.categorias import sector_ransomware
from src.config import DATA_CLEAN, DATA_RAW, PAISES


def limpiar_ransomware():
    filas = []
    for codigo, pais in PAISES.items():
        archivo = DATA_RAW / "ransomware_live" / f"{codigo}.json"
        if not archivo.exists():
            print(f"Falta {archivo.name}: ejecuta python -m src.descargar ransomware")
            continue
        for victima in json.loads(archivo.read_text()):
            filas.append({
                "pais": pais,
                "fecha": victima.get("discovered") or victima.get("published"),
                "grupo": victima.get("group_name"),
                "sector_original": victima.get("activity"),
            })

    datos = pd.DataFrame(filas)
    datos["fecha"] = pd.to_datetime(datos["fecha"], errors="coerce", utc=True).dt.tz_localize(None)
    datos["anio"] = datos["fecha"].dt.year
    datos["sector"] = datos["sector_original"].apply(sector_ransomware)
    datos["grupo"] = datos["grupo"].fillna("desconocido").str.lower()
    datos = datos.dropna(subset=["fecha"]).drop_duplicates()
    datos["anio"] = datos["anio"].astype(int)
    datos = datos[["pais", "fecha", "anio", "sector", "grupo"]].sort_values("fecha")
    datos.to_csv(DATA_CLEAN / "ransomware_latam.csv", index=False)
    return datos


if __name__ == "__main__":
    r = limpiar_ransomware()
    print(len(r), "víctimas anunciadas en", r["pais"].nunique(), "países")
    print(r["pais"].value_counts())
