@echo off
echo Force restarting Django server...

echo Stopping all Python processes...
taskkill /f /im python.exe >nul 2>&1
taskkill /f /im pythonw.exe >nul 2>&1

echo Waiting for processes to stop...
timeout /t 3 /nobreak >nul

echo Starting Django server...
cd api
start "Django Server" python manage.py runserver 0.0.0.0:8000

echo Django server started in background
echo Waiting for server to initialize...
timeout /t 10 /nobreak >nul

echo Testing server...
curl -s https://api.dreambeesart.com/api/v1/health/

pause
