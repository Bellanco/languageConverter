#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Configuración centralizada del proyecto A FALA Dictionary
"""

from pathlib import Path

# ═══════════════════════════════════════════════════════════════════════════
# RUTAS PRINCIPALES
# ═══════════════════════════════════════════════════════════════════════════

PROJECT_ROOT = Path(__file__).parent.parent
SRC_DIR = PROJECT_ROOT / "src"
DATA_DIR = PROJECT_ROOT / "data"
INPUT_DIR = DATA_DIR / "input"
OUTPUT_DIR = DATA_DIR / "output"
DOCS_DIR = PROJECT_ROOT / "docs"
SCRIPTS_DIR = PROJECT_ROOT / "scripts"

# ═══════════════════════════════════════════════════════════════════════════
# ARCHIVOS DE ENTRADA (XHTML)
# ═══════════════════════════════════════════════════════════════════════════

XHTML_FALA_SPANISH = INPUT_DIR / "Dicc_App_2021.xhtml"
XHTML_SPANISH_FALA = INPUT_DIR / "Dicc_revers_App_2021.xhtml"

XHTML_FILES = {
    "fala_spanish": XHTML_FALA_SPANISH,
    "spanish_fala": XHTML_SPANISH_FALA,
}

# ═══════════════════════════════════════════════════════════════════════════
# ARCHIVOS DE SALIDA (JSON) - FINALES
# ═══════════════════════════════════════════════════════════════════════════

JSON_FALA_SPANISH = OUTPUT_DIR / "fala_spanish.json"
JSON_SPANISH_FALA = OUTPUT_DIR / "spanish_fala.json"

JSON_OUTPUT_FILES = {
    "fala_spanish": JSON_FALA_SPANISH,
    "spanish_fala": JSON_SPANISH_FALA,
}

# ═══════════════════════════════════════════════════════════════════════════
# ARCHIVOS DE SALIDA INTERMEDIOS (no se usan, solo para debug)
# ═══════════════════════════════════════════════════════════════════════════

JSON_OUTPUT_FILES_INTERMEDIATE = {
    "fala_spanish_raw": OUTPUT_DIR / "Dicc_App_2021.json",
    "spanish_fala_raw": OUTPUT_DIR / "Dicc_revers_App_2021.json",
}

# ═══════════════════════════════════════════════════════════════════════════
# DIALECTOS VÁLIDOS
# ═══════════════════════════════════════════════════════════════════════════

VALID_DIALECTS = {"L", "M", "V"}

DIALECT_MAP = {
    "L": "Lagarteiru",
    "M": "Mañegu",
    "V": "Valverdeiru"
}

# ═══════════════════════════════════════════════════════════════════════════
# ENCODING Y FORMATO
# ═══════════════════════════════════════════════════════════════════════════

DEFAULT_ENCODING = "utf-8"
JSON_INDENT = 2
ENSURE_ASCII = False

# ═══════════════════════════════════════════════════════════════════════════
# LOGGING Y DEBUG
# ═══════════════════════════════════════════════════════════════════════════

LOG_LEVEL = "INFO"
ENABLE_VERBOSE = True
SHOW_PROGRESS = True
