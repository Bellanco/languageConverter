#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Análisis ultra-detallado para encontrar la corrupción
"""

import json
import sys
import re

def deep_scan_for_corruption(json_file):
    """Escaneo profundo de corrupción"""
    
    print("="*80)
    print("ESCANEO ULTRA-PROFUNDO DE CORRUPCIÓN")
    print("="*80 + "\n")
    
    # Leer el archivo como bytes y como texto
    with open(json_file, 'rb') as f:
        raw_bytes = f.read()
    
    with open(json_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print(f"Tamaño del archivo: {len(raw_bytes)} bytes")
    print(f"Total de caracteres: {len(content)}")
    print(f"Total de entradas JSON: {len(data)}\n")
    
    # Buscar secuencias problemáticas a nivel de bytes
    issues = []
    
    # 1. Verificar si hay newlines reales dentro de strings (lo cual sería corrupción)
    print("Buscando newlines reales en strings...\n")
    entries_with_real_newlines = []
    
    for idx, entry in enumerate(data):
        for key, value in entry.items():
            if isinstance(value, str):
                # Contar newlines reales
                real_newlines = value.count('\n')
                if real_newlines > 0:
                    entries_with_real_newlines.append({
                        'index': idx,
                        'field': key,
                        'count': real_newlines,
                        'snippet': repr(value[:150])
                    })
            elif isinstance(value, list):
                for lidx, item in enumerate(value):
                    if isinstance(item, dict):
                        for subkey, subvalue in item.items():
                            if isinstance(subvalue, str):
                                real_newlines = subvalue.count('\n')
                                if real_newlines > 0:
                                    entries_with_real_newlines.append({
                                        'index': idx,
                                        'field': f"{key}[{lidx}].{subkey}",
                                        'count': real_newlines
                                    })
    
    if entries_with_real_newlines:
        print(f"🔴 Encontrados {len(entries_with_real_newlines)} campos con newlines reales:")
        for e in entries_with_real_newlines[:5]:
            print(f"   Entry[{e['index']}].{e['field']}: {e['count']} newlines")
        if len(entries_with_real_newlines) > 5:
            print(f"   ... y {len(entries_with_real_newlines) - 5} más\n")
    else:
        print("✓ No hay newlines reales en strings\n")
    
    # 2. Verificar integridad de JSON a nivel de caracteres
    print("Verificando posiciones de caracteres especiales...\n")
    
    special_char_positions = []
    for i, char in enumerate(content):
        code = ord(char)
        # Buscar caracteres ASCII de control (excepto \n, \r, \t) dentro de strings
        if code < 32 and char not in ('\n', '\r', '\t'):
            special_char_positions.append((i, code, char))
    
    if special_char_positions:
        print(f"🔴 Encontrados {len(special_char_positions)} caracteres de control:")
        for pos, code, char in special_char_positions[:10]:
            context = content[max(0, pos-20):min(len(content), pos+20)]
            print(f"   Pos {pos}: code={code} in context: {repr(context)}")
        if len(special_char_positions) > 10:
            print(f"   ... y {len(special_char_positions) - 10} más\n")
    else:
        print("✓ No hay caracteres de control problemáticos\n")
    
    # 3. Validar que el archivo puede ser parseado nuevamente
    print("Re-validando integridad del JSON después de parsing...\n")
    try:
        # Guardar a archivo temporal y releer
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False, encoding='utf-8') as tmp:
            json.dump(data, tmp)
            tmp_path = tmp.name
        
        with open(tmp_path, 'r', encoding='utf-8') as f:
            data2 = json.load(f)
        
        if len(data2) == len(data):
            print(f"✓ JSON re-parseable: {len(data2)} entradas\n")
        else:
            print(f"🔴 Discrepancia en cantidad de entradas: {len(data)} vs {len(data2)}\n")
        
        import os
        os.unlink(tmp_path)
    except Exception as e:
        print(f"❌ Error al revalidar: {e}\n")
    
    # 4. Verificar UTF-8 específicamente para caracteres acentuados
    print("Verificando caracteres especiales (acentos, etc)...\n")
    
    accent_chars = {}
    for idx, entry in enumerate(data):
        for key, value in entry.items():
            if isinstance(value, str):
                for char in value:
                    if ord(char) > 127:  # No-ASCII
                        if char not in accent_chars:
                            accent_chars[char] = {'count': 0, 'in_entries': set()}
                        accent_chars[char]['count'] += 1
                        accent_chars[char]['in_entries'].add(idx)
    
    if accent_chars:
        print(f"Encontrados {len(accent_chars)} caracteres no-ASCII únicos:")
        for char in sorted(accent_chars.keys())[:20]:
            info = accent_chars[char]
            print(f"   '{char}' (U+{ord(char):04X}): {info['count']} ocurrencias")
        if len(accent_chars) > 20:
            print(f"   ... y {len(accent_chars) - 20} más\n")
    else:
        print("✓ Solo caracteres ASCII encontrados\n")
    
    # 5. Verificar si alguna entrada es más grande que lo esperado
    print("Analizando tamaño de entradas...\n")
    
    entry_sizes = []
    for idx, entry in enumerate(data):
        entry_json = json.dumps(entry, ensure_ascii=False)
        size = len(entry_json.encode('utf-8'))
        entry_sizes.append((idx, size, len(entry_json)))
    
    entry_sizes.sort(key=lambda x: -x[1])
    
    print(f"Top 10 entradas por tamaño (bytes):")
    for idx, size_bytes, size_chars in entry_sizes[:10]:
        print(f"   Entry[{idx}]: {size_bytes} bytes ({size_chars} chars)")
    
    avg_size = sum(s[1] for s in entry_sizes) / len(entry_sizes)
    print(f"\nPromedio: {avg_size:.0f} bytes por entrada\n")
    
    # 6. Buscar patrones que podría no ser JSON válido
    print("Buscando patrones que podrían no ser válidos en Kotlin...\n")
    
    problematic_patterns = []
    for idx, entry in enumerate(data):
        for key, value in entry.items():
            if isinstance(value, str):
                # Verificar si contiene caracteres que necesitan escape
                if '\\' in value and not value.startswith('\\'):
                    problematic_patterns.append((idx, key, 'unescaped backslash'))
                # Verificar comillas sin escapar
                if '"' in value:
                    # Contar comillas
                    if value.count('"') > 0:
                        problematic_patterns.append((idx, key, f'{value.count("\"")} unescaped quotes'))
    
    if problematic_patterns:
        print(f"⚠️  Encontrados {len(problematic_patterns)} patrones potenciales:")
        for idx, key, pattern in problematic_patterns[:5]:
            print(f"   Entry[{idx}].{key}: {pattern}")
        if len(problematic_patterns) > 5:
            print(f"   ... y {len(problematic_patterns) - 5} más\n")
    else:
        print("✓ No hay patrones problemáticos detectados\n")

if __name__ == "__main__":
    deep_scan_for_corruption("data/output/fala_spanish.json")
