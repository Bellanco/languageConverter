#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Limpieza final de JSONs:
1. Remover campo scientificName
2. Reparar caracteres corruptos
"""

import json
from pathlib import Path

def clean_json(json_file):
    """Limpia el JSON removiendo campos obsoletos y arreglando corrupción"""
    
    print(f"\nLimpiando: {json_file}")
    print("-" * 80)
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    removed_count = 0
    fixed_count = 0
    
    for entry in data:
        # Remover campo scientificName
        if 'scientificName' in entry:
            del entry['scientificName']
            removed_count += 1
        
        # Reparar caracteres corruptos (Ó → ó)
        if entry.get('word'):
            if 'Ó' in entry['word']:
                entry['word'] = entry['word'].replace('Ó', 'ó')
                fixed_count += 1
        
        if entry.get('grammaticalInfo'):
            if 'Ó' in entry['grammaticalInfo']:
                entry['grammaticalInfo'] = entry['grammaticalInfo'].replace('Ó', 'ó')
                fixed_count += 1
        
        if entry.get('definitions'):
            for i, defn in enumerate(entry['definitions']):
                if 'Ó' in defn:
                    entry['definitions'][i] = defn.replace('Ó', 'ó')
                    fixed_count += 1
        
        if entry.get('translations'):
            for trans in entry['translations']:
                if trans.get('translation') and 'Ó' in trans['translation']:
                    trans['translation'] = trans['translation'].replace('Ó', 'ó')
                    fixed_count += 1
    
    # Guardar
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"  ✅ Campos scientificName removidos: {removed_count}")
    print(f"  ✅ Caracteres 'Ó' reparados: {fixed_count}")
    print(f"  ✅ Total de entradas: {len(data)}")

if __name__ == "__main__":
    print("\n" + "="*80)
    print("LIMPIEZA FINAL DE JSONs")
    print("="*80)
    
    for json_file in ['data/output/fala_spanish.json', 'data/output/spanish_fala.json']:
        if Path(json_file).exists():
            clean_json(json_file)
    
    print("\n" + "="*80)
    print("✅ Limpieza completada")
    print("="*80 + "\n")
