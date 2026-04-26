#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Conversor XHTML → JSON | A FALA Dictionary
Módulo de utilidades de limpieza y procesamiento de texto
"""

import re
import html
from typing import Optional


def raw_text_of(el) -> Optional[str]:
    """Extrae texto plano de un elemento BeautifulSoup."""
    if el is None:
        return None
    return el.get_text(separator=" ", strip=True)


def clean_text(s: Optional[str]) -> Optional[str]:
    """
    Limpia y normaliza texto:
    - Decodifica entidades HTML
    - Elimina tags HTML residuales
    - Normaliza espacios
    - Preserva caracteres especiales (UTF-8)
    """
    if s is None:
        return None
    
    s = html.unescape(s)
    s = re.sub(r'<[^>]+>', ' ', s)
    s = re.sub(r'\s+', ' ', s)
    s = s.strip()
    
    # Quita comillas envolventes
    if len(s) >= 2 and ((s[0] == '"' and s[-1] == '"') or (s[0] == "'" and s[-1] == "'")):
        s = s[1:-1].strip()
    
    return s if s else None


def expand_dialect_markers(text: Optional[str], dialect_map: dict) -> Optional[str]:
    """
    Expande marcadores dialectales:
    - [L] → (Lagarteiru)
    - Tokens aislados L/M/V → nombres completos
    """
    if not text:
        return text
    
    # Corchetes con código → paréntesis con nombre
    def replace_bracket(match):
        code = match.group(1)
        return f"({dialect_map.get(code, code)})"
    
    t = re.sub(r'\[([LMV])\]', replace_bracket, text)
    
    # Reemplaza tokens L/M/V aislados
    for code, name in dialect_map.items():
        t = re.sub(r'(?<!\w)' + code + r'(?!\w)', name, t)
    
    return t


def validate_abbreviation(token: str, abbrev_map: dict) -> bool:
    """
    Valida si una abreviatura (con punto) es conocida.
    Retorna False si es desconocida, True si es válida o no es abreviatura.
    """
    if token.endswith('.'):
        return token.lower() in abbrev_map
    return True


def note_is_valid_and_clean(raw_note: Optional[str], dialect_map: dict, abbrev_map: dict) -> Optional[str]:
    """
    Valida y limpia notas:
    1. Limpia HTML y escapes
    2. Verifica abreviaturas conocidas
    3. Expande marcadores dialectales
    """
    if not raw_note:
        return None
    
    note = clean_text(raw_note)
    if not note:
        return None
    
    # Busca tokens tipo abreviatura
    abbrev_pattern = re.compile(r'\b[\w\.]{2,}\b')
    tokens = abbrev_pattern.findall(note)
    
    # Si hay abreviatura desconocida → descartar nota
    for token in tokens:
        if not validate_abbreviation(token, abbrev_map):
            return None
    
    # Expande dialectos
    note = expand_dialect_markers(note, dialect_map)
    
    return note
