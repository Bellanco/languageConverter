#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para detectar problemas potenciales en el JSON que podrían causar
errores de descodificación en Kotlin
"""

import json
import re
import sys
from collections import defaultdict

def check_json_issues(json_file):
    """Analiza el JSON en busca de problemas potenciales"""
    
    print("="*80)
    print("ANÁLISIS DE INTEGRIDAD JSON")
    print("="*80 + "\n")
    
    with open(json_file, 'r', encoding='utf-8') as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError as e:
            print(f"❌ ERROR: JSON inválido: {e}")
            return False
    
    issues = defaultdict(list)
    
    # Verificar que es una lista
    if not isinstance(data, list):
        print(f"❌ ERROR: El JSON no es una lista, es: {type(data).__name__}")
        return False
    
    print(f"✓ Total de entradas: {len(data)}")
    print()
    
    # Analizar cada entrada
    for idx, entry in enumerate(data):
        if not isinstance(entry, dict):
            issues["tipo_no_dict"].append(idx)
            continue
        
        # Verificar campos requeridos
        if "id" not in entry:
            issues["missing_id"].append(idx)
        if "word" not in entry:
            issues["missing_word"].append(idx)
        
        # Verificar tipos de datos
        if "id" in entry and not isinstance(entry["id"], str):
            issues["id_not_string"].append((idx, type(entry["id"]).__name__))
        
        if "word" in entry and not isinstance(entry["word"], str):
            issues["word_not_string"].append((idx, type(entry["word"]).__name__))
        
        if "translation" in entry and entry["translation"] is not None:
            if not isinstance(entry["translation"], str):
                issues["translation_not_string"].append((idx, type(entry["translation"]).__name__))
        
        # Verificar saltos de línea sin escapar en strings
        for key in ["word", "translation", "grammaticalInfo", "dialects", "note"]:
            if key in entry and isinstance(entry[key], str):
                if '\n' in entry[key] or '\r' in entry[key] or '\t' in entry[key]:
                    issues[f"unescaped_whitespace_{key}"].append((idx, repr(entry[key][:100])))
        
        # Verificar comillas sin escapar
        for key in ["word", "translation", "grammaticalInfo", "dialects", "note"]:
            if key in entry and isinstance(entry[key], str):
                # Detectar comillas potencialmente problemáticas
                if '"' in entry[key] or "'" in entry[key]:
                    if '"' in entry[key] and entry[key].count('"') % 2 != 0:
                        issues[f"unbalanced_quotes_{key}"].append((idx, entry[key][:100]))
        
        # Verificar arrays inválidos
        if "definitions" in entry:
            if not isinstance(entry["definitions"], list):
                issues["definitions_not_list"].append((idx, type(entry["definitions"]).__name__))
            else:
                for didx, defn in enumerate(entry["definitions"]):
                    if not isinstance(defn, str):
                        issues["definition_not_string"].append((idx, didx, type(defn).__name__))
        
        if "translations" in entry:
            if not isinstance(entry["translations"], list):
                issues["translations_not_list"].append((idx, type(entry["translations"]).__name__))
            else:
                for tidx, trans in enumerate(entry["translations"]):
                    if not isinstance(trans, dict):
                        issues["translation_object_not_dict"].append((idx, tidx))
                    else:
                        if "translation" in trans and not isinstance(trans["translation"], str):
                            issues["translation_value_not_string"].append((idx, tidx, type(trans["translation"]).__name__))
        
        # Mostrar progreso cada 10000 entradas
        if (idx + 1) % 10000 == 0:
            print(f"  Procesadas {idx + 1} entradas...")
    
    print("\n" + "="*80)
    print("PROBLEMAS DETECTADOS")
    print("="*80 + "\n")
    
    if not issues:
        print("✅ No se detectaron problemas")
        return True
    
    # Mostrar cada tipo de problema
    for issue_type, occurrences in sorted(issues.items()):
        if len(occurrences) <= 10:
            print(f"⚠️  {issue_type}: {len(occurrences)} ocurrencias")
            for occ in occurrences[:5]:
                print(f"   - {occ}")
            if len(occurrences) > 5:
                print(f"   ... y {len(occurrences) - 5} más")
        else:
            print(f"🔴 {issue_type}: {len(occurrences)} ocurrencias")
            for occ in occurrences[:3]:
                print(f"   - {occ}")
            print(f"   ... y {len(occurrences) - 3} más")
        print()
    
    return len(issues) == 0

if __name__ == "__main__":
    success = check_json_issues("data/output/fala_spanish.json")
    sys.exit(0 if success else 1)
