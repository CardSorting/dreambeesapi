@echo off
echo Stopping Django server...
taskkill /f /im python.exe >nul 2>&1

echo Waiting for processes to stop...
timeout /t 2 /nobreak >nul

echo Starting Django server with updated settings...
cd api
python manage.py runserver 0.0.0.0:8000
