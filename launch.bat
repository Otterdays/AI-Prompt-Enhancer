@echo off
setlocal
cd /d "%~dp0"
call uv run python -m intelliprompt
if errorlevel 1 pause
