#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Buscar y analizar la entrada problemática reportada por el usuario
"""

import json
import sys

def find_problematic_entry(json_file, id_prefix="g0b249ebf"):
    """Busca la entrada con el ID problemático"""
    
    print("="*80)
    print("BÚSQUEDA DE ENTRADA PROBLEMÁTICA")
    print("="*80 + "\n")
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print(f"Buscando entradas con ID que comience con: {id_prefix}\n")
    
    found = False
    for idx, entry in enumerate(data):
        entry_id = entry.get('id', '')
        if entry_id.startswith(id_prefix):
            found = True
            print(f"✓ Encontrada en índice {idx}")
            print(f"\nContenido completo:")
            print(json.dumps(entry, indent=2, ensure_ascii=False))
            print("\n" + "-"*80 + "\n")
            
            # Analizar estructura
            print("Análisis:")
            for key, value in entry.items():
                if isinstance(value, str):
                    print(f"  {key}: string [{len(value)} chars]")
                    if len(value) > 100:
                        print(f"    Primeros 100: {repr(value[:100])}")
                elif isinstance(value, list):
                    print(f"  {key}: array [{len(value)} items]")
                    if value:
                        print(f"    Primer item: {type(value[0]).__name__}")
                        if isinstance(value[0], dict):
                            print(f"    Claves: {list(value[0].keys())}")
                elif isinstance(value, dict):
                    print(f"  {key}: object")
                    print(f"    Claves: {list(value.keys())}")
                else:
                    print(f"  {key}: {type(value).__name__}")
    
    if not found:
        print(f"❌ No se encontraron entradas con ID que comience con {id_prefix}")
        
        # Buscar patrones similares
        print("\nBuscando patrones similares en los IDs...")
        similar = [e.get('id') for e in data if e.get('id', '').startswith('g0b')]
        if similar:
            print(f"Encontrados {len(similar)} IDs que comienzan con 'g0b':")
            for s in similar[:5]:
                print(f"  - {s}")
            if len(similar) > 5:
                print(f"  ... y {len(similar) - 5} más")
    
    return found

def check_structure_consistency(json_file):
    """Verifica si todas las entradas tienen estructura consistente"""
    
    print("\n" + "="*80)
    print("VERIFICACIÓN DE CONSISTENCIA ESTRUCTURAL")
    print("="*80 + "\n")
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Recopilar todas las claves
    all_keys = set()
    key_frequencies = {}
    structure_variants = {}
    
    for entry in data:
        keys = tuple(sorted(entry.keys()))
        structure_variants[keys] = structure_variants.get(keys, 0) + 1
        
        for key in entry.keys():
            all_keys.add(key)
            key_frequencies[key] = key_frequencies.get(key, 0) + 1
    
    print(f"Total de claves únicas encontradas: {len(all_keys)}")
    print(f"Claves: {', '.join(sorted(all_keys))}\n")
    
    print(f"Frecuencia de claves:")
    for key in sorted(all_keys):
        freq = key_frequencies[key]
        percentage = (freq / len(data)) * 100
        print(f"  {key}: {freq} ({percentage:.1f}%)")
    
    print(f"\nVariantes estructurales encontradas: {len(structure_variants)}")
    for variant, count in sorted(structure_variants.items(), key=lambda x: -x[1])[:10]:
        print(f"  {len(variant)} campos: {count} entradas")
        if count <= 3:
            print(f"    Campos: {', '.join(variant)}")
    
    # Verificar tipos dentro de arrays de traducciones
    print("\n" + "-"*80)
    print("Verificación de campo 'translations':\n")
    
    translation_types = {}
    problem_entries = []
    
    for idx, entry in enumerate(data):
        if 'translations' in entry:
            trans = entry['translations']
            if trans is None:
                translation_types['null'] = translation_types.get('null', 0) + 1
                problem_entries.append((idx, 'null translations'))
            elif not isinstance(trans, list):
                translation_types[type(trans).__name__] = translation_types.get(type(trans).__name__, 0) + 1
                problem_entries.append((idx, f'translations no es lista: {type(trans).__name__}'))
            else:
                translation_types['list'] = translation_types.get('list', 0) + 1
                # Verificar items de la lista
                for tidx, trans_item in enumerate(trans):
                    if not isinstance(trans_item, dict):
                        problem_entries.append((idx, f'translations[{tidx}] no es dict: {type(trans_item).__name__}'))
    
    for ttype, count in translation_types.items():
        print(f"  {ttype}: {count}")
    
    if problem_entries:
        print(f"\n⚠️  Problemas encontrados: {len(problem_entries)}")
        for eidx, prob in problem_entries[:5]:
            print(f"    Entry[{eidx}]: {prob}")
        if len(problem_entries) > 5:
            print(f"    ... y {len(problem_entries) - 5} más")
    else:
        print("\n✅ Estructura de 'translations' consistente")

if __name__ == "__main__":
    find_problematic_entry("data/output/fala_spanish.json")
    check_structure_consistency("data/output/fala_spanish.json")
