@echo off
echo Finding and Starting PostgreSQL
echo ================================
echo.

echo Checking for PostgreSQL installation...
echo.

REM Check common PostgreSQL installation paths
if exist "C:\Program Files\PostgreSQL" (
    echo ✅ PostgreSQL found in Program Files
    dir "C:\Program Files\PostgreSQL" /b
) else (
    echo ❌ PostgreSQL not found in Program Files
)

if exist "C:\Program Files (x86)\PostgreSQL" (
    echo ✅ PostgreSQL found in Program Files (x86)
    dir "C:\Program Files (x86)\PostgreSQL" /b
) else (
    echo ❌ PostgreSQL not found in Program Files (x86)
)

echo.
echo Checking PostgreSQL services...
echo.

REM Try to find PostgreSQL services
for /f "tokens=*" %%i in ('sc query ^| findstr /i postgres') do (
    echo Found service: %%i
)

echo.
echo Attempting to start PostgreSQL services...
echo.

REM Try different service names
net start postgresql >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo ✅ Started postgresql service
    goto :test_connection
)

net start postgresql-x64-15 >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo ✅ Started postgresql-x64-15 service
    goto :test_connection
)

net start postgresql-x64-14 >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo ✅ Started postgresql-x64-14 service
    goto :test_connection
)

net start postgresql-x64-13 >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo ✅ Started postgresql-x64-13 service
    goto :test_connection
)

echo ❌ Could not start PostgreSQL service
echo.
echo Please try one of these solutions:
echo 1. Install PostgreSQL manually from: https://www.postgresql.org/download/windows/
echo 2. Use Docker: docker run --name dreambees-postgres -e POSTGRES_PASSWORD=63dc28340a274244a92ed6c148498adb -e POSTGRES_DB=dreambees -p 5432:5432 -d postgres:15
echo 3. Check if PostgreSQL is installed in a different location
echo.
goto :end

:test_connection
echo.
echo Testing PostgreSQL connection...
timeout /t 3 /nobreak >nul

cd api
python -c "import psycopg2; conn = psycopg2.connect(host='localhost', port=5432, user='postgres', password='63dc28340a274244a92ed6c148498adb', database='postgres'); print('✅ PostgreSQL connection successful'); conn.close()" 2>nul

if %ERRORLEVEL% EQU 0 (
    echo.
    echo 🎉 PostgreSQL is running and accessible!
    echo.
    echo Next steps:
    echo 1. Run: python setup_postgres.py
    echo 2. Run: python test_postgres.py
) else (
    echo ❌ PostgreSQL connection failed
    echo Please check the password and connection settings
)

:end
echo.
pause
