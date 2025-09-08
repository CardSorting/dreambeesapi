# Test model loading and image generation
Write-Host "🧪 Testing Model Loading and Image Generation" -ForegroundColor Cyan
Write-Host "=" * 60 -ForegroundColor Cyan

# Test model loading
Write-Host "`n🤖 Testing Model Loading..." -ForegroundColor Yellow
$loadUrl = "https://api.dreambeesart.com/api/v1/model/load/"
$loadPayload = @{
    config = @{
        max_vram_mb = 2500
        quality_preservation_mode = "balanced"
        scheduler_type = "euler_a"
        num_inference_steps = 20
        enable_cpu_offload = $true
        enable_sequential_processing = $true
        enable_memory_efficient_attention = $true
    }
} | ConvertTo-Json -Depth 3

$loadHeaders = @{
    "Content-Type" = "application/json"
}

try {
    $loadResponse = Invoke-RestMethod -Uri $loadUrl -Method POST -Body $loadPayload -Headers $loadHeaders -TimeoutSec 30
    Write-Host "✅ Model loaded successfully!" -ForegroundColor Green
    Write-Host "Response: $($loadResponse | ConvertTo-Json)" -ForegroundColor Gray
    
    # Test image generation
    Write-Host "`n🎨 Testing Image Generation..." -ForegroundColor Yellow
    $genUrl = "https://api.dreambeesart.com/api/v1/generate/"
    $genPayload = @{
        prompt = "A simple test image"
        width = 256
        height = 256
        num_inference_steps = 10
        guidance_scale = 7.5
    } | ConvertTo-Json -Depth 3
    
    $genResponse = Invoke-RestMethod -Uri $genUrl -Method POST -Body $genPayload -Headers $loadHeaders -TimeoutSec 60
    Write-Host "✅ Image generated successfully!" -ForegroundColor Green
    Write-Host "Response: $($genResponse | ConvertTo-Json)" -ForegroundColor Gray
    
} catch {
    Write-Host "❌ Error: $($_.Exception.Message)" -ForegroundColor Red
    if ($_.Exception.Response) {
        $reader = New-Object System.IO.StreamReader($_.Exception.Response.GetResponseStream())
        $responseBody = $reader.ReadToEnd()
        Write-Host "Response Body: $responseBody" -ForegroundColor Red
    }
}

Write-Host "`n🏁 Test completed!" -ForegroundColor Cyan
