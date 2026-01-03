@echo off
REM ===============================
REM Levantar aplicación Django
REM ===============================

REM Ir al directorio del proyecto
cd /d C:\Users\Ares92\Desktop\tienda_laptops_django

REM Activar el entorno virtual
call .venv\Scripts\activate.bat

REM Migrar la base de datos (opcional, solo si hay cambios)
python manage.py migrate

REM Levantar el servidor en el puerto 8000
python manage.py runserver 127.0.0.1:8000

REM Mantener ventana abierta después de cerrar el servidor
pause
