"""Corre todo el flujo: limpieza -> análisis -> gráficos.

Uso:  python -m src.pipeline
(Para volver a descargar los datos desde las fuentes: python -m src.descargar)
"""
from src.analisis import cargar, generar_graficos, resumen
from src.limpiar_internacional import limpiar_hibp, limpiar_kev, limpiar_vcdb
from src.limpiar_ransomware import limpiar_ransomware


def main():
    print("1/3 Limpiando datos...")
    limpiar_hibp()
    limpiar_vcdb()
    limpiar_kev()
    limpiar_ransomware()

    print("2/3 Analizando...")
    datos = cargar()
    for clave, valor in resumen(datos).items():
        print(f"   {clave}: {valor}")

    print("3/3 Generando gráficos...")
    for nombre in generar_graficos(datos):
        print("   graphs/" + nombre)


if __name__ == "__main__":
    main()
