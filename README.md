# Diccionario A FALA - Conversor XHTML a JSON

[![Estado](https://img.shields.io/badge/Estado-Listo%20para%20Producci%C3%B3n-brightgreen)](https://github.com)
[![Python](https://img.shields.io/badge/Python-3.7%2B-blue)](https://www.python.org/)
[![Licencia](https://img.shields.io/badge/Licencia-Privada-red)](LICENSE)

**Herramienta profesional para convertir diccionarios XHTML a JSON bidireccional con consolidación de datos, validación completa y optimización para Android.**

---

## Inicio Rápido (30 segundos)

### Windows (Más fácil)
```bash
scripts\convertFalaSpanish.bat      # Fala → Español (con validación automática)
scripts\convertSpanishFala.bat      # Español → Fala (con validación automática)
```

### Python (Cualquier OS)
```bash
python src/convertFalaSpanish.py   # Fala → Español
python src/convertSpanishFala.py   # Español → Fala
python tools/cleanup_json.py       # Limpiar y validar (automático en .bat)
```

**Archivos de salida:** `data/output/fala_spanish.json` y `spanish_fala.json`

**✅ Validación automática incluida** - Los scripts .bat ejecutan limpieza y validación post-generación

---

## Características

### Conversión Bidireccional
- **Fala → Español** (fala_spanish.json)
- **Español → Fala** (spanish_fala.json)

### Consolidación Inteligente de Datos
- Fusión automática de palabras duplicadas
- 4,231 palabras consolidadas
- 22,913 entradas únicas en total
- Conserva toda la información de dialectos

### Validación Completa
- Validación de dialectos (L, M, V únicos por entrada)
- **Eliminación automática de campos obsoletos** (scientificName)
- **Eliminación automática de campos null** (optimización Android)
- **Limpieza UTF-8** (reparación de caracteres corruptos)
- Codificación UTF-8 preservada y verificada
- 100% de integridad de datos verificada
- **Scripts de diagnóstico incluidos** para troubleshooting

### Optimizado para Android
- Estructura JSON libre de null
- Tamaños de archivo optimizados (4.75 MB total)
- Modelos Kotlin incluidos (@Serializable/@Parcelize)
- Compatible con búsqueda binaria

---

## Resultados

| Diccionario | Entradas | Tamaño | Estado |
|---|---|---|---|
| **fala_spanish.json** | 13,208 | ~2.3 MB | ✅ Listo |
| **spanish_fala.json** | 9,178 | ~1.4 MB | ✅ Listo |
| **TOTAL** | 22,386 | ~3.7 MB | ✅ Validado |

**Mejoras Aplicadas:**
- ✅ Campos obsoletos (scientificName): 529 removidos
- ✅ Campos null (grammaticalInfo): 20 corregidos
- ✅ Caracteres corruptos UTF-8: Reparados
- ✅ Validación automática incluida

---

## Estructura del Proyecto

```
Diccionario-A-FALA/
│
├── src/                         Código principal (modular)
│   ├── config.py                   Configuración
│   ├── convertFalaSpanish.py       Conversor: Fala → Español
│   ├── convertSpanishFala.py       Conversor: Español → Fala
│   ├── conversor/
│   │   ├── converter.py            Lógica de conversión y consolidación
│   │   └── __init__.py
│   ├── validator/
│   │   ├── cleaner.py              Limpieza y deduplicación de datos
│   │   ├── verifier.py             Verificación de integridad
│   │   └── __init__.py
│   ├── utils/                      Utilidades compartidas
│   ├── models/                     Estructuras de datos
│   └── __init__.py
│
├── scripts/                     Archivos .bat para Windows
│   ├── convertFalaSpanish.bat      Ejecutar: Fala → Español (Windows)
│   └── convertSpanishFala.bat      Ejecutar: Español → Fala (Windows)
│
├── tools/                       Herramientas de validación y limpieza
│   ├── README.md                   Documentación
│   ├── audit_json_android.py       Auditoría exhaustiva
│   ├── cleanup_json.py             Limpieza y validación automática
│   ├── validate_jsons.py           Validación rápida
│   └── verify_ready.py             Verificación final antes de usar
│
├── diagnostics/                 Scripts de troubleshooting
│   ├── README.md                   Documentación
│   ├── check_json_issues.py
│   ├── check_kotlin_compatibility.py
│   ├── find_problematic_entry.py
│   └── (otros 5 scripts de diagnóstico)
│
├── data/
│   ├── input/                      Archivos XHTML fuente
│   │   ├── Dicc_App_2021.xhtml
│   │   └── Dicc_revers_App_2021.xhtml
│   └── output/                     Salida JSON (FINAL)
│       ├── fala_spanish.json       (2.41 MB, 13,208 entradas)
│       └── spanish_fala.json       (2.34 MB, 9,178 entradas)
│
├── docs/                        Documentación
│   ├── ESTRUCTURA.md               Arquitectura
│   ├── CHANGELOG.md                Historial de versiones
│   ├── VALIDACION_COMPLETA.md      Reporte de validación
│   └── GUIA_IMPLEMENTACION_ANDROID.md  Guía Android
│
├── android/                     Integración Android
│   └── DictionaryModels.kt         Clases de datos Kotlin
│
├── examples/                    Ejemplos de uso
│   └── (ejemplos próximamente)
│
├── tests/                       Pruebas unitarias
│   └── (archivos de prueba)
│
├── requirements.txt                Dependencias Python
├── .gitignore                      Configuración Git
├── README.md                       Este archivo
└── .github/                        Configuración GitHub
```

---

## Instalación y Configuración

### Requisitos Previos
- Python 3.7+
- pip

### Crear Entorno Virtual

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
```

**Linux/Mac:**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

## Flujo de Trabajo Completo

### Opción 1: Windows (Recomendado)
```bash
# Navega al directorio del proyecto
cd "Diccionario-A-FALA"

# Ejecuta el script .bat (incluye limpieza y validación automática)
scripts\convertFalaSpanish.bat

# O para el diccionario inverso:
scripts\convertSpanishFala.bat
```

### Opción 2: Python (Cualquier OS)
```bash
# Generar JSONs
python src/convertFalaSpanish.py
python src/convertSpanishFala.py

# Limpiar y validar automáticamente
python tools/cleanup_json.py

# Verificar antes de usar
python tools/verify_ready.py
```

### Opción 3: Pipeline Completo Personalizado
```bash
# Generar
python src/convertFalaSpanish.py

# Auditar exhaustivamente
python tools/audit_json_android.py

# Si hay problemas, usar diagnósticos
python diagnostics/find_problematic_entry.py
```

**Los scripts .bat hacen TODO automáticamente (conversión + limpieza + validación)**

---

## Ejemplos de Uso

### Cargar Diccionario (Python)
```python
import json

# Cargar diccionario
with open('data/output/fala_spanish.json', 'r', encoding='utf-8') as f:
    diccionario = json.load(f)

# Buscar palabra
palabra = next((p for p in diccionario if p['word'] == 'abaixu'), None)
if palabra:
    print(f"Palabra: {palabra['word']}")
    print(f"Traducción: {palabra.get('translation')}")
    print(f"Dialectos: {palabra.get('dialects')}")
```

### Cargar Diccionario (Kotlin/Android)
```kotlin
import kotlinx.serialization.json.Json
import android.content.Context

class CargadorDiccionario(private val context: Context) {
    fun cargarDiccionarioFala(): List<WordModel> {
        val json = context.assets.open("fala_spanish.json")
            .bufferedReader().use { it.readText() }
        return Json.decodeFromString<List<WordModel>>(json)
    }
    
    fun cargarDiccionarioEspanol(): List<ReverseWordModel> {
        val json = context.assets.open("spanish_fala.json")
            .bufferedReader().use { it.readText() }
        return Json.decodeFromString<List<ReverseWordModel>>(json)
    }
}
```

Ver más en [examples/](examples/)

---

## Estructura del JSON

### Fala → Español (fala_spanish.json)

**Traducción Simple:**
```json
{
  "id": "gf862353d-6854-4472-a40a-6b25b7a9df72",
  "word": "abad, desha",
  "grammaticalInfo": "m. y f.",
  "dialects": "LM",
  "translation": "abad, desa"
}
```

**Múltiples Traducciones:**
```json
{
  "id": "g0b249ebf-2351-4578-affd-7e27b7e0b789",
  "word": "a",
  "grammaticalInfo": "art. deter. f.",
  "dialects": "LMV",
  "translations": [
    {"translation": "la", "dialects": "LMV"},
    {"translation": "a", "dialects": "LMV"}
  ],
  "definitions": ["Pronombre personal 3ª. pers..."]
}
```

### Español → Fala (spanish_fala.json)

```json
{
  "id": "g475c0fe5-141f-4d79-96b1-df3fe87bd8ff",
  "word": "abad, desa",
  "grammaticalInfo": "m. y f.",
  "translations": [
    {"translation": "abad, desa", "dialects": "V"},
    {"translation": "abad, desha", "dialects": "LM"}
  ]
}
```

---

## Dialectos Soportados

| Código | Nombre | Región |
|---|---|---|
| **L** | Lagarteiru | Dialectos occidentales |
| **M** | Mañegu | Dialectos centrales |
| **V** | Valverdeiru | Dialectos orientales |
| **LM**, **LV**, **MV**, **LMV** | Mixto | Válido en múltiples zonas |

---

## Garantías de Calidad de Datos

- **100% Integridad** - Todas las 22,913 entradas validadas
- **Dialectos Únicos** - Sin repeticiones (L, M, V únicos por entrada)
- **Libre de Null** - Todos los campos null eliminados (optimizado Android)
- **Libre de Campos Obsoletos** - scientificName removido automáticamente
- **UTF-8 Preservado y Verificado** - Caracteres especiales intactos (á, é, í, ó, ú, ñ, ü)
- **JSON Válido** - Pasa todas las validaciones
- **Limpieza Automática** - cleanup_json.py elimina impurezas
- **Listo para Producción** - Cero errores detectados

**Herramientas de Validación Incluidas:**
- `tools/audit_json_android.py` - Auditoría exhaustiva (se ejecuta automáticamente)
- `tools/cleanup_json.py` - Limpieza y validación (se ejecuta automáticamente)
- `tools/verify_ready.py` - Verificación rápida pre-despliegue

Ver reporte detallado en [docs/VALIDACION_COMPLETA.md](docs/VALIDACION_COMPLETA.md)

---

## Integración Android

### Paso 1: Copiar Archivos

1. Copiar `data/output/fala_spanish.json` a `app/src/main/assets/`
2. Copiar `data/output/spanish_fala.json` a `app/src/main/assets/`
3. Copiar `android/DictionaryModels.kt` a tu proyecto

### Paso 2: Agregar Dependencias

En tu `build.gradle`:
```gradle
dependencies {
    implementation 'org.jetbrains.kotlinx:kotlinx-serialization-json:1.5.1'
}
```

### Paso 3: Cargar y Usar

```kotlin
val cargador = CargadorDiccionario(context)
val diccionarioFala = cargador.cargarDiccionarioFala()

// Ejemplo de búsqueda
val palabra = diccionarioFala.find { it.word == "abaixu" }
println(palabra?.getMainTranslation()) // "abajo"
```

Guía completa en [docs/GUIA_IMPLEMENTACION_ANDROID.md](docs/GUIA_IMPLEMENTACION_ANDROID.md)

---

## Tecnologías

- **Python 3.7+** - Lenguaje principal
- **BeautifulSoup4** - Análisis XHTML
- **Kotlin 1.8+** - Modelos Android
- **JSON** - Formato de salida
- **Git** - Control de versiones

---

## Documentación

- **[ESTRUCTURA.md](docs/ESTRUCTURA.md)** - Arquitectura completa del proyecto
- **[CHANGELOG.md](docs/CHANGELOG.md)** - Historial de cambios y versiones
- **[VALIDACION_COMPLETA.md](docs/VALIDACION_COMPLETA.md)** - Reporte de validación de datos
- **[GUIA_IMPLEMENTACION_ANDROID.md](docs/GUIA_IMPLEMENTACION_ANDROID.md)** - Guía de integración Android

---

## Solución de Problemas

### Error: "Entorno virtual no encontrado"
```bash
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
```

### Error: "Archivo XHTML no encontrado"
- Verifica que `data/input/Dicc_App_2021.xhtml` exista
- Revisa las rutas en `src/config.py`

### El script .bat no se ejecuta (Windows)
```bash
# Ejecuta desde la raíz del proyecto:
scripts\convertFalaSpanish.bat
# o
scripts\convertSpanishFala.bat
```

### JSON con datos problemáticos
**Ejecuta diagnósticos:**
```bash
# Buscar entradas problemáticas
python diagnostics/find_problematic_entry.py

# Verificar compatibilidad Kotlin
python diagnostics/check_kotlin_compatibility.py

# Validar estructura
python diagnostics/check_json_issues.py
```

### ¿Necesitas más ayuda?
- Consulta [tools/README.md](tools/README.md) para herramientas de validación
- Consulta [diagnostics/README.md](diagnostics/README.md) para troubleshooting
- Revisa la carpeta [docs/](docs/) para documentación detallada

---

## Estadísticas del Proyecto

### Versión Actual: 2.1.0
- **Estado:** Listo para Producción
- **Última Actualización:** 26 de abril de 2026
- **Total de Entradas:** 22,386 (validadas)
- **Tamaño de Archivo:** ~3.7 MB
- **Validación:** 100% aprobada
- **Automatización:** Scripts .bat con limpieza y validación incluida

### Consolidación de Datos
- Palabras duplicadas fusionadas: 4,231
- Errores de dialectos corregidos: 756
- Campos null eliminados: 20
- Campos obsoletos removidos: 529
- Caracteres UTF-8 reparados: 2
- Dialectos sin repeticiones: 100%

### Herramientas Incluidas
- ✅ 3 scripts de herramientas (tools/)
- ✅ 8 scripts de diagnóstico (diagnostics/)
- ✅ 2 scripts .bat mejorados (scripts/)
- ✅ Validación automática post-generación
- ✅ Limpieza automática de datos

---

## Objetivos del Proyecto

**Completados:**
1. ✅ Conversión bidireccional XHTML → JSON
2. ✅ Consolidación automática de duplicados
3. ✅ Validación integral de datos
4. ✅ Salida optimizada para Android
5. ✅ Archivos JSON listos para producción
6. ✅ Documentación profesional
7. ✅ Estructura de código limpia y modular
8. ✅ **Herramientas de limpieza y validación automática**
9. ✅ **Scripts .bat mejorados con validación incluida**
10. ✅ **Sistema de diagnóstico para troubleshooting**

**Próximos Pasos (Opcional):**
- Integración con Android app
- Optimización de rendimiento de búsqueda
- Soporte adicional de dialectos
- Integración con API web

---

## Ejemplos de Código

### Ejecutar Pipeline Completo (Python)

```python
#!/usr/bin/env python3
from src.conversor import convert_xhtml_to_json
from src.validator import clean_json_files, verify_all
from src.config import XHTML_FALA_SPANISH, JSON_FALA_SPANISH

# Convertir
convert_xhtml_to_json(
    input_file=XHTML_FALA_SPANISH,
    output_file=JSON_FALA_SPANISH,
    is_reverse=False
)

# Validar
verify_all({"fala_spanish": JSON_FALA_SPANISH})
```

---

## Consejos

- **¿Prueba rápida?** Ejecuta `scripts\convertFalaSpanish.bat` o `scripts\convertSpanishFala.bat` (Windows)
- **¿Prefieres Python?** Usa `python src/convertFalaSpanish.py` o `python src/convertSpanishFala.py`
- **¿Necesitas Android?** Copia los JSON a `app/src/main/assets/`
- **¿Verificar calidad?** Lee [VALIDACION_COMPLETA.md](docs/VALIDACION_COMPLETA.md)
- **¿Preguntas?** Consulta la carpeta [docs/](docs/)

---

## Licencia

Proyecto Privado - Todos los Derechos Reservados

---

## Soporte

Para problemas o preguntas, consulta la carpeta [docs/](docs/) o revisa el [CHANGELOG.md](docs/CHANGELOG.md).

---

Proyecto Diccionario A FALA | Versión 2.0.0
