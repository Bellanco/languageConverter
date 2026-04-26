# Scripts de Diagnóstico

## Propósito
Estos scripts se usan para **investigar y resolver problemas** en los JSONs generados.

## Scripts Disponibles

### `find_problematic_entry.py`
Busca y analiza entradas problemáticas específicas
- Encuentra entradas con ID específico
- Muestra estructura interna
- Verifica consistencia

### `check_json_issues.py`
Validación general de integridad JSON
- Verifica campos requeridos
- Detecta tipos de datos incorrectos
- Encuentra valores null problemáticos

### `check_kotlin_compatibility.py`
Verifica compatibilidad específica con modelo Kotlin
- Valida estructura esperada por Android
- Detecta campos null donde no deben estar
- Analiza arrays de traducciones

### `check_problem_chars.py`
Busca caracteres problemáticos
- Caracteres de control
- Caracteres de ancho cero
- BOM characters

### `check_special_chars.py`
Análisis de caracteres especiales
- Comillas curvas (", ", ', ')
- Dashes (–, —)
- Números en strings

### `deep_scan_corruption.py`
Escaneo ultra-profundo para corrupción
- Validación a nivel de bytes
- Re-parseo de JSON
- Análisis de tamaños

### `validate_kotlin_model.py`
Validación específica del modelo Kotlin WordModel
- Verificación de tipos
- Campos requeridos
- Valores null en campos non-nullable

### `fix_null_fields.py`
Corrección automática de campos null
- Reemplaza `null` por `""` donde corresponde
- Normaliza estructuras

## Flujo de Troubleshooting

Si hay problemas:

1. **Ejecutar auditoría rápida:**
   ```bash
   python tools/audit_json_android.py
   ```

2. **Si falla, ejecutar diagnósticos:**
   ```bash
   python diagnostics/find_problematic_entry.py
   python diagnostics/check_kotlin_compatibility.py
   ```

3. **Si detecta problemas, usar fixes:**
   ```bash
   python diagnostics/fix_null_fields.py
   ```

4. **Re-validar:**
   ```bash
   python tools/cleanup_json.py
   python tools/audit_json_android.py
   ```
