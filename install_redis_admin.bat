@echo off
echo Installing Redis with Administrator privileges...
echo.
echo This script will:
echo 1. Install Redis using Chocolatey
echo 2. Start Redis as a Windows service
echo 3. Configure Redis for your Django project
echo.

REM Install Redis
echo Installing Redis...
choco install redis-64 -y

if %ERRORLEVEL% EQU 0 (
    echo Redis installed successfully!
    echo.
    echo Starting Redis service...
    net start redis
    
    echo.
    echo Redis is now running on localhost:6379
    echo You can test the connection with: redis-cli ping
    echo.
    echo To start Redis manually in the future, run: net start redis
    echo To stop Redis, run: net stop redis
) else (
    echo Failed to install Redis. Please check the error messages above.
)

pause
