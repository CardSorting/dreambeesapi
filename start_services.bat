@echo off
echo Starting DreamBees API Services...
echo ====================================

REM Check if Redis is running
echo Checking Redis status...
netstat -an | findstr :6379 >nul
if %ERRORLEVEL% EQU 0 (
    echo ✅ Redis is already running on port 6379
) else (
    echo ❌ Redis is not running. Please start Redis service first.
    echo You can start it with: net start redis
    pause
    exit /b 1
)

REM Navigate to API directory
cd api

echo.
echo Starting Celery worker...
echo Press Ctrl+C to stop the worker
echo ====================================

REM Start Celery worker
python -m celery -A dreambees_api worker --loglevel=info --pool=solo

pause
