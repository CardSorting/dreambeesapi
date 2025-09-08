@echo off
echo ========================================
echo Starting DreamBees API Services
echo ========================================
echo.

echo Starting Django API server...
start "Django API" cmd /k "cd api && python manage.py runserver 0.0.0.0:8000"

echo Waiting for API to start...
timeout /t 5 /nobreak >nul

echo Starting Cloudflare tunnel...
start "Cloudflare Tunnel" cmd /k "cloudflared tunnel --config config.yml run dreambees-api"

echo.
echo ========================================
echo Services Started!
echo ========================================
echo.
echo Your API is now accessible at:
echo https://api.dreambeesart.com
echo.
echo Available endpoints:
echo - Health: https://api.dreambeesart.com/api/v1/health/
echo - Generate: https://api.dreambeesart.com/api/v1/generate/
echo - Docs: https://api.dreambeesart.com/api/docs/
echo.
pause
