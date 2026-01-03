@echo off
REM =====================================
REM Levantar proyecto Django desde cualquier lugar
REM =====================================

REM Ruta absoluta a tu proyecto
SET PROJECT_DIR=C:\Users\Desktop\tienda_laptops_django

REM Ruta al entorno virtual
SET VENV_DIR=%PROJECT_DIR%\.venv\Scripts

REM Ir al directorio del proyecto
cd /d %PROJECT_DIR%

REM Activar entorno virtual
call %VENV_DIR%\activate.bat

REM Migrar base de datos (opcional)
python manage.py migrate

REM Abrir navegador automáticamente
start http://127.0.0.1:8000/

REM Levantar servidor Django
python manage.py runserver 127.0.0.1:8000

pause
