@echo off
setlocal
set "interprete=%~dp0.venv\Scripts\python.exe"
if not exist "%interprete%" set "interprete=%LOCALAPPDATA%\Avepedia\.venv\Scripts\python.exe"
if not exist "%interprete%" (
    echo Avepedia requiere un entorno de Python con las dependencias de requirements.txt.
    pause
    exit /b 1
)
pushd "%~dp0" || exit /b 1
"%interprete%" -B main.py
set "resultado=%errorlevel%"
popd
if not "%resultado%"=="0" pause
exit /b %resultado%
