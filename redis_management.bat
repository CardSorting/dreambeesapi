@echo off
echo Redis Management Script
echo ======================
echo.

:menu
echo Choose an option:
echo 1. Check Redis status
echo 2. Start Redis service
echo 3. Stop Redis service
echo 4. Test Redis connection
echo 5. Exit
echo.
set /p choice="Enter your choice (1-5): "

if "%choice%"=="1" goto check_status
if "%choice%"=="2" goto start_redis
if "%choice%"=="3" goto stop_redis
if "%choice%"=="4" goto test_redis
if "%choice%"=="5" goto exit
echo Invalid choice. Please try again.
goto menu

:check_status
echo.
echo Checking Redis status...
netstat -an | findstr :6379 >nul
if %ERRORLEVEL% EQU 0 (
    echo ✅ Redis is running on port 6379
) else (
    echo ❌ Redis is not running
)
echo.
goto menu

:start_redis
echo.
echo Starting Redis service...
net start redis
if %ERRORLEVEL% EQU 0 (
    echo ✅ Redis service started successfully
) else (
    echo ❌ Failed to start Redis service
)
echo.
goto menu

:stop_redis
echo.
echo Stopping Redis service...
net stop redis
if %ERRORLEVEL% EQU 0 (
    echo ✅ Redis service stopped successfully
) else (
    echo ❌ Failed to stop Redis service
)
echo.
goto menu

:test_redis
echo.
echo Testing Redis connection...
cd api
python -c "import redis; r = redis.Redis(host='localhost', port=6379, db=0); print('✅ Redis ping:', r.ping()); print('✅ Redis version:', r.info()['redis_version'])"
cd ..
echo.
goto menu

:exit
echo Goodbye!
exit /b 0
