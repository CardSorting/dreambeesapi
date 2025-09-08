@echo off
echo ========================================
echo DreamBees API - Complete Fix and Test
echo ========================================

echo.
echo Step 1: Stopping all Python processes...
taskkill /f /im python.exe >nul 2>&1
taskkill /f /im pythonw.exe >nul 2>&1

echo Step 2: Waiting for processes to stop...
timeout /t 3 /nobreak >nul

echo Step 3: Verifying .env file has correct ALLOWED_HOSTS...
cd api
findstr "api.dreambeesart.com" .env
if %errorlevel% neq 0 (
    echo ERROR: api.dreambeesart.com not found in .env file
    pause
    exit /b 1
)

echo Step 4: Starting Django server...
start "Django Server" python manage.py runserver 0.0.0.0:8000

echo Step 5: Waiting for server to start...
timeout /t 10 /nobreak >nul

echo Step 6: Testing health check...
curl -s https://api.dreambeesart.com/api/v1/health/
echo.

echo Step 7: Loading AI model...
curl -X POST https://api.dreambeesart.com/api/v1/model/load/ ^
  -H "Content-Type: application/json" ^
  -d "{\"config\":{\"max_vram_mb\":2500,\"quality_preservation_mode\":\"balanced\",\"scheduler_type\":\"euler_a\",\"num_inference_steps\":20,\"enable_cpu_offload\":true,\"enable_sequential_processing\":true,\"enable_memory_efficient_attention\":true}}" ^
  --max-time 120
echo.

echo Step 8: Testing image generation...
curl -X POST https://api.dreambeesart.com/api/v1/generate/ ^
  -H "Content-Type: application/json" ^
  -d "{\"prompt\":\"A beautiful sunset over mountains\",\"width\":512,\"height\":512,\"num_inference_steps\":20,\"guidance_scale\":7.5}" ^
  --max-time 120

echo.
echo ========================================
echo Complete! Check the results above.
echo ========================================
pause
