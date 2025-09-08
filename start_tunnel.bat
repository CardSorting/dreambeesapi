@echo off
echo ========================================
echo Starting Cloudflare Tunnel for DreamBees API
echo ========================================

REM Check if cloudflared is installed
cloudflared version >nul 2>&1
if %errorlevel% neq 0 (
    echo cloudflared is not installed. Please run install_cloudflared.bat first.
    pause
    exit /b 1
)

REM Check if config file exists
if not exist config.yml (
    echo Configuration file not found. Please run configure_tunnel.bat first.
    pause
    exit /b 1
)

echo.
echo Starting tunnel...
echo Your API will be accessible through the Cloudflare tunnel.
echo.
echo Press Ctrl+C to stop the tunnel.
echo.

cloudflared tunnel --config config.yml run dreambees-api

echo.
echo Tunnel stopped.
pause
