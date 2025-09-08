@echo off
echo DreamBees API - PostgreSQL with Docker
echo =====================================
echo.

REM Check if Docker is installed
docker --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Docker is not installed or not running
    echo Please install Docker Desktop from: https://www.docker.com/products/docker-desktop
    echo Then start Docker Desktop and try again.
    pause
    exit /b 1
)

echo ✅ Docker is available
echo.

echo Starting PostgreSQL container...
echo Database: dreambees
echo Username: postgres
echo Password: dreambees123
echo Port: 5432
echo.

REM Stop and remove existing container if it exists
docker stop dreambees-postgres >nul 2>&1
docker rm dreambees-postgres >nul 2>&1

REM Start PostgreSQL container
docker run --name dreambees-postgres ^
    -e POSTGRES_PASSWORD=dreambees123 ^
    -e POSTGRES_DB=dreambees ^
    -p 5432:5432 ^
    -d postgres:15

if %ERRORLEVEL% EQU 0 (
    echo ✅ PostgreSQL container started successfully!
    echo.
    echo Container name: dreambees-postgres
    echo Database: dreambees
    echo Username: postgres
    echo Password: dreambees123
    echo Port: 5432
    echo.
    echo Waiting for PostgreSQL to be ready...
    timeout /t 10 /nobreak >nul
    
    echo.
    echo Next steps:
    echo 1. Run: cd api
    echo 2. Run: python setup_postgres.py
    echo.
    echo To stop PostgreSQL: docker stop dreambees-postgres
    echo To start PostgreSQL: docker start dreambees-postgres
    echo To remove PostgreSQL: docker rm dreambees-postgres
) else (
    echo ❌ Failed to start PostgreSQL container
    echo Please check Docker is running and try again
)

echo.
pause
