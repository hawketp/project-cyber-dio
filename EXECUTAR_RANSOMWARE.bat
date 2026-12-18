@echo off
cd /d "%~dp0"
call .venv\Scripts\activate.bat
python ransomware\simulacao.py
pause
