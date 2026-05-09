@echo off
setlocal
cd /d "%~dp0"
echo Building Intelliprompt (uv sync)...
call uv sync
if errorlevel 1 exit /b 1
echo.
echo Ready. Run launch.bat to start Intelliprompt.
