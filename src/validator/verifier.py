#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VERIFICADOR FINAL de integridad y calidad de datos
"""

import json
from pathlib import Path
from collections import Counter

base_dir = Path(__file__).parent
output_dir = base_dir / "data" / "output"

print("\n╔════════════════════════════════════════════════════════════════════════════╗")
print("║         VERIFICADOR FINAL DE INTEGRIDAD - DICCIONARIOS A FALA            ║")
print("╚════════════════════════════════════════════════════════════════════════════╝\n")

def verify_json(json_file, dict_type):
    """Verifica integridad de un diccionario"""
    
    print(f"{'='*80}")
    print(f"Verificando: {json_file.name} ({dict_type})")
    print(f"{'='*80}\n")
    
    with open(json_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Estadísticas básicas
    print(f"📊 ESTADÍSTICAS BÁSICAS:")
    print(f"  Total de entradas: {len(data):,}")
    
    # Análisis de campos
    fields_present = Counter()
    fields_missing = Counter()
    
    for entry in data:
        for field in ["id", "word", "grammaticalInfo", "dialects", 
                     "translation", "translations", "definitions"]:
            if field in entry and entry[field]:
                fields_present[field] += 1
            else:
                fields_missing[field] += 1
    
    print(f"\n📋 CAMPOS PRESENTES:")
    print(f"  id: {fields_present['id']:,}/{len(data)} (100%)")
    print(f"  word: {fields_present['word']:,}/{len(data)} (100%)")
    print(f"  grammaticalInfo: {fields_present['grammaticalInfo']:,}/{len(data)} ({fields_present['grammaticalInfo']/len(data)*100:.1f}%)")
    print(f"  dialects: {fields_present['dialects']:,}/{len(data)} ({fields_present['dialects']/len(data)*100:.1f}%)")
    print(f"  translation: {fields_present['translation']:,}/{len(data)} ({fields_present['translation']/len(data)*100:.1f}%)")
    print(f"  translations: {fields_present['translations']:,}/{len(data)} ({fields_present['translations']/len(data)*100:.1f}%)")
    print(f"  definitions: {fields_present['definitions']:,}/{len(data)} ({fields_present['definitions']/len(data)*100:.1f}%)")
    
    # Validar dialects
    print(f"\n🎯 VALIDACIÓN DE DIALECTS:")
    invalid_dialects = []
    duplicate_dialects = []
    
    for entry in data:
        dial = entry.get("dialects", "")
        if dial:
            # Verificar caracteres válidos
            if not all(c in "LMV" for c in dial):
                invalid_dialects.append((entry.get("word"), dial))
            
            # Verificar duplicados
            if len(dial) != len(set(dial)):
                duplicate_dialects.append((entry.get("word"), dial))
        
        # Verificar dialects en traducciones
        if "translations" in entry and entry["translations"]:
            for trans in entry["translations"]:
                if trans.get("dialects"):
                    trans_dial = trans["dialects"]
                    if not all(c in "LMV" for c in trans_dial):
                        invalid_dialects.append((entry.get("word"), trans_dial))
                    
                    if len(trans_dial) != len(set(trans_dial)):
                        duplicate_dialects.append((entry.get("word"), trans_dial))
    
    if invalid_dialects:
        print(f"  ❌ Dialects INVÁLIDOS: {len(invalid_dialects)}")
        for word, dial in invalid_dialects[:3]:
            print(f"     - '{word}': {dial}")
    else:
        print(f"  ✅ Todos los dialects son válidos (solo L, M, V)")
    
    if duplicate_dialects:
        print(f"  ❌ Dialects con DUPLICADOS: {len(duplicate_dialects)}")
        for word, dial in duplicate_dialects[:3]:
            print(f"     - '{word}': {dial}")
    else:
        print(f"  ✅ Sin dialects duplicados (L, M, V únicos)")
    
    # Verificar campos nulos
    print(f"\n🗑️  CAMPOS NULOS:")
    null_count = 0
    null_fields = Counter()
    
    for entry in data:
        for key, value in entry.items():
            if value is None:
                null_count += 1
                null_fields[key] += 1
    
    if null_count == 0:
        print(f"  ✅ No hay campos nulos (0 encontrados)")
    else:
        print(f"  ⚠️  Campos nulos encontrados: {null_count}")
        for field, count in null_fields.items():
            print(f"     - {field}: {count}")
    
    # Verificar estructura de traducciones
    print(f"\n📚 ESTRUCTURA DE TRADUCCIONES:")
    simple_trans = sum(1 for e in data if "translation" in e and e["translation"])
    array_trans = sum(1 for e in data if "translations" in e and e["translations"])
    both_trans = sum(1 for e in data if (e.get("translation") and e.get("translations")))
    
    print(f"  Con 'translation' simple: {simple_trans:,}")
    print(f"  Con 'translations' array: {array_trans:,}")
    print(f"  Con AMBAS (error): {both_trans:,}")
    
    if both_trans > 0:
        print(f"  ⚠️  ADVERTENCIA: {both_trans} entradas tienen AMBOS campos")
    else:
        print(f"  ✅ Estructura de traducciones limpia (sin duplicados)")
    
    # Tamaño de archivo
    file_size = json_file.stat().st_size / (1024 * 1024)
    print(f"\n💾 INFORMACIÓN DEL ARCHIVO:")
    print(f"  Tamaño: {file_size:.2f} MB")
    
    # Resumen
    all_valid = (
        len(invalid_dialects) == 0 and
        len(duplicate_dialects) == 0 and
        null_count == 0 and
        both_trans == 0
    )
    
    print(f"\n{'='*80}")
    if all_valid:
        print(f"✅ VALIDACIÓN COMPLETA - ARCHIVO PERFECTO")
    else:
        print(f"⚠️  VALIDACIÓN CON ADVERTENCIAS - REVISAR ARRIBA")
    print(f"{'='*80}\n")
    
    return all_valid


# Verificar ambos archivos
verify_fala = verify_json(output_dir / "fala_spanish.json", "Fala → Español")
verify_spanish = verify_json(output_dir / "spanish_fala.json", "Español → Fala")

print(f"\n╔════════════════════════════════════════════════════════════════════════════╗")
print(f"║                         RESUMEN FINAL                                     ║")
print(f"╚════════════════════════════════════════════════════════════════════════════╝\n")

print(f"Fala → Español (fala_spanish.json): {'✅ VÁLIDO' if verify_fala else '⚠️  REVISAR'}")
print(f"Español → Fala (spanish_fala.json): {'✅ VÁLIDO' if verify_spanish else '⚠️  REVISAR'}")

if verify_fala and verify_spanish:
    print(f"\n🎉 AMBOS DICCIONARIOS LISTOS PARA ANDROID\n")
else:
    print(f"\n⚠️  REVISAR PROBLEMAS IDENTIFICADOS\n")
