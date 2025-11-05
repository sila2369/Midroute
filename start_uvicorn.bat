@echo off
echo ========================================
echo Starting Uvicorn Server
echo ========================================
echo.

cd /d "%~dp0"
.venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8002

pause
