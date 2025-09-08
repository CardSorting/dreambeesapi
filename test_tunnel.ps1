Write-Host "Testing tunnel at https://api.dreambeesart.com/api/v1/health/"
try {
    $response = Invoke-WebRequest -Uri "https://api.dreambeesart.com/api/v1/health/" -UseBasicParsing
    Write-Host "SUCCESS! Status Code: $($response.StatusCode)"
    Write-Host "Response: $($response.Content)"
} catch {
    Write-Host "ERROR: $($_.Exception.Message)"
}
Write-Host "Test completed."
