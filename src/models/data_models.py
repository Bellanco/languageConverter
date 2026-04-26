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
    Entrada de palabra Fala→Español
    Puede tener una traducción simple o múltiples traducciones
    """
    id: str
    word: str
    dialects: Optional[str] = None
    grammaticalInfo: Optional[str] = None
    translation: Optional[str] = None
    translations: Optional[List[Dict[str, Any]]] = None
    definitions: Optional[List[str]] = None


@dataclass
class ReverseWordEntry:
    """
    Entrada de palabra Español→Fala
    Siempre tiene array de traducciones
    """
    id: str
    word: str
    grammaticalInfo: Optional[str] = None
    translations: List[Dict[str, Any]]
