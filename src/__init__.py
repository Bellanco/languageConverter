#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
A FALA Dictionary Converter
Herramienta profesional para convertir diccionarios XHTML a JSON bidireccional
"""

__version__ = "2.0.0"
__author__ = "Bella"
__description__ = "XHTML to JSON bidirectional dictionary converter with consolidation"

from . import config
from .utils import clean_text, expand_dialect_markers, raw_text_of, load_json, save_json

__all__ = [
    'config',
    'clean_text',
    'expand_dialect_markers',
    'raw_text_of',
    'load_json',
    'save_json',
]
