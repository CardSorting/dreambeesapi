@echo off
echo 🚀 DreamBees API - Auto Start
echo =============================
echo.

REM Check if we're in the right directory
if not exist "api\manage.py" (
    echo ❌ Error: manage.py not found. Please run this script from the project root directory.
    echo Current directory: %CD%
    pause
    exit /b 1
)

REM Check Redis connection
echo Checking Redis connection...
python -c "import redis; r = redis.Redis(host='localhost', port=6379, db=0); print('✅ Redis:', r.ping())" 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Redis connection failed. Please start Redis service first.
    echo Run: net start redis
    pause
    exit /b 1
)

echo.
echo ✅ All systems ready!
echo.
echo 🚀 Starting DreamBees API with auto-started Celery worker...
echo This will start Django server and automatically start Celery worker in the background.
echo Press Ctrl+C to stop both services.
echo ================================================================
echo.

cd api
python manage.py runserver
