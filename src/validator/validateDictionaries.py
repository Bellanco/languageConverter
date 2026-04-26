#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Validador y limpiador de diccionarios
Valida dialects, limpia campos nulos y optimiza para Android
"""

import sys
from pathlib import Path

# Agregar src al path
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from src.validator import clean_json_files, verify_all
from src.config import (
    JSON_OUTPUT_FILES_INTERMEDIATE,
    JSON_OUTPUT_FILES,
)


def main():
    """Ejecuta validación y limpieza"""
    
    print("\n" + "="*80)
    print("  🔍 A FALA DICTIONARY VALIDATOR & CLEANER")
    print("  Valida dialects, elimina campos nulos y optimiza para Android")
    print("="*80 + "\n")
    
    try:
        # Limpiar archivos
        print("1️⃣  Limpiando y validando archivos...")
        print("-" * 80)
        clean_json_files(
            input_files=JSON_OUTPUT_FILES_INTERMEDIATE,
            output_files=JSON_OUTPUT_FILES
        )
        
        # Verificar integridad
        print("\n2️⃣  Verificando integridad de datos...")
        print("-" * 80)
        verify_all(JSON_OUTPUT_FILES)
        
        print("\n" + "="*80)
        print("  ✅ VALIDACIÓN Y LIMPIEZA COMPLETADA")
        print("="*80 + "\n")
        
        return 0
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
