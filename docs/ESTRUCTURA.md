# A FALA Dictionary - Estructura del Proyecto

## 📁 Estructura de Carpetas

```
aFala-Dictionary/
│
├── 📂 src/                           # Código fuente principal
│   ├── __init__.py
│   ├── config.py                     # Configuración centralizada
│   │
│   ├── 📂 conversor/                 # Módulo de conversión XHTML → JSON
│   │   ├── __init__.py
│   │   └── converter.py              # Lógica principal de conversión
│   │
│   ├── 📂 validator/                 # Módulo de validación y limpieza
│   │   ├── __init__.py
│   │   ├── cleaner.py                # Limpieza y validación de datos
│   │   └── verifier.py               # Verificación final de integridad
│   │
│   ├── 📂 utils/                     # Utilidades compartidas
│   │   ├── __init__.py
│   │   ├── text_utils.py             # Funciones de procesamiento de texto
│   │   └── json_io.py                # Lectura/escritura de JSON
│   │
│   └── 📂 models/                    # Modelos de datos
│       ├── __init__.py
│       └── data_models.py            # Definiciones de estructuras
│
├── 📂 scripts/                       # Scripts de ejecución (.bat)
│   ├── convert.bat                   # Ejecutar conversor
│   ├── validate.bat                  # Ejecutar validador
│   └── clean.bat                     # Limpiar archivos obsoletos
│
├── 📂 data/                          # Datos (entrada y salida)
│   ├── 📂 input/                     # Archivos XHTML originales
│   │   ├── Dicc_App_2021.xhtml       # Diccionario Fala → Español
│   │   └── Dicc_revers_App_2021.xhtml # Diccionario Español → Fala
│   │
│   └── 📂 output/                    # Archivos JSON finales (SALIDA PRINCIPAL)
│       ├── fala_spanish.json         # ✅ Diccionario Fala → Español (2.41 MB)
│       ├── spanish_fala.json         # ✅ Diccionario Español → Fala (2.34 MB)
│       └── .gitkeep                  # Mantiene la carpeta en git
│
├── 📂 docs/                          # Documentación
│   ├── README.md                     # Documentación principal
│   ├── ESTRUCTURA.md                 # Este archivo
│   ├── GUIA_IMPLEMENTACION_ANDROID.md # Guía para Android
│   ├── VALIDACION_COMPLETA.md        # Validaciones y garantías
│   ├── CHANGELOG.md                  # Historial de cambios
│   └── API.md                        # Referencia de API
│
├── 📂 tests/                         # Tests (cuando sea necesario)
│   └── __init__.py
│
├── .venv/                            # Entorno virtual Python (no en git)
│
├── 📄 .gitignore                     # Configuración de Git
├── 📄 .github/                       # Configuración de GitHub
├── 📄 README.md                      # Documentación principal del proyecto
├── 📄 requirements.txt               # Dependencias Python
│
├── 📄 convert.py                     # Script principal: Conversor
├── 📄 validate.py                    # Script principal: Validador
│
└── 📄 DictionaryModels.kt            # Modelos Kotlin para Android

```

## 📊 Relación entre Archivos

### Flujo de Conversión

```
1. ENTRADA (XHTML)
   ├─ Dicc_App_2021.xhtml ──────────┐
   └─ Dicc_revers_App_2021.xhtml ───┤
                                     │
2. PROCESAMIENTO (src/conversor/)    │
   ├─ Parser XHTML                   │
   ├─ Extractor de datos             ├─→ convert.py (script principal)
   ├─ Consolidador de duplicados     │
   └─ Normalizador de dialects       │
                                     │
3. SALIDA INTERMEDIA                 │
   ├─ Dicc_App_2021.json  (raw)      ├─→ validar.py (script de validación)
   └─ Dicc_revers_App_2021.json (raw)│
                                     │
4. VALIDACIÓN Y LIMPIEZA (src/validator/)  │
   ├─ Limpiador de dialects          │
   ├─ Eliminador de campos nulos     │
   └─ Verificador de integridad      │
                                     │
5. SALIDA FINAL (data/output/) ◄────┘
   ├─ fala_spanish.json      ✅ LISTO
   └─ spanish_fala.json      ✅ LISTO
```

## 🔧 Módulos Principales

### src/conversor/converter.py
- **Función principal**: `convert_xhtml_to_json()`
- **Responsabilidades**:
  - Parseo de archivos XHTML
  - Extracción de palabras, traducciones y dialects
  - Consolidación de palabras duplicadas
  - Generación de JSON

### src/validator/cleaner.py
- **Función principal**: `clean_json_files()`
- **Responsabilidades**:
  - Validación de dialects (solo L, M, V)
  - Eliminación de dialects duplicados (LMVLMV → LMV)
  - Eliminación de campos nulos
  - Renombramiento de archivos

### src/validator/verifier.py
- **Función principal**: `verify_all()`
- **Responsabilidades**:
  - Verificación de integridad de datos
  - Validación de estructura JSON
  - Análisis de estadísticas
  - Reporte de calidad

## 📋 Archivos de Configuración

### src/config.py
Centraliza todas las configuraciones:
- Rutas de archivos (entrada/salida)
- Nombres de archivos JSON finales
- Definiciones de dialectos
- Constantes de validación

## 🚀 Cómo Usar

### Convertir XHTML → JSON
```bash
# Windows
scripts\convert.bat

# Linux/Mac
python convert.py
```

### Validar y limpiar
```bash
# Windows
scripts\validate.bat

# Linux/Mac
python validate.py
```

### Limpiar archivos obsoletos
```bash
# Windows
scripts\clean.bat
```

## 📦 Dependencias

Ver `requirements.txt`:
- BeautifulSoup4 (parsing XHTML)
- Estándar library (json, pathlib)

## ✅ Archivos Finales

**Listos para producción en `data/output/`**:
- `fala_spanish.json` (Fala → Español, 13,735 entradas)
- `spanish_fala.json` (Español → Fala, 9,178 entradas)

**Ambos archivos han sido validados y optimizados para Android** ✅
