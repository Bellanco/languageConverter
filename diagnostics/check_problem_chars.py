#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Análisis profundo de caracteres problemáticos en JSON
"""

import json
import re
import sys
from collections import Counter

def analyze_problematic_chars(json_file):
    """Busca caracteres que podrían causar problemas en deserialización"""
    
    print("="*80)
    print("ANÁLISIS DE CARACTERES PROBLEMÁTICOS")
    print("="*80 + "\n")
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    problematic_patterns = {
        'newline_in_value': [],
        'tab_in_value': [],
        'carriage_return': [],
        'control_chars': [],
        'zero_width_chars': [],
        'bom_chars': [],
        'incomplete_escape': [],
        'double_quotes_unescaped': [],
        'backslash_issues': []
    }
    
    # Expresiones para detectar problemas
    control_char_pattern = re.compile(r'[\x00-\x08\x0b-\x0c\x0e-\x1f\x7f]')
    zero_width_pattern = re.compile(r'[\u200b-\u200d\ufeff]')
    newline_pattern = re.compile(r'[\n\r]')
    
    print(f"Analizando {len(data)} entradas...\n")
    
    for idx, entry in enumerate(data):
        if not isinstance(entry, dict):
            continue
        
        # Recorrer todos los valores string en la entrada
        for key, value in entry.items():
            if isinstance(value, str):
                # Búsqueda de saltos de línea
                if '\n' in value or '\r' in value:
                    problematic_patterns['newline_in_value'].append({
                        'entry_id': entry.get('id'),
                        'field': key,
                        'snippet': repr(value[:150])
                    })
                
                # Búsqueda de tabulaciones
                if '\t' in value:
                    problematic_patterns['tab_in_value'].append({
                        'entry_id': entry.get('id'),
                        'field': key,
                        'snippet': repr(value[:150])
                    })
                
                # Búsqueda de caracteres de control
                if control_char_pattern.search(value):
                    problematic_patterns['control_chars'].append({
                        'entry_id': entry.get('id'),
                        'field': key,
                        'chars': list(set(control_char_pattern.findall(value)))
                    })
                
                # Búsqueda de caracteres de ancho cero
                if zero_width_pattern.search(value):
                    problematic_patterns['zero_width_chars'].append({
                        'entry_id': entry.get('id'),
                        'field': key
                    })
                
                # BOM characters
                if value.startswith('\ufeff'):
                    problematic_patterns['bom_chars'].append({
                        'entry_id': entry.get('id'),
                        'field': key
                    })
            
            # Analizar arrays
            elif isinstance(value, list):
                for list_idx, list_item in enumerate(value):
                    if isinstance(list_item, dict):
                        for sub_key, sub_value in list_item.items():
                            if isinstance(sub_value, str):
                                if control_char_pattern.search(sub_value):
                                    problematic_patterns['control_chars'].append({
                                        'entry_id': entry.get('id'),
                                        'field': f"{key}[{list_idx}].{sub_key}",
                                        'chars': list(set(control_char_pattern.findall(sub_value)))
                                    })
        
        if (idx + 1) % 10000 == 0:
            print(f"  Procesadas {idx + 1} entradas...")
    
    print("\n" + "="*80)
    print("RESULTADOS")
    print("="*80 + "\n")
    
    found_issues = False
    for issue_type, occurrences in problematic_patterns.items():
        if occurrences:
            found_issues = True
            print(f"🔴 {issue_type}: {len(occurrences)} ocurrencias")
            for occ in occurrences[:3]:
                if isinstance(occ, dict):
                    print(f"   - Entry {occ.get('entry_id')} / {occ.get('field')}: {occ.get('snippet') or occ.get('chars')}")
            if len(occurrences) > 3:
                print(f"   ... y {len(occurrences) - 3} más\n")
    
    if not found_issues:
        print("✅ No se encontraron caracteres problemáticos")
    
    return not found_issues

def check_encoding_issues(json_file):
    """Verifica problemas de encoding a nivel de bytes"""
    
    print("\n" + "="*80)
    print("ANÁLISIS DE ENCODING A NIVEL DE BYTES")
    print("="*80 + "\n")
    
    # Leer como bytes
    with open(json_file, 'rb') as f:
        raw_bytes = f.read()
    
    # Detectar BOM
    if raw_bytes.startswith(b'\xef\xbb\xbf'):
        print("⚠️  Archivo comienza con BOM UTF-8")
    elif raw_bytes.startswith(b'\xff\xfe'):
        print("⚠️  Archivo comienza con BOM UTF-16 LE")
    elif raw_bytes.startswith(b'\xfe\xff'):
        print("⚠️  Archivo comienza con BOM UTF-16 BE")
    else:
        print("✓ Sin BOM detectado")
    
    # Intentar decodificar
    try:
        raw_bytes.decode('utf-8')
        print("✓ UTF-8 válido")
    except UnicodeDecodeError as e:
        print(f"❌ Error de UTF-8: {e}")
        return False
    
    return True

if __name__ == "__main__":
    success1 = analyze_problematic_chars("data/output/fala_spanish.json")
    success2 = check_encoding_issues("data/output/fala_spanish.json")
    sys.exit(0 if success1 and success2 else 1)
