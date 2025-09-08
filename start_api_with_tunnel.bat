@echo off
echo ========================================
echo Starting DreamBees API with Cloudflare Tunnel
echo ========================================

REM Change to API directory
cd /d "%~dp0api"

REM Check if virtual environment exists
if not exist "venv" (
    echo Virtual environment not found. Creating one...
    python -m venv venv
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Install/update requirements
echo Installing requirements...
pip install -r requirements.txt

REM Start Redis (if not running)
echo Starting Redis...
start /B redis-server

REM Wait a moment for Redis to start
timeout /t 3 /nobreak >nul

REM Start Celery worker in background
echo Starting Celery worker...
start /B celery -A dreambees_api worker --loglevel=info

REM Wait a moment for Celery to start
timeout /t 3 /nobreak >nul

REM Start Django development server
echo Starting Django API server...
start /B python manage.py runserver 0.0.0.0:8000

REM Wait for Django to start
timeout /t 5 /nobreak >nul

REM Go back to root directory
cd /d "%~dp0"

REM Check if tunnel is configured
if not exist config.yml (
    echo.
    echo ========================================
    echo Tunnel Configuration Required
    echo ========================================
    echo.
    echo Your API is running on http://localhost:8000
    echo But you need to configure the Cloudflare tunnel first.
    echo.
    echo Run these commands in order:
    echo 1. install_cloudflared.bat
    echo 2. create_tunnel.bat
    echo 3. configure_tunnel.bat
    echo 4. start_tunnel.bat
    echo.
    echo Or run: setup_cloudflare_tunnel.bat (automated setup)
    echo.
    pause
    exit /b 0
)

echo.
echo ========================================
echo Starting Cloudflare Tunnel
echo ========================================
echo.
echo Your API is running on: http://localhost:8000
echo Starting tunnel to make it publicly accessible...
echo.
echo Press Ctrl+C to stop both the API and tunnel.
echo.

REM Start the tunnel
cloudflared tunnel --config config.yml run dreambees-api
