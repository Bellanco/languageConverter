#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VALIDADOR Y LIMPIADOR de Diccionarios A FALA
Valida dialects y elimina campos nulos
"""

import json
from pathlib import Path
from collections import defaultdict

base_dir = Path(__file__).parent
output_dir = base_dir / "data" / "output"

def validate_dialects(dialects_str):
    """
    Valida que dialects solo contenga L, M, V sin repeticiones.
    Retorna (es_válido, dialects_limpio)
    """
    if not dialects_str:
        return True, None
    
    # Remover duplicados preservando orden
    valid_chars = set()
    clean = ""
    
    for char in dialects_str:
        if char in "LMV" and char not in valid_chars:
            clean += char
            valid_chars.add(char)
        elif char not in "LMV":
            return False, dialects_str  # Carácter inválido
    
    # Verificar que no hay repeticiones
    has_duplicates = len(dialects_str) != len(clean)
    
    return True, clean


def clean_entry(entry):
    """
    Limpia una entrada:
    - Elimina campos nulos
    - Valida dialects
    - Elimina campos vacíos
    """
    cleaned = {}
    
    # Campos obligatorios
    for key in ["id", "word"]:
        if key in entry and entry[key]:
            cleaned[key] = entry[key]
    
    # Campos opcionales (solo si no están nulos/vacíos)
    optional_fields = {
        "grammaticalInfo": str,
        "scientificName": str,
        "note": str
    }
    
    for field, field_type in optional_fields.items():
        if field in entry and entry[field]:
            val = entry[field]
            if isinstance(val, field_type) and val.strip():
                cleaned[field] = val
    
    # Dialects - VALIDAR Y LIMPIAR
    if "dialects" in entry and entry["dialects"]:
        is_valid, clean_dialects = validate_dialects(entry["dialects"])
        if is_valid and clean_dialects:
            cleaned["dialects"] = clean_dialects
    
    # Translation (campo simple)
    if "translation" in entry and entry["translation"]:
        cleaned["translation"] = entry["translation"]
    
    # Translations (array)
    if "translations" in entry and entry["translations"]:
        cleaned_translations = []
        for trans in entry["translations"]:
            if isinstance(trans, dict) and trans.get("translation"):
                clean_trans = {"translation": trans["translation"]}
                if trans.get("dialects"):
                    is_valid, clean_dial = validate_dialects(trans["dialects"])
                    if is_valid and clean_dial:
                        clean_trans["dialects"] = clean_dial
                    else:
                        clean_trans["dialects"] = trans["dialects"]  # Mantener si no se puede limpiar
                cleaned_translations.append(clean_trans)
        
        if cleaned_translations:
            cleaned["translations"] = cleaned_translations
    
    # Definitions (array)
    if "definitions" in entry and entry["definitions"]:
        cleaned_defs = [d for d in entry["definitions"] if d]
        if cleaned_defs:
            cleaned["definitions"] = cleaned_defs
    
    # Examples (array)
    if "examples" in entry and entry["examples"]:
        cleaned_ex = [e for e in entry["examples"] if e]
        if cleaned_ex:
            cleaned["examples"] = cleaned_ex
    
    # Example Translations (array)
    if "exampleTranslations" in entry and entry["exampleTranslations"]:
        cleaned_et = [e for e in entry["exampleTranslations"] if e]
        if cleaned_et:
            cleaned["exampleTranslations"] = cleaned_et
    
    return cleaned


def analyze_dialects(data):
    """Analiza distribución de dialects en el diccionario"""
    dialect_counts = defaultdict(int)
    invalid_dialects = []
    duplicated_dialects = []
    
    for entry in data:
        # Verificar dialects en nivel superior
        if "dialects" in entry and entry["dialects"]:
            dial = entry["dialects"]
            is_valid, clean = validate_dialects(dial)
            
            if not is_valid:
                invalid_dialects.append({
                    "word": entry.get("word"),
                    "value": dial,
                    "reason": "Contiene caracteres inválidos"
                })
            
            if len(dial) != len(clean):
                duplicated_dialects.append({
                    "word": entry.get("word"),
                    "original": dial,
                    "cleaned": clean
                })
            
            for char in clean:
                dialect_counts[char] += 1
        
        # Verificar dialects en traducciones
        if "translations" in entry and entry["translations"]:
            for trans in entry["translations"]:
                if trans.get("dialects"):
                    dial = trans["dialects"]
                    is_valid, clean = validate_dialects(dial)
                    
                    if not is_valid:
                        invalid_dialects.append({
                            "word": entry.get("word"),
                            "translation": trans.get("translation"),
                            "value": dial,
                            "reason": "Contiene caracteres inválidos"
                        })
                    
                    if len(dial) != len(clean):
                        duplicated_dialects.append({
                            "word": entry.get("word"),
                            "translation": trans.get("translation"),
                            "original": dial,
                            "cleaned": clean
                        })
    
    return dialect_counts, invalid_dialects, duplicated_dialects


def process_dictionary(input_file, output_file, dict_type):
    """Procesa un diccionario completo"""
    
    print(f"\n{'='*80}")
    print(f"Procesando: {input_file.name}")
    print(f"{'='*80}\n")
    
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print(f"Total de entradas ANTES: {len(data)}")
    
    # Analizar dialects
    dialect_counts, invalid, duplicated = analyze_dialects(data)
    
    print(f"\n📊 ANÁLISIS DE DIALECTS:")
    print(f"  L (Lagarteiru): {dialect_counts['L']} entradas")
    print(f"  M (Mañegu): {dialect_counts['M']} entradas")
    print(f"  V (Valverdeiru): {dialect_counts['V']} entradas")
    
    if invalid:
        print(f"\n❌ Dialects INVÁLIDOS encontrados: {len(invalid)}")
        for i, item in enumerate(invalid[:5], 1):
            print(f"  {i}. '{item['word']}': {item['value']} ({item['reason']})")
        if len(invalid) > 5:
            print(f"  ... y {len(invalid) - 5} más")
    
    if duplicated:
        print(f"\n⚠️  Dialects con REPETICIONES encontrados: {len(duplicated)}")
        for i, item in enumerate(duplicated[:5], 1):
            print(f"  {i}. '{item['word']}': {item['original']} → {item['cleaned']}")
        if len(duplicated) > 5:
            print(f"  ... y {len(duplicated) - 5} más")
    
    # Limpiar entradas
    print(f"\n🧹 LIMPIANDO ENTRADAS:")
    cleaned_data = []
    entries_with_null = 0
    entries_modified = 0
    
    for entry in data:
        original_keys = set(entry.keys())
        cleaned = clean_entry(entry)
        cleaned_keys = set(cleaned.keys())
        
        # Contar cambios
        if original_keys != cleaned_keys:
            entries_modified += 1
            removed = original_keys - cleaned_keys
            if removed:
                for key in removed:
                    if entry.get(key) is None:
                        entries_with_null += 1
        
        if cleaned.get("word"):  # Solo agregar si tiene palabra
            cleaned_data.append(cleaned)
    
    print(f"  • Entradas con campos nulos: {entries_with_null}")
    print(f"  • Entradas modificadas: {entries_modified}")
    print(f"  • Entradas válidas finales: {len(cleaned_data)}")
    
    # Guardar
    os.makedirs(output_dir, exist_ok=True)
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(cleaned_data, f, ensure_ascii=False, indent=2)
    
    file_size = output_file.stat().st_size / (1024 * 1024)
    print(f"\n✓ Guardado: {output_file.name} ({file_size:.2f} MB)")
    
    return len(cleaned_data)


# ============================================================================
# MAIN
# ============================================================================

import os

print("\n╔════════════════════════════════════════════════════════════════════════════╗")
print("║              VALIDADOR Y LIMPIADOR DE DICCIONARIOS A FALA               ║")
print("╚════════════════════════════════════════════════════════════════════════════╝")

# Procesar Diccionario Fala → Español
input_fala = output_dir / "Dicc_App_2021.json"
output_fala = output_dir / "fala_spanish.json"  # Nuevo nombre

if input_fala.exists():
    count_fala = process_dictionary(input_fala, output_fala, "fala_spanish")
else:
    print(f"❌ No encontrado: {input_fala}")
    count_fala = 0

# Procesar Diccionario Español → Fala
input_spanish = output_dir / "Dicc_revers_App_2021.json"
output_spanish = output_dir / "spanish_fala.json"  # Nuevo nombre

if input_spanish.exists():
    count_spanish = process_dictionary(input_spanish, output_spanish, "spanish_fala")
else:
    print(f"❌ No encontrado: {input_spanish}")
    count_spanish = 0

print(f"\n{'='*80}")
print("✅ PROCESAMIENTO COMPLETADO")
print(f"{'='*80}")
print(f"\nRESUMEN:")
print(f"  • Fala → Español: {count_fala} entradas válidas")
print(f"  • Español → Fala: {count_spanish} entradas válidas")
print(f"  • TOTAL: {count_fala + count_spanish} entradas")
print(f"\nNUEVOS ARCHIVOS:")
print(f"  ✓ data/output/fala_spanish.json")
print(f"  ✓ data/output/spanish_fala.json")
print(f"\n{'='*80}\n")
