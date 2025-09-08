@echo off
echo DreamBees API - PostgreSQL Installation
echo ======================================
echo.

echo This script will install PostgreSQL for your DreamBees API.
echo You need to run this as Administrator.
echo.

REM Check if running as administrator
net session >nul 2>&1
if %errorLevel% == 0 (
    echo ✅ Running as Administrator
) else (
    echo ❌ This script must be run as Administrator
    echo Please right-click and select "Run as Administrator"
    pause
    exit /b 1
)

echo.
echo Installing PostgreSQL...
echo Password will be set to: dreambees123
echo.

REM Install PostgreSQL
choco install postgresql --params '/Password:dreambees123' -y

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ✅ PostgreSQL installed successfully!
    echo.
    echo Starting PostgreSQL service...
    net start postgresql-x64-15
    
    if %ERRORLEVEL% EQU 0 (
        echo ✅ PostgreSQL service started successfully!
        echo.
        echo PostgreSQL is now ready for your DreamBees API.
        echo.
        echo Next steps:
        echo 1. Run: cd api
        echo 2. Run: python setup_postgres.py
        echo.
    ) else (
        echo ❌ Failed to start PostgreSQL service
        echo Please start it manually: net start postgresql-x64-15
    )
) else (
    echo ❌ PostgreSQL installation failed
    echo Please check the error messages above
)

echo.
pause
