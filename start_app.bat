@echo off
title YAQOUT PERFUMES - Order Management System
echo ========================================================
echo  Starting YAQOUT PERFUMES Order Management System...
echo ========================================================
cd /d "%~dp0"

:: Start default browser after 1 second delay in background
start "" cmd /c "timeout /t 2 /nobreak >nul && start http://localhost:8080"

:: Start python server
python run_server.py
pause
