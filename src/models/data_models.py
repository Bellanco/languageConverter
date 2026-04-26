"""
Modelos de datos para diccionarios A FALA
"""

from dataclasses import dataclass
from typing import Optional, List, Dict, Any


@dataclass
class Translation:
    """Modelo de traducción individual"""
    translation: str
    dialects: Optional[str] = None


@dataclass
class WordEntry:
    """
    Entrada de palabra con array de traducciones
    Estructura unificada: translations siempre es array
    """
    id: str
    word: str
    grammaticalInfo: Optional[str] = None
    translations: Optional[List[Dict[str, Any]]] = None
    definitions: Optional[List[str]] = None


@dataclass
class ReverseWordEntry:
    """
    Entrada de palabra inversa también con array de traducciones
    Estructura idéntica a WordEntry para consistencia
    """
    id: str
    word: str
    grammaticalInfo: Optional[str] = None
    translations: Optional[List[Dict[str, Any]]] = None
    definitions: Optional[List[str]] = None
