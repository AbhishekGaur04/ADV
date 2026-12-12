@echo off
cd /d "%~dp0"
python --version >nul 2>nul
if %errorlevel% equ 0 (
    python -m http.server 8000 --bind 127.0.0.1 --directory dist %*
) else (
    py -3 -m http.server 8000 --bind 127.0.0.1 --directory dist %*
)
