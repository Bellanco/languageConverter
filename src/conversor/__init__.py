"""
Módulo de conversión XHTML → JSON
Convierte diccionarios XHTML a formato JSON bidireccional con consolidación de duplicados
"""

from .converter import (
    extract_entries_bidirectional,
    consolidate_entries_normal,
    consolidate_entries_reverse,
    convert_xhtml_to_json,
)

__all__ = [
    'extract_entries_bidirectional',
    'consolidate_entries_normal',
    'consolidate_entries_reverse',
    'convert_xhtml_to_json',
]
