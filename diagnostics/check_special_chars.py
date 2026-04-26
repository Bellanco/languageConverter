#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Búsqueda de tipos de comillas y caracteres especiales problemáticos
"""

import json
import re
import sys

def find_quote_and_char_issues(json_file):
    """Busca comillas curvas y otros caracteres problemáticos"""
    
    print("="*80)
    print("BÚSQUEDA DE COMILLAS CURVAS Y CARACTERES PROBLEMÁTICOS")
    print("="*80 + "\n")
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    issues = {
        'left_double_quote': [],      # "
        'right_double_quote': [],     # "
        'left_single_quote': [],      # '
        'right_single_quote': [],     # '
        'left_single_quote2': [],     # ‚
        'right_single_quote2': [],    # '
        'double_dash': [],            # –
        'em_dash': [],                # —
        'ellipsis': [],               # …
        'non_breaking_space': [],     # 
    }
    
    # Patrones
    patterns = {
        'left_double_quote': '\u201c',      # "
        'right_double_quote': '\u201d',     # "
        'left_single_quote': '\u2018',      # '
        'right_single_quote': '\u2019',     # '
        'left_single_quote2': '\u201a',     # ‚
        'right_single_quote2': '\u201b',    # '
        'double_dash': '\u2013',            # –
        'em_dash': '\u2014',                # —
        'ellipsis': '\u2026',               # …
        'non_breaking_space': '\u00A0',     # nbsp
    }
    
    print(f"Buscando caracteres problemáticos en {len(data)} entradas...\n")
    
    for idx, entry in enumerate(data):
        for key, value in entry.items():
            if isinstance(value, str):
                for issue_type, char in patterns.items():
                    if char in value:
                        issues[issue_type].append((idx, key, value.find(char)))
            elif isinstance(value, list):
                for lidx, item in enumerate(value):
                    if isinstance(item, dict):
                        for subkey, subvalue in item.items():
                            if isinstance(subvalue, str):
                                for issue_type, char in patterns.items():
                                    if char in subvalue:
                                        issues[issue_type].append((idx, f"{key}[{lidx}].{subkey}", subvalue.find(char)))
    
    print("CARACTERES ENCONTRADOS:\n")
    found_any = False
    for issue_type, occurrences in sorted(issues.items()):
        if occurrences:
            found_any = True
            print(f"🔴 {issue_type}: {len(occurrences)} ocurrencias")
            for idx, field, pos in occurrences[:3]:
                print(f"   - Entry[{idx}].{field} at position {pos}")
            if len(occurrences) > 3:
                print(f"   ... y {len(occurrences) - 3} más")
            print()
    
    if not found_any:
        print("✓ No se encontraron comillas curvas ni caracteres problemáticos")
    
    return not found_any

def check_numeric_strings(json_file):
    """Verifica si hay campos numéricos que están como strings"""
    
    print("\n" + "="*80)
    print("BÚSQUEDA DE NÚMEROS EN STRINGS")
    print("="*80 + "\n")
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    issues = []
    
    for idx, entry in enumerate(data):
        for key, value in entry.items():
            if isinstance(value, str):
                # Verificar si todo es números
                if re.match(r'^\d+$', value):
                    issues.append((idx, key, value))
            elif isinstance(value, list):
                for lidx, item in enumerate(value):
                    if isinstance(item, dict):
                        for subkey, subvalue in item.items():
                            if isinstance(subvalue, str) and re.match(r'^\d+$', subvalue):
                                issues.append((idx, f"{key}[{lidx}].{subkey}", subvalue))
    
    if issues:
        print(f"⚠️  Encontrados {len(issues)} campos numéricos como strings:")
        for idx, field, value in issues[:10]:
            print(f"   Entry[{idx}].{field} = '{value}'")
        if len(issues) > 10:
            print(f"   ... y {len(issues) - 10} más")
    else:
        print("✓ No hay números representados como strings de forma problemática")

def check_dialects_field(json_file):
    """Verifica los valores del campo dialects"""
    
    print("\n" + "="*80)
    print("ANÁLISIS DEL CAMPO 'DIALECTS'")
    print("="*80 + "\n")
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    dialect_values = {}
    
    for entry in data:
        if 'translations' in entry and entry['translations']:
            for trans in entry['translations']:
                if isinstance(trans, dict) and 'dialects' in trans:
                    dialects = trans['dialects']
                    if dialects not in dialect_values:
                        dialect_values[dialects] = 0
                        dialect_values[dialects] = 0
                    dialect_values[dialects] += 1
    
    print(f"Valores únicos de dialects: {len(dialect_values)}\n")
    
    for dialects in sorted(dialect_values.keys()):
        count = dialect_values[dialects]
        print(f"  '{dialects}': {count}")
    
    # Buscar valores no-ASCII en dialects
    print("\n" + "-"*40 + "\n")
    problematic_dialects = []
    for dialects in dialect_values.keys():
        if dialects and any(ord(c) > 127 for c in dialects):
            problematic_dialects.append(dialects)
    
    if problematic_dialects:
        print(f"⚠️  Encontrados {len(problematic_dialects)} valores no-ASCII en dialects:")
        for d in problematic_dialects:
            print(f"   '{d}' (chars: {[hex(ord(c)) for c in d]})")
    else:
        print("✓ Todos los valores de dialects son ASCII válidos")

def check_word_field_patterns(json_file):
    """Análisis de patrones en el campo word"""
    
    print("\n" + "="*80)
    print("ANÁLISIS DEL CAMPO 'WORD'")
    print("="*80 + "\n")
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    word_patterns = {
        'with_comma': 0,
        'with_slash': 0,
        'with_parenthesis': 0,
        'with_hyphen': 0,
        'very_long': 0,
        'with_numbers': 0,
        'with_special_chars': 0,
    }
    
    problematic_words = []
    
    for idx, entry in enumerate(data):
        word = entry.get('word', '')
        if not word:
            continue
        
        if ',' in word:
            word_patterns['with_comma'] += 1
        if '/' in word:
            word_patterns['with_slash'] += 1
        if '(' in word or ')' in word:
            word_patterns['with_parenthesis'] += 1
        if '-' in word:
            word_patterns['with_hyphen'] += 1
        if len(word) > 50:
            word_patterns['very_long'] += 1
            problematic_words.append((idx, word))
        if any(c.isdigit() for c in word):
            word_patterns['with_numbers'] += 1
        if re.search(r'[^\w\s\-áéíóúñü,/\(\).\']', word):
            word_patterns['with_special_chars'] += 1
            problematic_words.append((idx, word))
    
    print("Patrones encontrados:")
    for pattern, count in sorted(word_patterns.items()):
        if count > 0:
            print(f"  {pattern}: {count}")
    
    if problematic_words:
        print(f"\n⚠️  Palabras muy largas o con caracteres especiales:")
        for idx, word in problematic_words[:5]:
            print(f"   Entry[{idx}]: {word[:100]}")
        if len(problematic_words) > 5:
            print(f"   ... y {len(problematic_words) - 5} más")

if __name__ == "__main__":
    find_quote_and_char_issues("data/output/fala_spanish.json")
    check_numeric_strings("data/output/fala_spanish.json")
    check_dialects_field("data/output/fala_spanish.json")
    check_word_field_patterns("data/output/fala_spanish.json")
