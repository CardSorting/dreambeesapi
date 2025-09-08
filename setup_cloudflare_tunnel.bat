@echo off
echo ========================================
echo Automated Cloudflare Tunnel Setup
echo ========================================
echo.
echo This script will automatically set up Cloudflare Tunnel for your DreamBees API.
echo.

REM Step 1: Install cloudflared
echo [1/4] Installing cloudflared...
call install_cloudflared.bat
if %errorlevel% neq 0 (
    echo Failed to install cloudflared
    pause
    exit /b 1
)

REM Step 2: Create tunnel
echo.
echo [2/4] Creating tunnel...
call create_tunnel.bat
if %errorlevel% neq 0 (
    echo Failed to create tunnel
    pause
    exit /b 1
)

REM Step 3: Configure tunnel
echo.
echo [3/4] Configuring tunnel...
call configure_tunnel.bat
if %errorlevel% neq 0 (
    echo Failed to configure tunnel
    pause
    exit /b 1
)

REM Step 4: Test tunnel
echo.
echo [4/4] Testing tunnel configuration...
cloudflared tunnel --config config.yml run dreambees-api --loglevel debug
if %errorlevel% neq 0 (
    echo Tunnel test failed
    pause
    exit /b 1
)

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Your DreamBees API is now accessible through Cloudflare Tunnel!
echo.
echo To start your API with tunnel:
echo   start_api_with_tunnel.bat
echo.
echo To start just the tunnel (if API is already running):
echo   start_tunnel.bat
echo.
pause
