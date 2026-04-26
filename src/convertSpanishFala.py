#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Convertidor XHTML → JSON: Español → Fala
Convierte diccionario Español a Fala con consolidación de duplicados
"""

import sys
from pathlib import Path

# Agregar el directorio actual (src/) al path
sys.path.insert(0, str(Path(__file__).parent))

from conversor import convert_xhtml_to_json
from config import XHTML_SPANISH_FALA, JSON_SPANISH_FALA


def main():
    """Ejecuta la conversión de Español → Fala"""
    
    print("\n" + "="*80)
    print("  📖 A FALA DICTIONARY CONVERTER")
    print("  Español → Fala (spanish_fala.json)")
    print("="*80 + "\n")
    
    try:
        print("Procesando: Español → Fala")
        print("-" * 80)
        convert_xhtml_to_json(
            input_file=XHTML_SPANISH_FALA,
            output_file=JSON_SPANISH_FALA,
            is_reverse=True
        )
        
        print("\n" + "="*80)
        print("  ✅ CONVERSIÓN COMPLETADA EXITOSAMENTE")
        print("="*80 + "\n")
        
        return 0
        
    except Exception as e:
        print(f"\n❌ ERROR: {e}\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
