#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Análisis detallado para identificar conflictos con el modelo Kotlin
"""

import json
import sys

def check_kotlin_model_compatibility(json_file):
    """Verifica compatibilidad con el modelo Kotlin esperado"""
    
    print("="*80)
    print("ANÁLISIS DE COMPATIBILIDAD CON MODELO KOTLIN")
    print("="*80 + "\n")
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    issues = {
        'null_translations_array': [],
        'empty_translations_array': [],
        'null_translation_field': [],
        'empty_translation_field': [],
        'null_dialects': [],
        'wrong_translation_type': [],
        'wrong_dialects_type': [],
        'missing_translation_key': [],
        'extra_fields_in_translation': [],
        'null_word': [],
        'null_id': [],
        'mixed_types_in_array': []
    }
    
    print(f"Analizando {len(data)} entradas...\n")
    
    for idx, entry in enumerate(data):
        # Verificar campos requeridos
        if 'id' in entry and entry['id'] is None:
            issues['null_id'].append(idx)
        
        if 'word' in entry and entry['word'] is None:
            issues['null_word'].append(idx)
        
        # Verificar translations
        if 'translations' not in entry:
            continue  # No tiene este campo, es opcional
        
        trans = entry['translations']
        
        # Verificar si es null
        if trans is None:
            issues['null_translations_array'].append(idx)
            continue
        
        # Verificar si es empty
        if isinstance(trans, list) and len(trans) == 0:
            issues['empty_translations_array'].append(idx)
            continue
        
        # Si no es lista, hay un problema
        if not isinstance(trans, list):
            issues['wrong_translation_type'].append((idx, type(trans).__name__))
            continue
        
        # Verificar cada item en translations
        for tidx, trans_item in enumerate(trans):
            # Debe ser dict
            if not isinstance(trans_item, dict):
                issues['mixed_types_in_array'].append((idx, tidx, type(trans_item).__name__))
                continue
            
            # Verificar campo 'translation'
            if 'translation' not in trans_item:
                issues['missing_translation_key'].append((idx, tidx))
            elif trans_item['translation'] is None:
                issues['null_translation_field'].append((idx, tidx))
            elif trans_item['translation'] == '':
                issues['empty_translation_field'].append((idx, tidx))
            elif not isinstance(trans_item['translation'], str):
                issues['wrong_translation_type'].append((idx, tidx, type(trans_item['translation']).__name__))
            
            # Verificar campo 'dialects'
            if 'dialects' in trans_item:
                if trans_item['dialects'] is None:
                    issues['null_dialects'].append((idx, tidx))
                elif not isinstance(trans_item['dialects'], str):
                    issues['wrong_dialects_type'].append((idx, tidx, type(trans_item['dialects']).__name__))
            
            # Verificar si hay campos extras
            expected_keys = {'translation', 'dialects'}
            actual_keys = set(trans_item.keys())
            extra_keys = actual_keys - expected_keys
            if extra_keys:
                issues['extra_fields_in_translation'].append((idx, tidx, list(extra_keys)))
        
        if (idx + 1) % 10000 == 0:
            print(f"  Procesadas {idx + 1} entradas...")
    
    print("\n" + "="*80)
    print("PROBLEMAS DETECTADOS")
    print("="*80 + "\n")
    
    found_issues = False
    for issue_type, occurrences in sorted(issues.items()):
        if occurrences:
            found_issues = True
            print(f"🔴 {issue_type}: {len(occurrences)}")
            for occ in occurrences[:3]:
                print(f"   - {occ}")
            if len(occurrences) > 3:
                print(f"   ... y {len(occurrences) - 3} más")
            print()
    
    if not found_issues:
        print("✅ Modelo Kotlin compatible")
    
    return not found_issues

def check_for_null_values_in_strings(json_file):
    """Verifica si hay valores null representados como strings"""
    
    print("\n" + "="*80)
    print("BÚSQUEDA DE VALORES 'NULL' COMO STRINGS")
    print("="*80 + "\n")
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    problematic = []
    
    for idx, entry in enumerate(data):
        for key, value in entry.items():
            if isinstance(value, str):
                if value.lower() == 'null' or value == 'None' or value == '':
                    problematic.append((idx, key, value))
            elif isinstance(value, list):
                for lidx, item in enumerate(value):
                    if isinstance(item, dict):
                        for subkey, subvalue in item.items():
                            if isinstance(subvalue, str):
                                if subvalue.lower() == 'null' or subvalue == 'None' or subvalue == '':
                                    problematic.append((idx, f"{key}[{lidx}].{subkey}", subvalue))
    
    if problematic:
        print(f"⚠️  Encontrados {len(problematic)} valores problemáticos:")
        for idx, key, value in problematic[:10]:
            print(f"   Entry[{idx}].{key} = {repr(value)}")
        if len(problematic) > 10:
            print(f"   ... y {len(problematic) - 10} más")
    else:
        print("✅ No hay valores null representados como strings")
    
    return len(problematic) == 0

def find_entries_with_single_char_word(json_file):
    """Busca entradas con palabras de 1 carácter"""
    
    print("\n" + "="*80)
    print("ENTRADAS CON PALABRAS DE 1 CARÁCTER")
    print("="*80 + "\n")
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    single_char = []
    for idx, entry in enumerate(data):
        word = entry.get('word', '')
        if isinstance(word, str) and len(word) == 1:
            single_char.append((idx, entry))
    
    print(f"Encontradas {len(single_char)} entradas con palabra de 1 carácter\n")
    
    if single_char:
        print("Primeras 10:")
        for idx, entry in single_char[:10]:
            trans_count = len(entry.get('translations', []))
            print(f"  [{idx}] '{entry['word']}' - {trans_count} traducciones")
            for tidx, t in enumerate(entry.get('translations', [])[:3]):
                print(f"       {tidx+1}. '{t.get('translation')}' ({t.get('dialects')})")
            if trans_count > 3:
                print(f"       ... y {trans_count - 3} más")
    
    return True

if __name__ == "__main__":
    success1 = check_kotlin_model_compatibility("data/output/fala_spanish.json")
    success2 = check_for_null_values_in_strings("data/output/fala_spanish.json")
    find_entries_with_single_char_word("data/output/fala_spanish.json")
    sys.exit(0 if success1 and success2 else 1)
