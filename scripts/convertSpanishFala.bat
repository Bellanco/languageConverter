@echo off
REM ═══════════════════════════════════════════════════════════════════════════
REM  A FALA DICTIONARY - Conversor Español → Fala
REM ═══════════════════════════════════════════════════════════════════════════

setlocal enabledelayedexpansion

REM Cambiar a directorio del proyecto
cd /d "%~dp0\.."

echo.
echo ╔═══════════════════════════════════════════════════════════════════════════╗
echo ║                   A FALA DICTIONARY CONVERTER                            ║
echo ║              Español → Fala (spanish_fala.json)                          ║
echo ╚═══════════════════════════════════════════════════════════════════════════╝
echo.

REM Verificar si existe .venv
if not exist .venv (
    echo ❌ Error: Entorno virtual no encontrado en %CD%
    echo.
    echo Por favor ejecuta primero:
    echo   python -m venv .venv
    echo   .venv\Scripts\pip install -r requirements.txt
    echo.
    pause
    exit /b 1
)

REM Verificar si existen archivos XHTML de entrada
if not exist data\input\Dicc_revers_App_2021.xhtml (
    echo ❌ Error: Archivo de entrada no encontrado
    echo    data\input\Dicc_revers_App_2021.xhtml
    echo.
    pause
    exit /b 1
)

echo 📝 Generando: spanish_fala.json...
echo.

REM Ejecutar conversor
call .venv\Scripts\python.exe src\convertSpanishFala.py

if %ERRORLEVEL% equ 0 (
    echo.
    echo ✅ Conversión completada exitosamente
    echo.
    echo 🧹 Limpiando y validando...
    call .venv\Scripts\python.exe tools\cleanup_json.py
    echo.
    echo 📁 Archivo generado:
    echo    • data/output/spanish_fala.json
    echo.
    echo 💡 Próximo paso: Copiar JSON a Android assets
    echo    app/src/main/assets/spanish_fala_1_1_0.json
    echo.
) else (
    echo.
    echo ❌ Error en la conversión
    echo.
    pause
    exit /b %ERRORLEVEL%
)

pause
exit /b 0
