"""Diccionario único de categorías en español.

Cada fuente usa sus propias etiquetas (y casi todas en inglés). Aquí se
traducen y se unifican para poder mostrarlas juntas en el tablero.
"""

# Sector de la víctima en VCDB (código NAICS de 2 dígitos) -> sector en español.
NAICS = {
    0: "Desconocido", 11: "Agricultura", 21: "Minería", 22: "Servicios públicos",
    23: "Construcción", 31: "Manufactura", 32: "Manufactura", 33: "Manufactura",
    42: "Comercio", 44: "Comercio", 45: "Comercio",
    48: "Transporte y logística", 49: "Transporte y logística",
    51: "Tecnología y telecomunicaciones", 52: "Finanzas y seguros",
    53: "Inmobiliario", 54: "Servicios profesionales", 55: "Servicios profesionales",
    56: "Servicios profesionales", 61: "Educación", 62: "Salud",
    71: "Turismo y entretenimiento", 72: "Turismo y entretenimiento",
    81: "Otros servicios", 92: "Gobierno",
}

# Sector que publica ransomware.live (campo "activity") -> sector en español.
SECTOR_RANSOMWARE = {
    "Agriculture and Food Production": "Agricultura",
    "Agriculture": "Agricultura",
    "Business Services": "Servicios profesionales",
    "Professional Services": "Servicios profesionales",
    "Consumer Services": "Otros servicios",
    "Construction": "Construcción",
    "Education": "Educación",
    "Energy": "Energía",
    "Financial Services": "Finanzas y seguros",
    "Government": "Gobierno",
    "Public Sector": "Gobierno",
    "Healthcare": "Salud",
    "Hospitality": "Turismo y entretenimiento",
    "Hospitality and Tourism": "Turismo y entretenimiento",
    "Manufacturing": "Manufactura",
    "Retail": "Comercio",
    "Retail & E-Commerce": "Comercio",
    "Government & Defense": "Gobierno",
    "Energy & Utilities": "Energía",
    "Technology": "Tecnología y telecomunicaciones",
    "Telecommunication": "Tecnología y telecomunicaciones",
    "Transportation/Logistics": "Transporte y logística",
    "Transportation": "Transporte y logística",
    "Logistics": "Transporte y logística",
    "Media & Internet": "Tecnología y telecomunicaciones",
    "Real Estate": "Inmobiliario",
    "Not Found": "Desconocido",
    "Other": "Otros servicios",
}

# Tipo de acción en VCDB -> tipo de ataque en español.
ACCIONES = {
    "hacking": "Hacking",
    "malware": "Malware",
    "social": "Ingeniería social",
    "misuse": "Mal uso interno",
    "error": "Error humano",
    "physical": "Físico",
    "environmental": "Ambiental",
}

# Datos expuestos más comunes en Have I Been Pwned -> español.
DATOS_HIBP = {
    "Email addresses": "Correos electrónicos",
    "Passwords": "Contraseñas",
    "Names": "Nombres",
    "Usernames": "Nombres de usuario",
    "IP addresses": "Direcciones IP",
    "Phone numbers": "Teléfonos",
    "Dates of birth": "Fechas de nacimiento",
    "Physical addresses": "Direcciones físicas",
    "Genders": "Género",
    "Geographic locations": "Ubicación",
    "Job titles": "Cargos laborales",
    "Employers": "Empleadores",
    "Credit cards": "Tarjetas de crédito",
    "Bank account numbers": "Cuentas bancarias",
    "Website activity": "Actividad en sitios web",
    "Social media profiles": "Perfiles de redes sociales",
    "Purchases": "Compras",
    "Partial credit card data": "Datos parciales de tarjeta",
    "Government issued IDs": "Documentos de identidad",
    "Device information": "Información del dispositivo",
}


def sector_ransomware(valor):
    """Traduce el sector de ransomware.live; lo desconocido queda como 'Otros servicios'."""
    if not isinstance(valor, str) or not valor.strip():
        return "Desconocido"
    return SECTOR_RANSOMWARE.get(valor.strip(), "Otros servicios")
