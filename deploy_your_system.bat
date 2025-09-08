@echo off
echo DreamBees API - YOUR ACTUAL SYSTEM DEPLOYMENT
echo ==============================================
echo.
echo System: DESKTOP-V63D78O
echo GPU: NVIDIA GeForce GTX 1060 3GB
echo OS: Windows 10
echo.

REM Check if we're in the right directory
if not exist "api\manage.py" (
    echo ❌ Error: manage.py not found. Please run this script from the project root directory.
    echo Current directory: %CD%
    pause
    exit /b 1
)

echo 🔍 Your System Configuration:
echo    GPU: NVIDIA GeForce GTX 1060 3GB (3GB VRAM)
echo    RAM: 32GB total, 19.9GB available
echo    CPU: 4 cores @ 3.19 GHz
echo    Hostname: DESKTOP-V63D78O
echo.

echo ⚠️  IMPORTANT: Your GTX 1060 3GB has limited VRAM
echo    - Use 512x512 images for best performance
echo    - Enable CPU offloading for memory management
echo    - Expect 15-30 seconds per image generation
echo.

echo 📋 Deployment Options:
echo 1. Direct Deployment (Recommended for your system)
echo 2. Docker Deployment
echo 3. Test GPU Access Only
echo 4. Configure Network Settings
echo 5. Exit
echo.

set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" goto direct_deploy
if "%choice%"=="2" goto docker_deploy
if "%choice%"=="3" goto test_gpu
if "%choice%"=="4" goto configure_network
if "%choice%"=="5" goto exit
echo Invalid choice. Please try again.
goto :eof

:direct_deploy
echo.
echo 🖥️  Starting Direct Deployment for GTX 1060 3GB...
echo.

REM Check if Python is available
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Python is not installed or not in PATH
    pause
    exit /b 1
)

echo 📦 Installing dependencies...
cd api
pip install -r requirements.txt

echo.
echo 🔧 Configuring environment for your system...
if not exist ".env" (
    copy "env.actual" ".env"
    echo.
    echo ✅ Created .env file optimized for GTX 1060 3GB
    echo.
    echo ⚠️  IMPORTANT: You need to update the .env file with your actual IP addresses
    echo    Current settings are optimized for your 3GB GPU
    echo.
    echo 📝 To find your IP address, run: ipconfig
    echo    Then update ALLOWED_HOSTS in the .env file
    echo.
    pause
)

echo.
echo 🗄️  Running database migrations...
python manage.py migrate

echo.
echo 📁 Collecting static files...
python manage.py collectstatic --noinput

echo.
echo 🧪 Testing GPU access for GTX 1060 3GB...
python -c "import torch; print('CUDA available:', torch.cuda.is_available()); print('GPU:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'None'); print('VRAM:', torch.cuda.get_device_properties(0).total_memory / 1024**3, 'GB') if torch.cuda.is_available() else print('No GPU')"

echo.
echo ✅ Direct deployment setup completed for your system!
echo.
echo 🚀 To start the services:
echo    1. Start Redis: Download Redis for Windows or use Docker
echo    2. Start Celery: celery -A dreambees_api worker --loglevel=info --pool=solo
echo    3. Start Django: python manage.py runserver 0.0.0.0:8000
echo.
echo 🌐 Your API will be available at:
echo    Local: http://localhost:8000
echo    Network: http://DESKTOP-V63D78O:8000
echo    Public: http://your-public-ip:8000 (after port forwarding)
echo.
echo 📊 Performance expectations for GTX 1060 3GB:
echo    - 512x512 images: ~15-30 seconds
echo    - 1024x1024 images: ~60-120 seconds (may cause OOM)
echo    - Use emergency mode for faster generation
echo.
cd ..
goto end

:docker_deploy
echo.
echo 🐳 Starting Docker Deployment for GTX 1060 3GB...
echo.

REM Check if Docker is installed
docker --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Docker is not installed or not in PATH
    echo Please install Docker Desktop for Windows
    pause
    exit /b 1
)

echo 🔧 Configuring environment for your system...
if not exist "api\.env" (
    copy "api\env.actual" "api\.env"
    echo ✅ Created .env file optimized for GTX 1060 3GB
)

echo.
echo 🐳 Building and starting services...
docker-compose down
docker-compose up -d --build

echo.
echo ⏳ Waiting for services to start...
timeout /t 15 /nobreak >nul

echo 🔍 Checking service health...
docker-compose ps

echo.
echo 📊 Running database migrations...
docker-compose exec web python manage.py migrate

echo.
echo 📁 Collecting static files...
docker-compose exec web python manage.py collectstatic --noinput

echo.
echo 🧪 Testing GPU access for GTX 1060 3GB...
docker-compose exec web python -c "import torch; print('CUDA available:', torch.cuda.is_available()); print('GPU:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'None'); print('VRAM:', torch.cuda.get_device_properties(0).total_memory / 1024**3, 'GB') if torch.cuda.is_available() else print('No GPU')"

echo.
echo ✅ Docker deployment completed for your system!
echo.
echo 🌐 Your API should be available at:
echo    Local: http://localhost:8000
echo    Network: http://DESKTOP-V63D78O:8000
echo    Public: http://your-public-ip:8000 (after port forwarding)
echo.
goto end

:test_gpu
echo.
echo 🧪 Testing GPU access for GTX 1060 3GB...
echo.

python test_gpu_access.py

echo.
echo 📊 Your GPU Specifications:
echo    Model: NVIDIA GeForce GTX 1060 3GB
echo    VRAM: 3.0 GB total
echo    Compute Capability: 6.1
echo    Multiprocessors: 9
echo.
echo ⚠️  Performance Notes:
echo    - Limited VRAM means smaller images work best
echo    - Use 512x512 for optimal performance
echo    - Enable CPU offloading for memory management
echo.
goto end

:configure_network
echo.
echo 🌐 Network Configuration for DESKTOP-V63D78O
echo.

echo 📋 To make your API publicly accessible:
echo.
echo 1. Find your local IP address:
ipconfig | findstr "IPv4"
echo.
echo 2. Update ALLOWED_HOSTS in api\.env:
echo    ALLOWED_HOSTS=localhost,127.0.0.1,DESKTOP-V63D78O,YOUR_LOCAL_IP,your-public-ip
echo.
echo 3. Configure port forwarding on your router:
echo    - External Port 80 → Internal IP:8000
echo    - External Port 443 → Internal IP:8000 (for HTTPS)
echo.
echo 4. Test local access first:
echo    curl http://localhost:8000/health/
echo.
echo 5. Test network access:
echo    curl http://YOUR_LOCAL_IP:8000/health/
echo.
echo 6. Test public access (after port forwarding):
echo    curl http://your-public-ip:8000/health/
echo.
goto end

:exit
echo.
echo 👋 Deployment cancelled
goto end

:end
echo.
echo 📚 For detailed information, see YOUR_ACTUAL_DEPLOYMENT_GUIDE.md
echo.
pause
