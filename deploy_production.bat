@echo off
echo DreamBees API - Production Deployment Script
echo ============================================
echo.

REM Check if we're in the right directory
if not exist "api\manage.py" (
    echo ❌ Error: manage.py not found. Please run this script from the project root directory.
    echo Current directory: %CD%
    pause
    exit /b 1
)

echo 🔍 Checking system requirements...

REM Check if Docker is installed
docker --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Docker is not installed or not in PATH
    echo Please install Docker Desktop: https://www.docker.com/products/docker-desktop
    pause
    exit /b 1
)

REM Check if NVIDIA Container Toolkit is available
docker run --rm --gpus all nvidia/cuda:11.8-base-ubuntu20.04 nvidia-smi >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ⚠️  NVIDIA Container Toolkit not detected
    echo GPU acceleration may not work properly
    echo Continue anyway? (y/n)
    set /p continue="Enter choice: "
    if /i not "%continue%"=="y" (
        echo Deployment cancelled
        pause
        exit /b 1
    )
)

echo ✅ System requirements check passed
echo.

echo 📋 Deployment Options:
echo 1. Docker Compose (Recommended)
echo 2. Direct Server Deployment
echo 3. Test GPU Access Only
echo 4. Exit
echo.

set /p choice="Enter your choice (1-4): "

if "%choice%"=="1" goto docker_deploy
if "%choice%"=="2" goto direct_deploy
if "%choice%"=="3" goto test_gpu
if "%choice%"=="4" goto exit
echo Invalid choice. Please try again.
goto :eof

:docker_deploy
echo.
echo 🐳 Starting Docker Compose deployment...
echo.

REM Check if .env file exists
if not exist "api\.env" (
    echo 📝 Creating production environment file...
    copy "api\env.production" "api\.env"
    echo.
    echo ⚠️  IMPORTANT: Please edit api\.env file with your production settings:
    echo    - Update SECRET_KEY
    echo    - Update ALLOWED_HOSTS with your domain/IP
    echo    - Update CORS_ALLOWED_ORIGINS
    echo    - Configure other settings as needed
    echo.
    pause
)

REM Create SSL directory if it doesn't exist
if not exist "ssl" mkdir ssl

echo 🔧 Building and starting services...
docker-compose down
docker-compose up -d --build

echo.
echo ⏳ Waiting for services to start...
timeout /t 10 /nobreak >nul

echo 🔍 Checking service health...
docker-compose ps

echo.
echo 📊 Running database migrations...
docker-compose exec web python manage.py migrate

echo.
echo 📁 Collecting static files...
docker-compose exec web python manage.py collectstatic --noinput

echo.
echo 🧪 Testing GPU access...
docker-compose exec web python -c "import torch; print('CUDA available:', torch.cuda.is_available()); print('GPU count:', torch.cuda.device_count() if torch.cuda.is_available() else 0)"

echo.
echo ✅ Docker deployment completed!
echo.
echo 🌐 Your API should be available at:
echo    HTTP:  http://your-domain.com
echo    HTTPS: https://your-domain.com (if SSL configured)
echo.
echo 📋 Useful commands:
echo    View logs: docker-compose logs -f
echo    Stop services: docker-compose down
echo    Restart services: docker-compose restart
echo    Update services: docker-compose up -d --build
echo.
goto end

:direct_deploy
echo.
echo 🖥️  Starting direct server deployment...
echo.

REM Check if Python is available
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Python is not installed or not in PATH
    pause
    exit /b 1
)

REM Check if pip is available
pip --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ❌ pip is not installed or not in PATH
    pause
    exit /b 1
)

echo 📦 Installing dependencies...
cd api
pip install -r requirements.txt

echo.
echo 🔧 Configuring environment...
if not exist ".env" (
    copy "env.production" ".env"
    echo.
    echo ⚠️  IMPORTANT: Please edit .env file with your production settings
    pause
)

echo.
echo 🗄️  Running database migrations...
python manage.py migrate

echo.
echo 📁 Collecting static files...
python manage.py collectstatic --noinput

echo.
echo 🧪 Testing GPU access...
python -c "import torch; print('CUDA available:', torch.cuda.is_available()); print('GPU count:', torch.cuda.device_count() if torch.cuda.is_available() else 0)"

echo.
echo ✅ Direct deployment setup completed!
echo.
echo 🚀 To start the services:
echo    1. Start Redis: redis-server
echo    2. Start Celery: celery -A dreambees_api worker --loglevel=info --pool=solo
echo    3. Start Django: python manage.py runserver 0.0.0.0:8000
echo.
echo 🌐 Your API will be available at: http://your-domain.com:8000
echo.
cd ..
goto end

:test_gpu
echo.
echo 🧪 Testing GPU access...
echo.

REM Check if Python is available
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Python is not installed or not in PATH
    pause
    exit /b 1
)

echo 🔍 Testing CUDA availability...
python -c "import torch; print('PyTorch version:', torch.__version__); print('CUDA available:', torch.cuda.is_available()); print('CUDA version:', torch.version.cuda if torch.cuda.is_available() else 'N/A'); print('GPU count:', torch.cuda.device_count() if torch.cuda.is_available() else 0)"

if %ERRORLEVEL% EQU 0 (
    echo.
    echo 🔍 Testing GPU memory...
    python -c "import torch; print('GPU memory:', torch.cuda.get_device_properties(0).total_memory / 1024**3, 'GB') if torch.cuda.is_available() else print('No GPU available')"
    
    echo.
    echo 🔍 Testing tensor operations...
    python -c "import torch; x = torch.randn(1000, 1000).cuda() if torch.cuda.is_available() else torch.randn(1000, 1000); y = torch.mm(x, x); print('Tensor operations:', 'Working' if y.shape == (1000, 1000) else 'Failed')"
) else (
    echo ❌ GPU test failed
)

echo.
echo ✅ GPU test completed!
goto end

:exit
echo.
echo 👋 Deployment cancelled
goto end

:end
echo.
echo 📚 For more information, see GPU_PUBLIC_DEPLOYMENT_GUIDE.md
echo.
pause
