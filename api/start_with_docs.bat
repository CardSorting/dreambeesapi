@echo off
echo DreamBees API with OpenAPI Documentation
echo ========================================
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
echo 🚀 Starting DreamBees API with OpenAPI Documentation
echo.
echo 📚 API Documentation will be available at:
echo    - Swagger UI: http://localhost:8000/api/docs/
echo    - ReDoc:      http://localhost:8000/api/redoc/
echo    - OpenAPI Schema: http://localhost:8000/api/schema/
echo.
echo 🔗 API Endpoints:
echo    - Health Check: http://localhost:8000/api/v1/health/
echo    - System Status: http://localhost:8000/api/v1/status/
echo    - Generate Image: http://localhost:8000/api/v1/generate/
echo.
echo Press Ctrl+C to stop the server
echo ========================================
echo.

REM Start Django server
python manage.py runserver
