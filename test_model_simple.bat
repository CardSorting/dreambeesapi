@echo off
echo Testing model loading...
timeout /t 5 /nobreak >nul

echo Testing health check...
curl -s https://api.dreambeesart.com/api/v1/health/

echo.
echo Testing model loading...
curl -X POST https://api.dreambeesart.com/api/v1/model/load/ -H "Content-Type: application/json" -d "{\"config\":{\"max_vram_mb\":2500,\"quality_preservation_mode\":\"balanced\",\"scheduler_type\":\"euler_a\",\"num_inference_steps\":20,\"enable_cpu_offload\":true,\"enable_sequential_processing\":true,\"enable_memory_efficient_attention\":true}}" --max-time 120

echo.
echo Testing image generation...
curl -X POST https://api.dreambeesart.com/api/v1/generate/ -H "Content-Type: application/json" -d "{\"prompt\":\"A simple test image\",\"width\":256,\"height\":256,\"num_inference_steps\":10,\"guidance_scale\":7.5}" --max-time 120

pause
