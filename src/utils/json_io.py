"""
Utilidades para lectura/escritura de JSON
"""

import json
from pathlib import Path


def load_json(filepath, encoding='utf-8'):
    """
    Carga un archivo JSON.
    
    Args:
        filepath: Ruta al archivo
        encoding: Encoding (default: utf-8)
    
    Returns:
        Datos parseados o None si hay error
    """
    try:
        with open(filepath, 'r', encoding=encoding) as f:
            return json.load(f)
    except Exception as e:
        print(f"❌ Error al cargar {filepath}: {e}")
        return None


def save_json(data, filepath, encoding='utf-8', indent=2):
    """
    Guarda datos a archivo JSON.
    
    Args:
        data: Datos a guardar
        filepath: Ruta del archivo
        encoding: Encoding (default: utf-8)
        indent: Indentación (default: 2)
    
    Returns:
        True si fue exitoso, False si hay error
    """
    try:
        filepath = Path(filepath)
        filepath.parent.mkdir(parents=True, exist_ok=True)
        
        with open(filepath, 'w', encoding=encoding) as f:
            json.dump(data, f, ensure_ascii=False, indent=indent)
        
        size_mb = filepath.stat().st_size / (1024 * 1024)
        print(f"✓ Guardado: {filepath.name} ({size_mb:.2f} MB)")
        
        return True
    except Exception as e:
        print(f"❌ Error al guardar {filepath}: {e}")
        return False
