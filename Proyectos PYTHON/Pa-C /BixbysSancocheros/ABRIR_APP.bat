@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist data\rendimiento_estudiantes.csv powershell -NoProfile -Command "Expand-Archive -Force data\rendimiento_estudiantes.zip data"
python -m pip install -r requirements.txt -q
python src\app_grafica.py
