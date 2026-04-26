@echo off
REM ═══════════════════════════════════════════════════════════════════════════
REM  A FALA DICTIONARY - Conversor Español → Fala
REM ═══════════════════════════════════════════════════════════════════════════

setlocal enabledelayedexpansion

cd /d "%~dp0\.."

echo.
echo ╔═══════════════════════════════════════════════════════════════════════════╗
echo ║                   A FALA DICTIONARY CONVERTER                            ║
echo ║              Español → Fala (spanish_fala.json)                          ║
echo ╚═══════════════════════════════════════════════════════════════════════════╝
echo.

REM Verificar si existe .venv
if not exist .venv (
    echo ❌ Error: Entorno virtual no encontrado
    echo.
    echo Por favor ejecuta primero:
    echo   python -m venv .venv
    echo   .venv\Scripts\pip install -r requirements.txt
    echo.
    pause
    exit /b 1
)

REM Activar entorno virtual
call .venv\Scripts\activate.bat

REM Ejecutar conversor
.venv\Scripts\python.exe src\convertSpanishFala.py

if %ERRORLEVEL% equ 0 (
    echo.
    echo ✅ Conversión completada exitosamente
    echo.
    echo 📁 Archivo generado:
    echo    • data/output/spanish_fala.json
    echo.
) else (
    echo.
    echo ❌ Error en la conversión
    echo.
)

pause
exit /b %ERRORLEVEL%
