@echo off
cd /d "%~dp0"
set "PYTHONPATH=%CD%\.deps"
if exist .venv\Scripts\python.exe set "PATH=%CD%\.venv\Scripts;%PATH%"
python manage.py migrate && python manage.py demo && python manage.py runserver --noreload
pause
