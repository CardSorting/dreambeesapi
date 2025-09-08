@echo off
echo DreamBees API - Start Network Services
echo ======================================
echo.

echo 🔍 Your Network Configuration:
echo    Device: DESKTOP-V63D78O
echo    Local IP: 192.168.1.138
echo    Gateway: 192.168.1.1
echo.

echo 📋 Service Options:
echo 1. Start All Services (Django + Celery)
echo 2. Start Django Only
echo 3. Start Celery Only
echo 4. Check Service Status
echo 5. Stop All Services
echo 6. Exit
echo.

set /p choice="Enter your choice (1-6): "

if "%choice%"=="1" goto start_all
if "%choice%"=="2" goto start_django
if "%choice%"=="3" goto start_celery
if "%choice%"=="4" goto check_status
if "%choice%"=="5" goto stop_services
if "%choice%"=="6" goto exit
echo Invalid choice. Please try again.
goto :eof

:start_all
echo.
echo 🚀 Starting All Services for Network Access...
echo.

REM Check if we're in the right directory
if not exist "api\manage.py" (
    echo ❌ Error: manage.py not found. Please run this script from the project root directory.
    echo Current directory: %CD%
    pause
    exit /b 1
)

echo 🔧 Configuring network environment...
if not exist "api\.env" (
    copy "api\.env.network" "api\.env"
    echo ✅ Created .env file with network settings
)

cd api

echo.
echo 🗄️  Running database migrations...
python manage.py migrate

echo.
echo 📁 Collecting static files...
python manage.py collectstatic --noinput

echo.
echo 🧪 Testing GPU access...
python -c "import torch; print('CUDA available:', torch.cuda.is_available()); print('GPU:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'None')"

echo.
echo 🚀 Starting services in separate windows...
echo.

echo Starting Celery worker...
start "DreamBees Celery Worker" cmd /k "cd /d %CD% && celery -A dreambees_api worker --loglevel=info --pool=solo"

echo Waiting 3 seconds for Celery to start...
timeout /t 3 /nobreak >nul

echo Starting Django server...
start "DreamBees Django Server" cmd /k "cd /d %CD% && python manage.py runserver 0.0.0.0:8000"

echo.
echo ✅ All services started!
echo.
echo 🌐 Your API is now accessible at:
echo    Local: http://localhost:8000
echo    Network: http://192.168.1.138:8000
echo    Hostname: http://DESKTOP-V63D78O:8000
echo.
echo 🧪 Test the API:
echo    curl http://192.168.1.138:8000/health/
echo.
echo 📊 Performance for GTX 1060 3GB:
echo    - 512x512 images: ~15-30 seconds
echo    - Use emergency mode for faster generation
echo.
cd ..
goto end

:start_django
echo.
echo 🚀 Starting Django Server Only...
echo.

cd api
echo Starting Django server on 0.0.0.0:8000...
python manage.py runserver 0.0.0.0:8000
cd ..
goto end

:start_celery
echo.
echo 🚀 Starting Celery Worker Only...
echo.

cd api
echo Starting Celery worker...
celery -A dreambees_api worker --loglevel=info --pool=solo
cd ..
goto end

:check_status
echo.
echo 🔍 Checking Service Status...
echo.

echo 🔍 Checking Django server (port 8000)...
netstat -an | findstr :8000
if %ERRORLEVEL% EQU 0 (
    echo ✅ Django server is running on port 8000
) else (
    echo ❌ Django server is not running on port 8000
)

echo.
echo 🔍 Checking Redis (port 6379)...
netstat -an | findstr :6379
if %ERRORLEVEL% EQU 0 (
    echo ✅ Redis is running on port 6379
) else (
    echo ❌ Redis is not running on port 6379
)

echo.
echo 🔍 Checking Celery processes...
tasklist /fi "imagename eq python.exe" | findstr python
if %ERRORLEVEL% EQU 0 (
    echo ✅ Python processes found (may include Celery)
) else (
    echo ❌ No Python processes found
)

echo.
echo 🔍 Testing API health...
curl -s http://localhost:8000/health/ >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo ✅ API health check: OK
) else (
    echo ❌ API health check: FAILED
)
echo.
goto end

:stop_services
echo.
echo 🛑 Stopping All Services...
echo.

echo 🔍 Stopping Django server...
taskkill /f /im python.exe /fi "WINDOWTITLE eq DreamBees Django Server*" >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo ✅ Django server stopped
) else (
    echo ⚠️  Django server may not be running
)

echo.
echo 🔍 Stopping Celery worker...
taskkill /f /im python.exe /fi "WINDOWTITLE eq DreamBees Celery Worker*" >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo ✅ Celery worker stopped
) else (
    echo ⚠️  Celery worker may not be running
)

echo.
echo 🔍 Stopping Redis (if running as service)...
net stop redis >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo ✅ Redis service stopped
) else (
    echo ⚠️  Redis service may not be running
)

echo.
echo ✅ All services stopped!
echo.
goto end

:exit
echo.
echo 👋 Service management cancelled
goto end

:end
echo.
echo 📚 For network configuration, run: setup_network.bat
echo.
pause
