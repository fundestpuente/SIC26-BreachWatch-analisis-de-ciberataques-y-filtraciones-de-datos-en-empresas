"""Etapa 1 · Recolección de datos públicos.

Descarga las fuentes que publican datos abiertos y los guarda en data/raw:
- Have I Been Pwned: lista de brechas (licencia CC BY 4.0, hay que citarla).
- CISA KEV: catálogo de vulnerabilidades explotadas.
- VERIS Community Database (VCDB): incidentes con sector y tipo de ataque.
- ransomware.live: víctimas de ransomware anunciadas. Se descarga el archivo
  completo en una sola consulta y se guardan solo los países de la región.

Uso:  python -m src.descargar            (descarga todo)
      python -m src.descargar ransomware (solo ransomware.live)
"""
import json
import sys

import requests

from src.config import DATA_RAW, PAISES

FUENTES = {
    "hibp_breaches.json": "https://haveibeenpwned.com/api/v3/breaches",
    "cisa_kev.json": "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json",
    "vcdb.csv.zip": "https://github.com/vz-risk/VCDB/raw/master/data/csv/vcdb.csv.zip",
}
ARCHIVO_RANSOMWARE = "https://data.ransomware.live/victims.json"
CABECERAS = {"User-Agent": "BreachWatch-SIC2026 (proyecto academico)"}


def descargar_archivo(nombre, url):
    """Descarga una fuente y la guarda en data/raw con el nombre indicado."""
    respuesta = requests.get(url, headers=CABECERAS, timeout=120)
    respuesta.raise_for_status()
    (DATA_RAW / nombre).write_bytes(respuesta.content)
    print(f"OK  {nombre}: {len(respuesta.content) / 1e6:.1f} MB")


def descargar_internacionales():
    for nombre, url in FUENTES.items():
        try:
            descargar_archivo(nombre, url)
        except requests.RequestException as error:
            print(f"ERROR {nombre}: {error}. Se usará la copia que ya está en data/raw.")


def descargar_ransomware():
    """Descarga todas las víctimas en una consulta y guarda un archivo por país de la región.

    Se usa el archivo completo en vez de la API por país porque la API solo
    permite una consulta por minuto y responde con error si se consulta seguido.
    """
    carpeta = DATA_RAW / "ransomware_live"
    carpeta.mkdir(exist_ok=True)
    try:
        respuesta = requests.get(ARCHIVO_RANSOMWARE, headers=CABECERAS, timeout=300)
        respuesta.raise_for_status()
    except requests.RequestException as error:
        print(f"ERROR ransomware.live: {error}. Espera unos minutos y vuelve a intentar; "
              "mientras tanto se usan los archivos que ya están en data/raw/ransomware_live.")
        return
    victimas = respuesta.json()
    for codigo in PAISES:
        del_pais = [v for v in victimas if v.get("country") == codigo]
        (carpeta / f"{codigo}.json").write_text(json.dumps(del_pais, ensure_ascii=False))
        print(f"OK  ransomware_live/{codigo}.json: {len(del_pais)} víctimas")


if __name__ == "__main__":
    if "ransomware" not in sys.argv:
        descargar_internacionales()
    descargar_ransomware()
