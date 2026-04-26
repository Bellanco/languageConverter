"""
Utilidades para procesamiento de texto
"""

import html
import re


def raw_text_of(element):
    """Extrae texto sin procesar de un elemento BeautifulSoup."""
    if element is None:
        return None
    return element.get_text(strip=True)


def clean_text(text):
    """
    Limpia y normaliza texto.
    - Desescapa caracteres HTML
    - Normaliza espacios
    - Estandariza comillas
    """
    if not text:
        return None
    
    text = html.unescape(text)
    text = re.sub(r'\s+', ' ', text).strip()
    text = text.replace('"', '"').replace('"', '"')
    text = text.replace("'", "'").replace("'", "'")
    
    return text if text else None


def expand_dialect_markers(text, dialect_map):
    """
    Expande marcadores de dialectos si es necesario.
    Ej: [L] → (Lagarteiru)
    """
    if not text or not dialect_map:
        return text
    
    for code, full_name in dialect_map.items():
        text = re.sub(r'\[' + code + r'\]', f'({full_name})', text)
    
    return text


def remove_duplicate_dialects(dialects_str):
    """
    Elimina dialectos duplicados preservando orden.
    Ej: "LMVLMV" → "LMV"
    """
    if not dialects_str:
        return None
    
    seen = set()
    result = ""
    
    for char in dialects_str:
        if char not in seen:
            result += char
            seen.add(char)
    
    return result if result else None


def is_valid_dialect(dialects_str):
    """Verifica si dialects solo contiene L, M, V válidos."""
    if not dialects_str:
        return False
    
    return all(c in "LMV" for c in dialects_str)
