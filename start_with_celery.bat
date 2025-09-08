@echo off
echo DreamBees API - Integrated Startup
echo ===================================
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
echo Choose startup method:
echo 1. Auto-start (Django + Celery in same process) - RECOMMENDED
echo 2. Management Command (Django + Celery integrated)
echo 3. Separate Windows (Django and Celery in different windows)
echo 4. Django Only (no Celery worker)
echo 5. Test Setup
echo 6. Exit
echo.

set /p choice="Enter your choice (1-6): "

if "%choice%"=="1" goto auto_start
if "%choice%"=="2" goto management_command
if "%choice%"=="3" goto separate_windows
if "%choice%"=="4" goto django_only
if "%choice%"=="5" goto test_setup
if "%choice%"=="6" goto exit
echo Invalid choice. Please try again.
goto :eof

:auto_start
echo.
echo 🚀 Starting DreamBees API with auto-started Celery worker...
echo This will start Django server and automatically start Celery worker in the background.
echo Press Ctrl+C to stop both services.
echo ================================================================
cd api
python manage.py runserver
goto end

:management_command
echo.
echo 🚀 Starting DreamBees API with integrated Celery worker...
echo This uses a custom management command to run both services.
echo Press Ctrl+C to stop both services.
echo ================================================================
cd api
python manage.py runserver_with_celery
goto end

:separate_windows
echo.
echo 🚀 Starting both services in separate windows...
start "Celery Worker" cmd /k "cd api && python -m celery -A dreambees_api worker --loglevel=info --pool=solo"
timeout /t 3 /nobreak >nul
start "Django Server" cmd /k "cd api && python manage.py runserver"
echo.
echo ✅ Both services started in separate windows!
echo - Celery Worker: Processing background tasks
echo - Django Server: http://localhost:8000
goto end

:django_only
echo.
echo 🌐 Starting Django server only (no Celery worker)...
echo Note: Background tasks will not be processed without Celery worker.
echo ================================================================
cd api
python manage.py runserver
goto end

:test_setup
echo.
echo 🧪 Running setup tests...
echo ========================
cd api
python test_full_setup.py
echo.
pause
goto :eof

:end
pause

:exit
echo Goodbye!
exit /b 0
