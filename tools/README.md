# Herramientas de Validación y Limpieza

## Scripts en esta carpeta

### `audit_json_android.py`
Auditoría exhaustiva de JSONs generados para verificar:
- ✅ UTF-8 válido (sin caracteres corruptos como Â, Ã)
- ✅ Estructura correcta según modelo Android
- ✅ Acentos preservados correctamente
- ✅ Sin campos obsoletos
- ✅ Todos los campos requeridos presentes

**Uso:**
```bash
python tools/audit_json_android.py
```

### `cleanup_json.py`
Limpieza final de JSONs:
- Remover campo `scientificName` (obsoleto)
- Reparar caracteres corruptos (Ó → ó, etc.)
- Mantener estructura pura para Android

**Uso:**
```bash
python tools/cleanup_json.py
```

### `validate_jsons.py`
Validación rápida de integridad JSON

**Uso:**
```bash
python tools/validate_jsons.py
```

## Flujo Recomendado

1. **Después de generar JSONs**, ejecutar:
   ```bash
   python tools/cleanup_json.py
   python tools/audit_json_android.py
   ```

2. **Si todo está OK**, copiar JSONs a Android assets:
   ```
   assets/
   ├── fala_spanish_1_1_0.json
   └── spanish_fala_1_1_0.json
   ```

3. **Si hay problemas**, revisar con scripts de diagnóstico:
   ```bash
   python diagnostics/find_problematic_entry.py
   ```
