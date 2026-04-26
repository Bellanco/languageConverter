#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Validación final de conformidad con el modelo Kotlin
"""

import json
import sys

def validate_kotlin_model(json_file):
    """Valida que el JSON cumple con el modelo Kotlin esperado"""
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print(f"\nValidando: {json_file}")
    print("="*80)
    
    issues = {
        'invalid_id_type': [],
        'invalid_word_type': [],
        'invalid_grammaticalInfo_type': [],
        'invalid_translations_type': [],
        'invalid_definitions_type': [],
        'null_id': [],
        'null_word': [],
        'null_grammaticalInfo': [],
        'null_translations': [],
        'invalid_translation_item': [],
        'missing_translation_field': [],
        'missing_dialects_field': [],
    }
    
    for idx, entry in enumerate(data):
        # Validar tipos en WordModel
        if 'id' not in entry or entry['id'] is None:
            issues['null_id'].append(idx)
        elif not isinstance(entry['id'], str):
            issues['invalid_id_type'].append((idx, type(entry['id']).__name__))
        
        if 'word' not in entry or entry['word'] is None:
            issues['null_word'].append(idx)
        elif not isinstance(entry['word'], str):
            issues['invalid_word_type'].append((idx, type(entry['word']).__name__))
        
        if 'grammaticalInfo' not in entry or entry['grammaticalInfo'] is None:
            issues['null_grammaticalInfo'].append(idx)
        elif not isinstance(entry['grammaticalInfo'], str):
            issues['invalid_grammaticalInfo_type'].append((idx, type(entry['grammaticalInfo']).__name__))
        
        if 'translations' not in entry or entry['translations'] is None:
            issues['null_translations'].append(idx)
        elif not isinstance(entry['translations'], list):
            issues['invalid_translations_type'].append((idx, type(entry['translations']).__name__))
        else:
            # Validar cada TranslationModel
            for tidx, trans_item in enumerate(entry['translations']):
                if not isinstance(trans_item, dict):
                    issues['invalid_translation_item'].append((idx, tidx, type(trans_item).__name__))
                else:
                    if 'translation' not in trans_item:
                        issues['missing_translation_field'].append((idx, tidx))
                    elif trans_item['translation'] is None:
                        issues['missing_translation_field'].append((idx, tidx))
                    
                    if 'dialects' not in trans_item:
                        issues['missing_dialects_field'].append((idx, tidx))
                    elif trans_item['dialects'] is None:
                        issues['missing_dialects_field'].append((idx, tidx))
        
        # Validar definitions (opcional)
        if 'definitions' in entry:
            if entry['definitions'] is not None and not isinstance(entry['definitions'], list):
                issues['invalid_definitions_type'].append((idx, type(entry['definitions']).__name__))
    
    # Mostrar resultados
    print(f"\nTotal de entradas: {len(data)}")
    print("="*80 + "\n")
    
    # Contar problemas
    total_issues = sum(1 for issues_list in issues.values() for _ in issues_list)
    
    if total_issues == 0:
        print("✅ JSON VÁLIDO - Todas las entradas son compatibles con el modelo Kotlin\n")
        return True
    else:
        print(f"🔴 PROBLEMAS ENCONTRADOS: {total_issues}\n")
        for issue_type, occurrences in sorted(issues.items()):
            if occurrences:
                print(f"  {issue_type}: {len(occurrences)}")
                for occ in occurrences[:2]:
                    print(f"    - {occ}")
                if len(occurrences) > 2:
                    print(f"    ... y {len(occurrences) - 2} más")
        print()
        return False

if __name__ == "__main__":
    print("\n" + "="*80)
    print("VALIDACIÓN FINAL DEL MODELO KOTLIN")
    print("="*80)
    
    all_valid = True
    for json_file in ['data/output/fala_spanish.json', 'data/output/spanish_fala.json']:
        if not validate_kotlin_model(json_file):
            all_valid = False
    
    print("="*80)
    if all_valid:
        print("✅ AMBOS ARCHIVOS ESTÁN LISTOS PARA DESERIALIZAR EN KOTLIN")
    else:
        print("❌ HAY PROBLEMAS QUE NECESITAN CORRECCIÓN")
    print("="*80)
    
    sys.exit(0 if all_valid else 1)
