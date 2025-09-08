@echo off
echo ========================================
echo DreamBees Art Cloudflare Tunnel Setup
echo Setting up tunnel for api.dreambeesart.com
echo ========================================
echo.

REM Check if cloudflared is installed
cloudflared version >nul 2>&1
if %errorlevel% neq 0 (
    echo cloudflared is not installed. Installing now...
    call .\install_cloudflared.bat
    if %errorlevel% neq 0 (
        echo Failed to install cloudflared
        pause
        exit /b 1
    )
)

echo.
echo Step 1: Authenticating with Cloudflare...
echo This will open your browser to log in to Cloudflare.
echo Make sure you have access to the dreambeesart.com domain in your Cloudflare account.
echo.
pause

cloudflared tunnel login
if %errorlevel% neq 0 (
    echo Authentication failed. Please try again.
    pause
    exit /b 1
)

echo.
echo Step 2: Creating tunnel for DreamBees API...
cloudflared tunnel create dreambees-api
if %errorlevel% neq 0 (
    echo Failed to create tunnel
    pause
    exit /b 1
)

echo.
echo Step 3: Creating configuration for api.dreambeesart.com...

REM Create the config file for dreambeesart.com subdomain
echo tunnel: dreambees-api > config.yml
echo credentials-file: %USERPROFILE%\.cloudflared\*.json >> config.yml
echo. >> config.yml
echo ingress: >> config.yml
echo   - hostname: api.dreambeesart.com >> config.yml
echo     service: http://localhost:8000 >> config.yml
echo   - service: http_status:404 >> config.yml

echo Configuration file created: config.yml
echo.

echo.
echo Step 4: Setting up DNS record...
echo.
echo IMPORTANT: You need to add a CNAME record in your Cloudflare DNS:
echo.
echo Type: CNAME
echo Name: api
echo Target: [tunnel-id].cfargotunnel.com
echo Proxy status: Proxied (orange cloud)
echo.
echo To get your tunnel ID, run: cloudflared tunnel list
echo.

REM Get the tunnel ID
echo Getting tunnel ID...
for /f "tokens=*" %%i in ('cloudflared tunnel list ^| findstr dreambees-api') do (
    echo Tunnel found: %%i
)

echo.
echo ========================================
echo DNS Setup Instructions
echo ========================================
echo.
echo 1. Go to your Cloudflare dashboard
echo 2. Select the dreambeesart.com domain
echo 3. Go to DNS > Records
echo 4. Click "Add record"
echo 5. Set Type: CNAME
echo 6. Set Name: api
echo 7. Set Target: [your-tunnel-id].cfargotunnel.com
echo 8. Make sure "Proxy status" is ON (orange cloud)
echo 9. Click Save
echo.
echo After adding the DNS record, wait 1-2 minutes for propagation.
echo.

set /p continue="Have you added the DNS record? (y/n): "
if /i not "%continue%"=="y" (
    echo Please add the DNS record first, then run this script again.
    pause
    exit /b 0
)

echo.
echo Step 5: Testing tunnel configuration...
echo Starting tunnel in test mode...
echo.
echo Your API will be accessible at: https://api.dreambeesart.com
echo.
echo Press Ctrl+C to stop the tunnel when testing is complete.
echo.

cloudflared tunnel --config config.yml run dreambees-api

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Your DreamBees API is now accessible at:
echo https://api.dreambeesart.com
echo.
echo To start the tunnel in the future:
echo   cloudflared tunnel --config config.yml run dreambees-api
echo.
echo To start your API with tunnel:
echo   start_api_with_tunnel.bat
echo.
pause
