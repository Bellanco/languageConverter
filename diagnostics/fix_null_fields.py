#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Corregir campos null que deberían ser strings vacíos
"""

import json
from pathlib import Path

def fix_null_fields(json_file):
    """Reemplaza null por string vacío en campos que lo requieren"""
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print(f"Analizando: {json_file}")
    print("="*80 + "\n")
    
    # Entradas problemáticas
    problematic_entries = []
    
    # Corregir
    for idx, entry in enumerate(data):
        # grammaticalInfo debe ser string, no null
        if entry.get('grammaticalInfo') is None:
            problematic_entries.append({
                'index': idx,
                'id': entry.get('id'),
                'word': entry.get('word'),
                'issue': 'grammaticalInfo: null'
            })
            entry['grammaticalInfo'] = ""
        
        # Asegurar que translations existe y es lista
        if 'translations' not in entry:
            entry['translations'] = []
        elif entry['translations'] is None:
            entry['translations'] = []
        
        # Limpiar null dentro de translations
        if isinstance(entry.get('translations'), list):
            for t in entry['translations']:
                if t.get('translation') is None:
                    t['translation'] = ""
                if t.get('dialects') is None:
                    t['dialects'] = ""
        
        # Asegurar que word no sea null
        if entry.get('word') is None:
            entry['word'] = ""
        
        # Asegurar que id no sea null
        if entry.get('id') is None:
            entry['id'] = ""
    
    # Mostrar resultados
    if problematic_entries:
        print(f"PROBLEMAS ENCONTRADOS: {len(problematic_entries)}\n")
        for prob in problematic_entries:
            print(f"  Entry[{prob['index']}]")
            print(f"    ID: {prob['id']}")
            print(f"    Word: {prob['word']}")
            print(f"    Issue: {prob['issue']}\n")
    else:
        print("✓ No hay problemas encontrados\n")
    
    # Guardar archivo corregido
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    
    print(f"✅ Archivo corregido y guardado: {json_file}\n")
    
    return len(problematic_entries)

if __name__ == "__main__":
    print("\n" + "="*80)
    print("CORRECCIÓN DE CAMPOS NULL")
    print("="*80 + "\n")
    
    # Corregir ambos archivos
    total = 0
    for json_file in ['data/output/fala_spanish.json', 'data/output/spanish_fala.json']:
        if Path(json_file).exists():
            total += fix_null_fields(json_file)
        else:
            print(f"⚠️  Archivo no encontrado: {json_file}\n")
    
    print("="*80)
    print(f"TOTAL DE PROBLEMAS CORREGIDOS: {total}")
    print("="*80)
