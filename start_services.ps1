Write-Host "Starting DreamBees API Services..." -ForegroundColor Green

# Start Django API in background
Write-Host "Starting Django API server..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-Command", "cd api; python manage.py runserver 0.0.0.0:8000" -WindowStyle Minimized

# Wait a moment for the server to start
Start-Sleep -Seconds 3

# Start Cloudflare tunnel
Write-Host "Starting Cloudflare tunnel..." -ForegroundColor Yellow
Start-Process powershell -ArgumentList "-Command", ".\cloudflared tunnel --config config.yml run dreambees-api" -WindowStyle Minimized

Write-Host "Services started!" -ForegroundColor Green
Write-Host "API will be available at: https://api.dreambeesart.com" -ForegroundColor Cyan
Write-Host "Press any key to continue..." -ForegroundColor White
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
