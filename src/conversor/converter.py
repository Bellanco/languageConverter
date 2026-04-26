#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Conversor XHTML → JSON Bidireccional CON CONSOLIDACIÓN
Consolida palabras duplicadas en arrays de traducciones
"""

import json
import html
import re
import uuid
from pathlib import Path
from bs4 import BeautifulSoup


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


def collect_dialect_labels(node):
    """Recolecta etiquetas de dialectos (L, M, V) concatenadas."""
    if node is None:
        return None
    
    # Buscar dialectos: primero con lang='fax', si no, cualquier span en el contenedor
    labels = []
    dialect_container = node.select_one(".dialectlabelsrs")
    
    if dialect_container:
        for d in dialect_container.select(".abbreviation span[lang='fax']"):
            text = raw_text_of(d)
            if text:
                labels.append(text)
        
        # Si no hay spans con lang='fax', intentar sin atributo
        if not labels:
            for d in dialect_container.select(".abbreviation span"):
                text = raw_text_of(d)
                if text:
                    labels.append(text)
    
    return "".join(labels) if labels else None


def extract_entries_bidirectional(xhtml_file, is_reverse):
    """
    Parsea XHTML y extrae entradas crudas.
    Si is_reverse=False: word=mainheadword (Fala), translation=gloss (Español)
    Si is_reverse=True:  word=gloss (Español), translation=mainheadword (Fala)
    """
    
    with open(xhtml_file, 'r', encoding='utf-8') as f:
        soup = BeautifulSoup(f.read(), 'html.parser')
    
    entries = []
    
    for entry_elem in soup.find_all("div", class_="entry"):
        entry_id = entry_elem.get("id") or str(uuid.uuid4())
        
        # Extraer palabra Fala (mainheadword)
        main = entry_elem.find("span", class_="mainheadword")
        word_fala = None
        if main:
            # Buscar primero con lang='fax', luego <a>, luego el span completo
            fax_span = main.find("span", attrs={"lang": "fax"})
            if fax_span:
                a_tag = fax_span.find("a")
                word_fala = raw_text_of(a_tag or fax_span)
            else:
                a_tag = main.find("a")
                word_fala = raw_text_of(a_tag or main)
        
        word_fala = clean_text(word_fala)
        if not word_fala:
            continue
        
        # Extraer traducción Español (gloss)
        gloss = entry_elem.find("span", class_="gloss")
        translation_es = None
        if gloss:
            es_span = gloss.find("span", attrs={"lang": "es"})
            translation_es = raw_text_of(es_span or gloss)
        translation_es = clean_text(translation_es)
        
        # Extraer información gramatical
        grammatical_info = None
        shared = entry_elem.find("span", class_="sharedgrammaticalinfo")
        if shared:
            pos = shared.find("span", class_="partofspeech")
        else:
            pos = entry_elem.find("span", class_="partofspeech")
        grammatical_info = clean_text(raw_text_of(pos)) if pos else None
        
        # Extraer dialectos
        dialects = collect_dialect_labels(entry_elem)
        
        # Extraer definiciones
        definitions = []
        seen_defs = set()
        for def_elem in entry_elem.select(".definition"):
            def_text = clean_text(raw_text_of(def_elem))
            # Evitar duplicados
            if def_text and def_text not in seen_defs:
                definitions.append(def_text)
                seen_defs.add(def_text)
        
        # Extraer nombre científico
        scientific_name = None
        sci = entry_elem.find("span", class_="scientificname")
        if sci:
            scientific_name = clean_text(raw_text_of(sci))
        
        # Determinar palabra y traducción según dirección
        if is_reverse:
            word = translation_es if translation_es else None
            translation = word_fala
        else:
            word = word_fala
            translation = translation_es
        
        if not word:
            continue
        
        # Construir entrada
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
    """Elimina campos null o vacíos. Reemplaza null por "" en campos requeridos."""
    result = {}
    for key, value in entry.items():
        # Campos que NUNCA deben ser null (requeridos por modelo Android)
        if key in ("id", "word", "grammaticalInfo"):
            result[key] = value if value is not None and value != "" else ""
        
        # Tratar especialmente los arrays de traducciones
        elif key == "translations" and isinstance(value, list):
            # Filtrar traducciones con translation null o vacía
            cleaned_translations = []
            for t in value:
                if isinstance(t, dict):
                    trans_text = t.get("translation")
                    if trans_text is not None and trans_text != "":
                        # Limpiar traducciones: asegurar que dialects sea string
                        clean_trans = {
                            "translation": trans_text,
                            "dialects": t.get("dialects") if t.get("dialects") else ""
                        }
                        cleaned_translations.append(clean_trans)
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


def consolidate_entries(entries):
    """
    Consolida entradas agrupando por palabra.
    Agrupa traducciones en array con dialectos deduplicados.
    """
    consolidated = {}
    
    for entry in entries:
        word = entry.get("word")
        if not word:
            continue
        
        if word not in consolidated:
            # Primera vez: crear estructura base
            consolidated[word] = {
                "id": entry.get("id"),
                "word": word,
                "translations": []
            }
            # Agregar campos opcionales (NOTA: scientificName está obsoleto, no incluir)
            if entry.get("grammaticalInfo"):
                consolidated[word]["grammaticalInfo"] = entry.get("grammaticalInfo")
            if entry.get("definitions"):
                consolidated[word]["definitions"] = entry.get("definitions")
        
        # Crear entrada de traducción solo si hay algo que traducir
        translation = entry.get("translation")
        if translation:
            translation_entry = {
                "translation": translation,
                "dialects": deduplicate_dialects(entry.get("dialects"))
            }
            
            # Evitar duplicados (comparación by dict values)
            if translation_entry not in consolidated[word]["translations"]:
                consolidated[word]["translations"].append(translation_entry)
    
    # Convertir a lista y limpiar campos nulos/vacíos
    result = []
    for entry in consolidated.values():
        cleaned = clean_entry(entry)
        if cleaned.get("translations"):  # Solo incluir si hay traducciones
            result.append(cleaned)
    
    return result


def save_json(data, output_path):
    """
    Guarda datos a JSON con UTF-8 encoding puro.
    - ensure_ascii=False: Preserva acentos (á, é, ñ, etc.)
    - encoding='utf-8': Garantiza encoding correcto
    - Limpia caracteres corruptos
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Limpiar caracteres corruptos antes de guardar
    cleaned_data = _clean_corrupted_chars(data)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(cleaned_data, f, ensure_ascii=False, indent=2)


def _clean_corrupted_chars(obj):
    """Limpia caracteres corruptos en strings (Ó → ó, etc.)"""
    if isinstance(obj, dict):
        return {k: _clean_corrupted_chars(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [_clean_corrupted_chars(item) for item in obj]
    elif isinstance(obj, str):
        # Reparar caracteres corruptos típicos
        return obj.replace('Ó', 'ó').replace('Á', 'á').replace('É', 'é').replace('Í', 'í').replace('Ú', 'ú')
    else:
        return obj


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
    
    print(f"  Leyendo: {input_file}")
    
    if not input_file.exists():
        raise FileNotFoundError(f"Archivo no encontrado: {input_file}")
    
    # Extraer entradas crudas del XHTML
    entries = extract_entries_bidirectional(str(input_file), is_reverse=is_reverse)
    print(f"  → Extracción: {len(entries)} entradas")
    
    # Consolidar duplicados
    consolidated = consolidate_entries(entries)
    print(f"  → Consolidación: {len(consolidated)} entradas únicas")
    
    # Guardar
    save_json(consolidated, output_file)
    print(f"  → Guardado: {output_file.name}")

