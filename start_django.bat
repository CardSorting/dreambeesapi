@echo off
echo Starting Django Development Server...
echo =====================================

REM Navigate to API directory
cd api

REM Check if Redis is running
echo Checking Redis connection...
python -c "import redis; r = redis.Redis(host='localhost', port=6379, db=0); print('✅ Redis connection:', r.ping())" 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Redis connection failed. Make sure Redis is running.
    echo Start Redis with: net start redis
    pause
    exit /b 1
)

echo.
echo Starting Django development server...
echo Server will be available at: http://localhost:8000
echo Press Ctrl+C to stop the server
echo =====================================

REM Start Django server
python manage.py runserver

pause
