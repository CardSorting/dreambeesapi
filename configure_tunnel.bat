@echo off
echo ========================================
echo Configuring Cloudflare Tunnel
echo ========================================

REM Check if cloudflared is installed
cloudflared version >nul 2>&1
if %errorlevel% neq 0 (
    echo cloudflared is not installed. Please run install_cloudflared.bat first.
    pause
    exit /b 1
)

echo.
echo This script will help you configure your tunnel with a domain.
echo.
echo You have two options:
echo 1. Use a free Cloudflare subdomain (e.g., yourname.trycloudflare.com)
echo 2. Use your own domain (requires domain in Cloudflare)
echo.

set /p choice="Choose option (1 for free subdomain, 2 for custom domain): "

if "%choice%"=="1" (
    echo.
    echo Using free Cloudflare subdomain...
    echo Your tunnel will be accessible at: https://dreambees-api-[random].trycloudflare.com
    echo.
    goto :create_config
) else if "%choice%"=="2" (
    echo.
    set /p domain="Enter your domain (e.g., api.dreambeesart.com): "
    if "%domain%"=="" (
        echo Invalid domain
        pause
        exit /b 1
    )
    echo.
    echo Configuring tunnel for domain: %domain%
    echo.
    goto :create_config
) else (
    echo Invalid choice
    pause
    exit /b 1
)

:create_config
echo Creating tunnel configuration...

REM Create the config file
echo tunnel: dreambees-api > config.yml
echo credentials-file: %USERPROFILE%\.cloudflared\*.json >> config.yml
echo. >> config.yml
echo ingress: >> config.yml
echo   - hostname: >> config.yml

if "%choice%"=="1" (
    echo     - "*.trycloudflare.com" >> config.yml
) else (
    echo     - "%domain%" >> config.yml
)

echo     service: http://localhost:8000 >> config.yml
echo   - service: http_status:404 >> config.yml

echo.
echo Configuration file created: config.yml
echo.

if "%choice%"=="2" (
    echo.
    echo ========================================
    echo DNS Configuration Required
    echo ========================================
    echo.
    echo You need to add a CNAME record in your Cloudflare DNS:
    echo.
    echo Type: CNAME
    echo Name: %domain%
    echo Target: [tunnel-id].cfargotunnel.com
    echo.
    echo To get your tunnel ID, run: cloudflared tunnel list
    echo.
    echo After adding the DNS record, wait 1-2 minutes for propagation.
    echo.
)

echo.
echo ========================================
echo Configuration Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Make sure your Django API is running on localhost:8000
echo 2. Run: start_tunnel.bat
echo.
pause
