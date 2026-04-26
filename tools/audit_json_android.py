#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Validación exhaustiva de UTF-8 y estructura Android
"""

import json
import sys
from pathlib import Path

def validate_utf8_integrity(json_file):
    """Detecta caracteres corruptos UTF-8 típicos"""
    
    print(f"\n{'='*80}")
    print(f"VALIDACIÓN UTF-8: {Path(json_file).name}")
    print(f"{'='*80}\n")
    
    with open(json_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Caracteres corruptos típicos
    corruption_patterns = {
        'Â': 'á corrupto',
        'Ã': 'ñ corrupto',
        'É': 'é corrupto',
        'Í': 'í corrupto',
        'Ó': 'ó corrupto',
        'Ú': 'ú corrupto',
        'Ü': 'ü corrupto',
        '?': 'carácter desconocido',
    }
    
    corrupted_chars = {}
    for corrupt_char, meaning in corruption_patterns.items():
        count = content.count(corrupt_char)
        if count > 0:
            corrupted_chars[corrupt_char] = (meaning, count)
    
    if corrupted_chars:
        print("🔴 CORRUPCIÓN UTF-8 DETECTADA:")
        for char, (meaning, count) in sorted(corrupted_chars.items()):
            print(f"  '{char}' ({meaning}): {count} ocurrencias")
        return False
    else:
        print("✅ Sin corrupción UTF-8 detectada")
    
    # Validar caracteres correctos
    correct_accents = {
        'á': 0, 'é': 0, 'í': 0, 'ó': 0, 'ú': 0,
        'ñ': 0, 'ü': 0
    }
    
    for accent, _ in correct_accents.items():
        count = content.count(accent)
        if count > 0:
            correct_accents[accent] = count
    
    if any(correct_accents.values()):
        print("\n✅ Acentos correctamente preservados:")
        for accent, count in sorted(correct_accents.items()):
            if count > 0:
                print(f"  '{accent}': {count} ocurrencias")
    
    return True

def validate_android_structure(json_file):
    """Valida estructura según modelo Android"""
    
    print(f"\n{'='*80}")
    print(f"VALIDACIÓN ESTRUCTURA ANDROID: {Path(json_file).name}")
    print(f"{'='*80}\n")
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print(f"Total de entradas: {len(data)}\n")
    
    issues = {
        'missing_id': [],
        'missing_word': [],
        'missing_grammaticalInfo': [],
        'missing_translations': [],
        'missing_definitions': [],
        'invalid_id_type': [],
        'invalid_word_type': [],
        'invalid_grammaticalInfo_type': [],
        'invalid_translations_type': [],
        'invalid_definitions_type': [],
        'empty_translations': [],
        'invalid_translation_item': [],
        'obsolete_scientificName': [],
        'obsolete_examples': [],
        'obsolete_note': [],
        'extra_fields': [],
    }
    
    # Campos esperados según Android model
    expected_fields = {'id', 'word', 'grammaticalInfo', 'translations', 'definitions'}
    obsolete_fields = {'scientificName', 'examples', 'exampleTranslations', 'note'}
    
    for idx, entry in enumerate(data):
        # Verificar campos obligatorios
        if 'id' not in entry:
            issues['missing_id'].append(idx)
        if 'word' not in entry:
            issues['missing_word'].append(idx)
        if 'grammaticalInfo' not in entry:
            issues['missing_grammaticalInfo'].append(idx)
        if 'translations' not in entry:
            issues['missing_translations'].append(idx)
        # definitions es opcional pero a veces está
        
        # Verificar tipos
        if entry.get('id') and not isinstance(entry['id'], str):
            issues['invalid_id_type'].append((idx, type(entry['id']).__name__))
        if entry.get('word') and not isinstance(entry['word'], str):
            issues['invalid_word_type'].append((idx, type(entry['word']).__name__))
        if entry.get('grammaticalInfo') is not None and not isinstance(entry['grammaticalInfo'], str):
            issues['invalid_grammaticalInfo_type'].append((idx, type(entry['grammaticalInfo']).__name__))
        if entry.get('translations'):
            if not isinstance(entry['translations'], list):
                issues['invalid_translations_type'].append((idx, type(entry['translations']).__name__))
            elif len(entry['translations']) == 0:
                issues['empty_translations'].append(idx)
            else:
                for tidx, trans in enumerate(entry['translations']):
                    if not isinstance(trans, dict):
                        issues['invalid_translation_item'].append((idx, tidx))
        
        if entry.get('definitions'):
            if not isinstance(entry['definitions'], list):
                issues['invalid_definitions_type'].append((idx, type(entry['definitions']).__name__))
        
        # Detectar campos obsoletos
        for obsolete_field in obsolete_fields:
            if obsolete_field in entry:
                issues[f'obsolete_{obsolete_field}'].append(idx)
        
        # Detectar campos extras
        entry_fields = set(entry.keys())
        extra = entry_fields - expected_fields
        if extra:
            issues['extra_fields'].append((idx, list(extra)))
    
    # Mostrar resultados
    found_issues = False
    for issue_type, occurrences in sorted(issues.items()):
        if occurrences:
            found_issues = True
            issue_count = len(occurrences)
            print(f"🔴 {issue_type}: {issue_count}")
            if issue_count <= 3:
                for occ in occurrences:
                    print(f"    {occ}")
            else:
                for occ in occurrences[:2]:
                    print(f"    {occ}")
                print(f"    ... y {issue_count - 2} más")
    
    if not found_issues:
        print("✅ Estructura completamente válida para Android")
    
    return not found_issues

def check_json_validity(json_file):
    """Verifica que el JSON sea sintácticamente válido"""
    
    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            json.load(f)
        return True
    except json.JSONDecodeError as e:
        print(f"❌ JSON inválido: {e}")
        return False

def sample_entries(json_file):
    """Muestra ejemplos de entradas"""
    
    print(f"\n{'='*80}")
    print(f"EJEMPLOS DE ENTRADAS: {Path(json_file).name}")
    print(f"{'='*80}\n")
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Mostrar primeras 2
    for i in range(min(2, len(data))):
        print(f"Entry {i}:")
        print(json.dumps(data[i], indent=2, ensure_ascii=False))
        print()

if __name__ == "__main__":
    print("\n" + "="*80)
    print("AUDITORÍA COMPLETA DE JSON PARA ANDROID")
    print("="*80)
    
    json_files = [
        'data/output/fala_spanish.json',
        'data/output/spanish_fala.json'
    ]
    
    all_valid = True
    
    for json_file in json_files:
        path = Path(json_file)
        if not path.exists():
            print(f"\n❌ Archivo no encontrado: {json_file}")
            all_valid = False
            continue
        
        # Validaciones
        if not check_json_validity(json_file):
            all_valid = False
            continue
        
        if not validate_utf8_integrity(json_file):
            all_valid = False
        
        if not validate_android_structure(json_file):
            all_valid = False
        
        sample_entries(json_file)
    
    print("\n" + "="*80)
    if all_valid:
        print("✅✅✅ TODOS LOS JSONs ESTÁN LISTOS PARA ANDROID ✅✅✅")
    else:
        print("❌ HAY PROBLEMAS QUE NECESITAN CORRECCIÓN")
    print("="*80 + "\n")
    
    sys.exit(0 if all_valid else 1)
