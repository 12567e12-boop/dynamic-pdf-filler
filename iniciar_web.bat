@echo off
cd /d "%~dp0"
title PDF Web Tool - Iniciando...

echo ===================================
echo  Configurando el entorno de PDF Web Tool
echo ===================================
echo.

REM Verificar Python
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Python no está instalado o no está en el PATH
    pause
    exit /b
)

echo 3. Activando entorno virtual...
call dreacht_venv\Scripts\activate
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] No se pudo activar el entorno virtual
    pause
    exit /b
)

echo 7. Aplicando migraciones...
python manage.py makemigrations
python manage.py migrate



echo.
echo ===================================
echo  ¡Configuración completada!
echo.
echo  Para acceder a la aplicación:
echo  1. Abre tu navegador web
echo  2. Ingresa: http://127.0.0.1:8000/
echo.
echo  Para el panel de administración:
echo  http://127.0.0.1:8000/admin/
echo  Usuario: admin
echo  (La contraseña la configuraste durante la instalación)
echo.
echo  Presiona cualquier tecla para iniciar el servidor...
echo ===================================
title PDF Web Tool - Listo para iniciar
pause >nul

title PDF Web Tool - Servidor en ejecución
echo.
echo Iniciando servidor de desarrollo...
echo Presiona Ctrl+C para detener el servidor cuando termines.
echo.

python manage.py runserver

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [ERROR] No se pudo iniciar el servidor
    pause
)

title PDF Web Tool - Detenido

pause