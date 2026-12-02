# BreachWatch
Radar de ciberataques y filtraciones de datos en empresas de Latinoamérica

Curso: Samsung Innovation Campus – Módulo de Python (Ecuador 2026)  
Sección: EC-B · Grupo: **Gitters**

---

## 👥 Integrantes del Grupo
- Luis Simbaña (líder)
- Bryan Ortiz
- David Pilaguano
- David Tapia
- Johan Untuña

---

## 📝 Descripción del Proyecto

### Planteamiento
Las empresas de Latinoamérica reciben cada vez más ciberataques, pero la información para entender ese riesgo está dispersa: cada país la publica a su manera (informes en PDF de sus organismos, tableros que no se pueden descargar, noticias) y las bases abiertas más completas son internacionales, en inglés y casi sin casos de la región. De los incidentes confirmados de la VERIS Community Database entre 2015 y 2025, menos del 1 % son de Latinoamérica.

El problema es costoso: según IBM, una filtración de datos en la región costó en promedio USD 2,51 millones en 2025 y tardó 316 días en contenerse, y Kaspersky ubicó a Latinoamérica como la región con mayor proporción de organizaciones afectadas por ransomware ese año (8,13 %).

### Objetivo general
Construir un prototipo en Python que reúna, limpie y analice datos públicos de ciberataques y filtraciones de Latinoamérica, y los presente en un tablero interactivo en español que permita a una empresa identificar los ataques que más afectan a su sector.

### Objetivos específicos
1. Recopilar datos de fuentes públicas: ransomware.live (8 países de la región), VERIS Community Database, Have I Been Pwned, CISA KEV y las cifras de los organismos de ciberseguridad de la región.
2. Limpiar y homologar los datos con un diccionario único de categorías en español.
3. Analizar qué países, sectores, técnicas y datos expuestos predominan y cómo cambian por año.
4. Mostrar los resultados en un tablero con filtros por país, año y sector, con la fuente de cada cifra y un aviso de limitaciones.

### Resultado
- **`main.ipynb`**: el análisis completo, paso a paso, con tablas y gráficos.
- **`app.py`**: tablero interactivo en Streamlit con cuatro pestañas: ransomware en Latinoamérica (filtros por país, año y sector), referencia internacional, organismos de la región, y fuentes y límites.
- **`graphs/`**: los gráficos del análisis, listos para el informe y la presentación.

Principales hallazgos:
1. Brasil concentra la mayoría de víctimas de ransomware anunciadas en la región, y los sectores más golpeados son servicios profesionales, manufactura y tecnología.
2. Las bases internacionales casi no incluyen a Latinoamérica: ese es el vacío que atiende el proyecto.
3. El pico de 2023 en VCDB no es un aumento real: casi todo viene de una sola campaña (MOVEit).
4. En las filtraciones casi siempre se expone el correo, y en dos de cada tres brechas también la contraseña.

---

## ⚙️ Instrucciones de Instalación y Ejecución

### Requisitos
- Python 3.13+
- Librerías: incluidas en `requirements.txt`
- Jupyter Notebook o VS Code con la extensión de Jupyter

### 🪜 Pasos de Ejecución

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/fundestpuente/SIC26-BreachWatch-analisis-de-ciberataques-y-filtraciones-de-datos-en-empresas.git
   cd SIC26-BreachWatch-analisis-de-ciberataques-y-filtraciones-de-datos-en-empresas
   ```

2. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```

3. Descargar los datos de ransomware.live (no se suben al repositorio porque traen nombres de empresas; tarda unos 8 minutos por el límite de la API):
   ```bash
   python -m src.descargar ransomware
   ```

4. Limpiar, analizar y generar los gráficos:
   ```bash
   python -m src.pipeline
   ```

5. Abrir el notebook principal:
   ```bash
   jupyter notebook main.ipynb
   ```

6. Abrir el tablero:
   ```bash
   streamlit run app.py
   ```

---

## 📂 Estructura del Código
```
BreachWatch/
│
├── data/
│   ├── raw/                     # Datos tal como se descargan
│   │   ├── vcdb.csv.zip         # VERIS Community Database (comprimida)
│   │   ├── hibp_breaches.json   # Have I Been Pwned
│   │   ├── cisa_kev.json        # CISA Known Exploited Vulnerabilities
│   │   └── ransomware_live/     # Por país (no se publica, ver .gitignore)
│   ├── clean/                   # Tablas limpias y en español
│   └── manual/
│       └── cifras_organismos.csv  # Cifras de los organismos de la región
│
├── graphs/                      # Gráficos generados automáticamente
│
├── src/
│   ├── config.py                # Rutas, países y colores
│   ├── categorias.py            # Diccionario único de categorías en español
│   ├── descargar.py             # Etapa 1: recolección
│   ├── limpiar_internacional.py # Etapa 2: limpieza de HIBP, VCDB y KEV
│   ├── limpiar_ransomware.py    # Etapa 2: limpieza de ransomware.live
│   ├── analisis.py              # Etapa 3: indicadores y gráficos
│   └── pipeline.py              # Corre todo el flujo
│
├── app.py                       # Etapa 4: tablero en Streamlit
├── main.ipynb                   # Notebook principal del proyecto
├── requirements.txt             # Dependencias del entorno
├── .gitignore
└── README.md
```

---

## ✅ Herramientas Implementadas
- Lenguaje: Python 3.13+
- Librerías del módulo: pandas, numpy, matplotlib, seaborn
- Investigación propia: Plotly y Streamlit (tablero interactivo), requests (descarga de datos)
- Otras herramientas: Jupyter Notebook / VS Code, Git + GitHub

---

## 🌱 Impacto del Proyecto
- **Social:** convierte información técnica, dispersa y en inglés en datos que cualquier persona entiende en español, y muestra qué datos personales se pierden en las filtraciones.
- **Financiero:** ayuda a una empresa a decidir qué proteger primero según los ataques que más golpean a su sector.
- **Ciencia abierta:** código, diccionario de categorías y fuentes documentados para que otros repitan el análisis o sumen países.

**Uso responsable:** solo se usan datos públicos y se muestran cifras agregadas, sin nombres de empresas ni datos personales. Las víctimas de ransomware.live son anuncios de grupos criminales, no confirmados por las empresas. El proyecto no realiza escaneos ni pruebas sobre sistemas de terceros.

**Límites:** solo se cuenta lo que se hizo público, la cobertura es desigual entre países y ningún dato indica qué ataques usaron inteligencia artificial.

## 📚 Fuentes
- ransomware.live — https://www.ransomware.live
- VERIS Community Database — https://github.com/vz-risk/VCDB
- Have I Been Pwned (CC BY 4.0) — https://haveibeenpwned.com
- CISA Known Exploited Vulnerabilities — https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- ColCERT, CERT.ar, ANCI, CERTuy y EcuCERT (ver `data/manual/cifras_organismos.csv`)
