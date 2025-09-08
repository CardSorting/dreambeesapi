@echo off
echo ========================================
echo Creating Cloudflare Tunnel for DreamBees API
echo ========================================

REM Check if cloudflared is installed
cloudflared version >nul 2>&1
if %errorlevel% neq 0 (
    echo cloudflared is not installed. Please run install_cloudflared.bat first.
    pause
    exit /b 1
)

echo.
echo Creating tunnel named 'dreambees-api'...
cloudflared tunnel create dreambees-api

if %errorlevel% neq 0 (
    echo Failed to create tunnel
    pause
    exit /b 1
)

echo.
echo ========================================
echo Tunnel Created Successfully!
echo ========================================
echo.
echo Your tunnel ID has been saved to:
echo %USERPROFILE%\.cloudflared\[tunnel-id].json
echo.
echo Next steps:
echo 1. Configure your domain/subdomain
echo 2. Run: configure_tunnel.bat
echo.
pause
