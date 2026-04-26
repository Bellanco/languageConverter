#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Conversor XHTML → JSON Bidireccional CON CONSOLIDACIÓN
Consolida palabras duplicadas en arrays de traducciones
"""

import json
import os
import html
import re
import uuid
from pathlib import Path
from bs4 import BeautifulSoup
from collections import defaultdict


def raw_text_of(element):
    """Extrae texto sin procesar de un elemento."""
    if element is None:
        return None
    return element.get_text(strip=True)


def clean_text(text):
    """Limpia y normaliza texto."""
    if not text:
        return None
    text = html.unescape(text)
    text = re.sub(r'\s+', ' ', text).strip()
    text = text.replace('"', '"').replace('"', '"')
    text = text.replace("'", "'").replace("'", "'")
    return text if text else None


def expand_dialect_markers(text, dialect_map):
    """Expande marcadores de dialectos si es necesario."""
    if not text or not dialect_map:
        return text
    for code, full_name in dialect_map.items():
        text = re.sub(r'\[' + code + r'\]', f'({full_name})', text)
    return text


def collect_dialect_labels(node, dialect_map):
    """Recolecta etiquetas de dialectos (L, M, V) concatenadas."""
    if node is None:
        return None
    
    labels = []
    for d in node.select(".dialectlabelsrs .abbreviation span[lang='fax']"):
        text = raw_text_of(d)
        if text:
            labels.append(text)
    
    if not labels:
        for d in node.select(".dialectlabelsrs .abbreviation span"):
            text = raw_text_of(d)
            if text:
                labels.append(text)
    
    result = "".join(labels) if labels else None
    return result if result else None


def extract_entries_bidirectional(xhtml_file, is_reverse, dialect_map):
    """
    Parsea XHTML y extrae entradas.
    Si is_reverse=False: word=mainheadword (Fala), translation=gloss (Español)
    Si is_reverse=True:  word=gloss (Español), translation=mainheadword (Fala)
    """
    
    with open(xhtml_file, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    entries = []
    used_ids = set()
    
    for entry in soup.find_all("div", class_="entry"):
        entry_id = entry.get("id") or str(uuid.uuid4())
        
        # PALABRA PRINCIPAL (mainheadword - siempre Fala)
        main = entry.find("span", class_="mainheadword")
        word_fala = None
        
        if main:
            fax_spans = main.find_all("span", attrs={"lang": "fax"})
            if fax_spans:
                first_span = fax_spans[0]
                a_tag = first_span.find("a")
                word_fala = raw_text_of(a_tag) if a_tag else raw_text_of(first_span)
            else:
                a_tag = main.find("a")
                word_fala = raw_text_of(a_tag) if a_tag else raw_text_of(main)
        
        word_fala = clean_text(word_fala)
        if not word_fala:
            continue
        
        # TRADUCCIÓN/GLOSA (gloss - siempre Español)
        translation_es = None
        gloss = entry.find("span", class_="gloss")
        if gloss:
            es_spans = gloss.find_all("span", attrs={"lang": "es"})
            if es_spans:
                translation_es = raw_text_of(es_spans[0])
            else:
                translation_es = raw_text_of(gloss)
        
        translation_es = clean_text(translation_es)
        
        # INFORMACIÓN GRAMATICAL
        grammatical_info = None
        shared = entry.find("span", class_="sharedgrammaticalinfo")
        if shared:
            pos = shared.find("span", class_="partofspeech")
            grammatical_info = clean_text(raw_text_of(pos))
        
        if not grammatical_info:
            pos = entry.find("span", class_="partofspeech")
            grammatical_info = clean_text(raw_text_of(pos))
        
        # DIALECTOS
        dialects = collect_dialect_labels(entry, dialect_map)
        
        # DEFINICIONES
        definitions = []
        for d in entry.select(".definition"):
            def_text = clean_text(raw_text_of(d))
            if def_text and def_text not in definitions:
                definitions.append(expand_dialect_markers(def_text, dialect_map))
        
        # NOMBRE CIENTÍFICO
        scientific_name = None
        sci = entry.find("span", class_="scientificname")
        if sci:
            scientific_name = clean_text(raw_text_of(sci))
        
        # Construir entrada según dirección
        if is_reverse:
            word = translation_es if translation_es else None
            translation = word_fala if word_fala else None
        else:
            word = word_fala
            translation = translation_es
        
        if not word:
            continue
        
        if entry_id in used_ids:
            continue
        
        used_ids.add(entry_id)
        
        # Construir diccionario de entrada
        entry_dict = {
            "id": entry_id,
            "word": word,
            "grammaticalInfo": grammatical_info,
            "dialects": dialects,
            "translation": translation,
        }
        
        if scientific_name:
            entry_dict["scientificName"] = scientific_name
        
        if definitions:
            entry_dict["definitions"] = definitions
        
        entries.append(entry_dict)
    
    return entries


def deduplicate_dialects(dialects_str):
    """Deduplica caracteres de dialects (L, M, V)."""
    if not dialects_str:
        return None
    # Mantener orden: L, M, V
    unique_dialects = []
    for char in "LMV":
        if char in dialects_str:
            unique_dialects.append(char)
    return "".join(unique_dialects) if unique_dialects else None


def clean_entry(entry):
    """Elimina campos null o vacíos de una entrada, incluyendo traducciones nulas en arrays."""
    result = {}
    for key, value in entry.items():
        # Tratar especialmente los arrays de traducciones
        if key in ("translations",) and isinstance(value, list):
            # Filtrar traducciones con translation null o vacía
            cleaned_translations = [
                t for t in value 
                if t.get("translation") is not None and t.get("translation") != ""
            ]
            # Solo incluir si quedan traducciones después de limpiar
            if cleaned_translations:
                result[key] = cleaned_translations
        # Otros arrays: incluir si no están vacíos
        elif isinstance(value, list):
            if len(value) > 0:
                result[key] = value
        # Valores escalares: incluir si no son null o vacíos
        elif value is not None and value != "":
            result[key] = value
    return result


def consolidate_entries_normal(entries):
    """
    Consolida entradas de Fala→Español.
    Agrupa por palabra, mantiene traducción como campo simple.
    """
    consolidated = {}
    
    for entry in entries:
        word = entry.get("word")
        
        if word not in consolidated:
            # Primera vez que vemos esta palabra
            consolidated[word] = {
                "id": entry.get("id"),
                "word": word,
                "grammaticalInfo": entry.get("grammaticalInfo"),
                "dialects": deduplicate_dialects(entry.get("dialects")),
                "translations": []
            }
        
        # Agregar traducción
        translation_entry = {
            "translation": entry.get("translation"),
            "dialects": deduplicate_dialects(entry.get("dialects"))
        }
        
        # Evitar traducciones duplicadas
        if translation_entry not in consolidated[word]["translations"]:
            consolidated[word]["translations"].append(translation_entry)
        
        # Agregar campos opcionales de la primera entrada
        if not consolidated[word].get("scientificName") and entry.get("scientificName"):
            consolidated[word]["scientificName"] = entry.get("scientificName")
        
        if not consolidated[word].get("definitions") and entry.get("definitions"):
            consolidated[word]["definitions"] = entry.get("definitions")
    
    result = []
    for entry in consolidated.values():
        # Si solo hay una traducción, simplificar estructura
        if len(entry["translations"]) == 1:
            entry["translation"] = entry["translations"][0]["translation"]
            entry["dialects"] = entry["translations"][0]["dialects"]
            del entry["translations"]
        else:
            # Mantener array de traducciones
            pass
        
        # Limpiar campos null
        cleaned = clean_entry(entry)
        result.append(cleaned)
    
    return result


def consolidate_entries_reverse(entries):
    """
    Consolida entradas de Español→Fala.
    Agrupa por palabra española, agrupa Fala en array con dialectos.
    """
    consolidated = {}
    
    for entry in entries:
        word = entry.get("word")
        
        if word not in consolidated:
            consolidated[word] = {
                "id": entry.get("id"),
                "word": word,
                "grammaticalInfo": entry.get("grammaticalInfo"),
                "translations": []
            }
        
        # Agregar traducción (siempre array)
        translation_entry = {
            "translation": entry.get("translation"),
            "dialects": deduplicate_dialects(entry.get("dialects"))
        }
        
        # Evitar traducciones duplicadas
        if translation_entry not in consolidated[word]["translations"]:
            consolidated[word]["translations"].append(translation_entry)
    
    result = []
    for entry in consolidated.values():
        # Limpiar campos null
        cleaned = clean_entry(entry)
        result.append(cleaned)
    
    return result


def save_json(data, output_path):
    """Guarda datos a JSON con UTF-8 encoding."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"✓ Guardado: {output_path}")


def convert_xhtml_to_json(input_file, output_file, is_reverse=False):
    """
    Convierte un archivo XHTML a JSON con consolidación.
    
    Args:
        input_file (Path): Ruta al archivo XHTML de entrada
        output_file (Path): Ruta al archivo JSON de salida
        is_reverse (bool): Si True, Español→Fala; si False, Fala→Español
    """
    input_file = Path(input_file)
    output_file = Path(output_file)
    
    dialect_map = {"L": "Lagarteiru", "M": "Mañegu", "V": "Valverdeiru"}
    
    print(f"  Leyendo: {input_file}")
    
    if not input_file.exists():
        raise FileNotFoundError(f"Archivo no encontrado: {input_file}")
    
    # Extraer entradas
    entries = extract_entries_bidirectional(
        str(input_file),
        is_reverse=is_reverse,
        dialect_map=dialect_map
    )
    
    print(f"  → Extracción: {len(entries)} entradas")
    
    # Consolidar
    if is_reverse:
        consolidated = consolidate_entries_reverse(entries)
    else:
        consolidated = consolidate_entries_normal(entries)
    
    print(f"  → Consolidación: {len(consolidated)} entradas únicas")
    
    # Guardar
    save_json(consolidated, str(output_file))
    print(f"  → Tamaño final: {len(str(consolidated))} caracteres")


def process_dictionaries():
    """Procesa ambos diccionarios con consolidación."""
    
    print("\n" + "="*70)
    print("CONVERSOR BIDIRECCIONAL CON CONSOLIDACIÓN")
    print("="*70 + "\n")
    
    base_dir = Path(__file__).parent
    input_dir = base_dir / "data" / "input"
    output_dir = base_dir / "data" / "output"
    
    dialect_map = {"L": "Lagarteiru", "M": "Mañegu", "V": "Valverdeiru"}
    
    # Diccionario Normal (Fala → Español)
    print("[1/2] Procesando: Fala → Español")
    xhtml_normal = input_dir / "Dicc_App_2021.xhtml"
    
    if xhtml_normal.exists():
        entries_normal = extract_entries_bidirectional(
            str(xhtml_normal),
            is_reverse=False,
            dialect_map=dialect_map
        )
        
        print(f"  → Extracción: {len(entries_normal)} entradas")
        
        # Consolidar
        consolidated_normal = consolidate_entries_normal(entries_normal)
        print(f"  → Consolidación: {len(consolidated_normal)} entradas únicas")
        
        output_normal = output_dir / "Dicc_App_2021.json"
        save_json(consolidated_normal, str(output_normal))
        print()
    else:
        print(f"  ✗ Archivo no encontrado: {xhtml_normal}\n")
    
    # Diccionario Inverso (Español → Fala)
    print("[2/2] Procesando: Español → Fala")
    xhtml_reverse = input_dir / "Dicc_revers_App_2021.xhtml"
    
    if xhtml_reverse.exists():
        entries_reverse = extract_entries_bidirectional(
            str(xhtml_reverse),
            is_reverse=True,
            dialect_map=dialect_map
        )
        
        print(f"  → Extracción: {len(entries_reverse)} entradas")
        
        # Consolidar con estructura diferente
        consolidated_reverse = consolidate_entries_reverse(entries_reverse)
        print(f"  → Consolidación: {len(consolidated_reverse)} entradas únicas")
        
        output_reverse = output_dir / "Dicc_revers_App_2021.json"
        save_json(consolidated_reverse, str(output_reverse))
        print()
    else:
        print(f"  ✗ Archivo no encontrado: {xhtml_reverse}\n")
    
    print("="*70)
    print("✓ Conversión completada exitosamente")
    print("="*70 + "\n")


if __name__ == "__main__":
    process_dictionaries()
