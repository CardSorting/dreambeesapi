Write-Host "Testing local API..."
try {
    $local = Invoke-WebRequest -Uri "http://localhost:8000/api/v1/health/" -UseBasicParsing
    Write-Host "Local API: SUCCESS - Status $($local.StatusCode)"
} catch {
    Write-Host "Local API: ERROR - $($_.Exception.Message)"
}

Write-Host "Testing tunnel..."
try {
    $tunnel = Invoke-WebRequest -Uri "https://api.dreambeesart.com/api/v1/health/" -UseBasicParsing
    Write-Host "Tunnel: SUCCESS - Status $($tunnel.StatusCode)"
    Write-Host "Response: $($tunnel.Content)"
} catch {
    Write-Host "Tunnel: ERROR - $($_.Exception.Message)"
}
