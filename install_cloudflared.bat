@echo off
echo ========================================
echo Installing Cloudflare Tunnel (cloudflared)
echo ========================================

REM Check if cloudflared is already installed
cloudflared version >nul 2>&1
if %errorlevel% == 0 (
    echo cloudflared is already installed
    cloudflared version
    goto :authenticate
)

echo Downloading cloudflared for Windows...
REM Download cloudflared for Windows
powershell -Command "& {Invoke-WebRequest -Uri 'https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-windows-amd64.exe' -OutFile 'cloudflared.exe'}"

if not exist cloudflared.exe (
    echo Failed to download cloudflared
    pause
    exit /b 1
)

echo cloudflared downloaded successfully
echo Moving to system PATH...

REM Move to a directory in PATH
move cloudflared.exe C:\Windows\System32\cloudflared.exe

REM Verify installation
cloudflared version
if %errorlevel% neq 0 (
    echo Failed to install cloudflared
    pause
    exit /b 1
)

:authenticate
echo.
echo ========================================
echo Cloudflare Authentication Required
echo ========================================
echo.
echo You need to authenticate with Cloudflare to create tunnels.
echo This will open your browser to log in to Cloudflare.
echo.
echo After authentication, you'll need to:
echo 1. Choose a domain (or use a free subdomain)
echo 2. Create a tunnel for your API
echo.
pause

echo Starting Cloudflare authentication...
cloudflared tunnel login

echo.
echo ========================================
echo Authentication Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Run: create_tunnel.bat
echo 2. Run: start_tunnel.bat
echo.
pause
