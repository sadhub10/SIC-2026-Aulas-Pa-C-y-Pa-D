@echo off
chcp 65001 >nul
cd /d "%~dp0"
for %%Y in (2007 2019 2025) do if not exist data\maule_%%Y.csv powershell -NoProfile -Command "Expand-Archive -Force data\maule_%%Y.zip data"
python -m pip install -r requirements.txt -q
python src\app_grafica.py
