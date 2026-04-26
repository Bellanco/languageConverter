#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Convertidor XHTML → JSON: Fala → Español
Convierte diccionario Fala a español con consolidación de duplicados
"""

import sys
from pathlib import Path

# Agregar el directorio actual (src/) al path
sys.path.insert(0, str(Path(__file__).parent))

from conversor import convert_xhtml_to_json
from config import XHTML_FALA_SPANISH, JSON_FALA_SPANISH


def main():
    """Ejecuta la conversión de Fala → Español"""
    
    print("\n" + "="*80)
    print("  📖 A FALA DICTIONARY CONVERTER")
    print("  Fala → Español (fala_spanish.json)")
    print("="*80 + "\n")
    
    try:
        print("Procesando: Fala → Español")
        print("-" * 80)
        convert_xhtml_to_json(
            input_file=XHTML_FALA_SPANISH,
            output_file=JSON_FALA_SPANISH,
            is_reverse=False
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
