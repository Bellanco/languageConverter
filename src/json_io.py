#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Conversor XHTML → JSON | A FALA Dictionary
Módulo de serialización JSON
"""

import json
from typing import List, Dict
from pathlib import Path


def save_json(entries: List[Dict], output_file: str, pretty: bool = True) -> None:
    """
    Guarda entradas en JSON con encoding UTF-8.
    
    Args:
        entries: Lista de diccionarios de entradas
        output_file: Ruta del archivo de salida
        pretty: Si True, formatea JSON con indentación
    """
    
    # Crea el directorio si no existe
    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_file, 'w', encoding='utf-8') as f:
        if pretty:
            json.dump(entries, f, ensure_ascii=False, indent=2)
        else:
            json.dump(entries, f, ensure_ascii=False)
    
    print(f"✓ JSON guardado: {output_file}")
    print(f"  Total de entradas: {len(entries)}")


def load_json(json_file: str) -> List[Dict]:
    """Carga entradas desde archivo JSON."""
    with open(json_file, 'r', encoding='utf-8') as f:
        return json.load(f)


def show_sample(entries: List[Dict], count: int = 3) -> None:
    """Muestra muestra de primeras entradas."""
    print(f"\n{'='*70}")
    print(f"MUESTRA: Primeras {count} entradas")
    print(f"{'='*70}\n")
    
    for i, entry in enumerate(entries[:count], 1):
        print(f"[{i}] {entry['word']}")
        print(json.dumps(entry, ensure_ascii=False, indent=2))
        print()
