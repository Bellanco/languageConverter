#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Verificación Final Post-Corrección
Ejecuta todos los controles de calidad
"""

import json
import subprocess
from pathlib import Path

def main():
    print("\n" + "="*80)
    print("VERIFICACIÓN FINAL - JSONs LISTOS PARA ANDROID")
    print("="*80 + "\n")
    
    json_files = {
        'fala_spanish.json': 'data/output/fala_spanish.json',
        'spanish_fala.json': 'data/output/spanish_fala.json'
    }
    
    all_ok = True
    
    for name, path in json_files.items():
        print(f"\n📋 Verificando: {name}")
        print("-" * 60)
        
        path_obj = Path(path)
        if not path_obj.exists():
            print(f"  ❌ Archivo no encontrado: {path}")
            all_ok = False
            continue
        
        # Cargar y validar
        try:
            with open(path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            print(f"  ✅ JSON válido")
            print(f"  ✅ Entradas: {len(data):,}")
            
            # Verificar campos
            fields_check = all(
                all(
                    entry.get(field) is not None or field in ['definitions']
                    for field in ['id', 'word', 'grammaticalInfo', 'translations']
                )
                for entry in data
            )
            if fields_check:
                print(f"  ✅ Campos requeridos presentes")
            else:
                print(f"  ❌ Campos requeridos incompletos")
                all_ok = False
            
            # Verificar UTF-8
            full_content = Path(path).read_text(encoding='utf-8')
            if 'Â' in full_content or 'Ã' in full_content:
                print(f"  ❌ Corrupción UTF-8 detectada")
                all_ok = False
            else:
                print(f"  ✅ UTF-8 íntegro (sin corrupción)")
            
            # Verificar sin scientificName
            has_scientific = any('scientificName' in e for e in data)
            if has_scientific:
                print(f"  ❌ Campo obsoleto 'scientificName' encontrado")
                all_ok = False
            else:
                print(f"  ✅ Sin campos obsoletos")
            
        except Exception as e:
            print(f"  ❌ Error: {e}")
            all_ok = False
    
    print("\n" + "="*80)
    if all_ok:
        print("✅✅✅ VERIFICACIÓN COMPLETADA - ARCHIVOS LISTOS PARA ANDROID ✅✅✅")
        print("""
Próximos pasos:
1. Copiar JSONs a Android assets:
   app/src/main/assets/
   ├── fala_spanish_1_1_0.json
   └── spanish_fala_1_1_0.json

2. Cargar en la app con Kotlinx.serialization

3. Verificar sin errores de descodificación
""")
    else:
        print("❌ VERIFICACIÓN FALLIDA - Se encontraron problemas")
    print("="*80 + "\n")
    
    return 0 if all_ok else 1

if __name__ == "__main__":
    import sys
    sys.exit(main())
