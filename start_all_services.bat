@echo off
echo DreamBees API - Service Starter
echo ================================
echo.

REM Check if we're in the right directory
if not exist "manage.py" (
    echo ❌ Error: manage.py not found. Please run this script from the api directory.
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
echo Choose what to start:
echo 1. Start Celery Worker
echo 2. Start Django Server  
echo 3. Start Both (in separate windows)
echo 4. Run Quick Test
echo 5. Exit
echo.

set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" goto start_celery
if "%choice%"=="2" goto start_django
if "%choice%"=="3" goto start_both
if "%choice%"=="4" goto run_test
if "%choice%"=="5" goto exit
echo Invalid choice. Please try again.
goto :eof

:start_celery
echo.
echo Starting Celery Worker...
echo Press Ctrl+C to stop
echo =========================
python -m celery -A dreambees_api worker --loglevel=info --pool=solo
goto end

:start_django
echo.
echo Starting Django Server...
echo Server will be available at: http://localhost:8000
echo Press Ctrl+C to stop
echo =========================
python manage.py runserver
goto end

:start_both
echo.
echo Starting both services in separate windows...
start "Celery Worker" cmd /k "python -m celery -A dreambees_api worker --loglevel=info --pool=solo"
timeout /t 2 /nobreak >nul
start "Django Server" cmd /k "python manage.py runserver"
echo.
echo ✅ Both services started in separate windows!
echo - Celery Worker: Processing background tasks
echo - Django Server: http://localhost:8000
goto end

:run_test
echo.
echo Running Quick Test...
echo ====================
python quick_test.py
echo.
pause
goto :eof

:end
pause

:exit
echo Goodbye!
exit /b 0
