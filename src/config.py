"""Rutas y parámetros compartidos por todo el proyecto."""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DATA_RAW = RAIZ / "data" / "raw"
DATA_CLEAN = RAIZ / "data" / "clean"
DATA_MANUAL = RAIZ / "data" / "manual"
GRAFICOS = RAIZ / "graphs"

for carpeta in (DATA_RAW, DATA_CLEAN, DATA_MANUAL, GRAFICOS):
    carpeta.mkdir(parents=True, exist_ok=True)

# Países de Latinoamérica que analiza el proyecto (código ISO de 2 letras).
PAISES = {
    "BR": "Brasil",
    "MX": "México",
    "AR": "Argentina",
    "CO": "Colombia",
    "CL": "Chile",
    "PE": "Perú",
    "EC": "Ecuador",
    "UY": "Uruguay",
}

# Periodo de análisis para las series por año.
ANIO_INICIO, ANIO_FIN = 2015, 2025

# Colores del proyecto (gráficos y tablero).
AZUL, ROJO, AMARILLO, GRIS = "#1428a0", "#d64545", "#e0a020", "#9aa3b2"
