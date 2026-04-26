#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import json
from pathlib import Path

print("\n" + "="*80)
print("  🔍 VALIDACIÓN DE ARCHIVOS JSON")
print("="*80 + "\n")

files_to_check = [
    "data/output/fala_spanish.json",
    "data/output/spanish_fala.json"
]

for json_file in files_to_check:
    filepath = Path(json_file)
    
    if not filepath.exists():
        print(f"❌ {json_file}: ARCHIVO NO EXISTE")
        continue
    
    print(f"Verificando: {json_file}")
    print("-" * 80)
    
    try:
        # Validar JSON
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        print(f"  ✅ JSON VÁLIDO")
        print(f"  📊 Total entradas: {len(data)}")
        
        # Verificar estructura
        if data:
            first = data[0]
            last = data[-1]
            
            print(f"  📝 Primera: {first.get('word', 'N/A')}")
            print(f"  📝 Última: {last.get('word', 'N/A')}")
            
            # Verificar campos
            translations_count = sum(1 for e in data if "translations" in e and e["translations"])
            no_translations = sum(1 for e in data if not ("translations" in e and e["translations"]))
            
            print(f"  📚 Con traducciones: {translations_count}")
            print(f"  📚 Sin traducciones: {no_translations}")
            
            # Muestra sample
            print(f"\n  📋 SAMPLE (primera entrada):")
            print(f"  {json.dumps(first, ensure_ascii=False, indent=4)}\n")
        
        # Tamaño
        size_mb = filepath.stat().st_size / (1024 * 1024)
        print(f"  💾 Tamaño: {size_mb:.2f} MB")
        
    except json.JSONDecodeError as e:
        print(f"  ❌ ERROR JSON: {e}")
        print(f"     Línea: {e.lineno}, Columna: {e.colno}")
        
    except Exception as e:
        print(f"  ❌ ERROR: {e}")
    
    print()

print("="*80 + "\n")
