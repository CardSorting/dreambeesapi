@echo off
echo DreamBees API - Network Setup for DESKTOP-V63D78O
echo ==================================================
echo.

echo 🔍 Your Network Configuration:
echo    Device: DESKTOP-V63D78O
echo    Local IP: 192.168.1.138
echo    Gateway: 192.168.1.1
echo    Subnet: 192.168.1.0/24
echo    DNS: 192.168.1.1
echo.

echo 📋 Network Setup Options:
echo 1. Configure Local Network Access
echo 2. Configure Public Access (Port Forwarding)
echo 3. Test Network Connectivity
echo 4. Configure Firewall Rules
echo 5. Setup SSL Certificate
echo 6. Exit
echo.

set /p choice="Enter your choice (1-6): "

if "%choice%"=="1" goto local_network
if "%choice%"=="2" goto public_access
if "%choice%"=="3" goto test_connectivity
if "%choice%"=="4" goto firewall_setup
if "%choice%"=="5" goto ssl_setup
if "%choice%"=="6" goto exit
echo Invalid choice. Please try again.
goto :eof

:local_network
echo.
echo 🌐 Configuring Local Network Access...
echo.

echo 📝 Creating network configuration...
copy "api\.env.network" "api\.env"
echo ✅ Created .env file with your network settings

echo.
echo 🔧 Your API will be accessible at:
echo    Local: http://localhost:8000
echo    Network: http://192.168.1.138:8000
echo    Hostname: http://DESKTOP-V63D78O:8000
echo.

echo 🚀 To start the API:
echo    1. Start Redis (if not running)
echo    2. Start Celery: celery -A dreambees_api worker --loglevel=info --pool=solo
echo    3. Start Django: python manage.py runserver 0.0.0.0:8000
echo.

echo 🧪 Test local access:
echo    curl http://localhost:8000/health/
echo.

echo 🧪 Test network access (from another device):
echo    curl http://192.168.1.138:8000/health/
echo.
goto end

:public_access
echo.
echo 🌍 Configuring Public Access (Port Forwarding)...
echo.

echo 📋 To make your API publicly accessible:
echo.
echo 1. Access your router admin panel:
echo    - Open browser and go to: http://192.168.1.1
echo    - Login with your router credentials
echo.
echo 2. Configure Port Forwarding:
echo    - External Port: 80
echo    - Internal IP: 192.168.1.138
echo    - Internal Port: 8000
echo    - Protocol: TCP
echo.
echo 3. Optional - HTTPS Port Forwarding:
echo    - External Port: 443
echo    - Internal IP: 192.168.1.138
echo    - Internal Port: 8000
echo    - Protocol: TCP
echo.
echo 4. Find your public IP:
echo    - Visit: https://whatismyipaddress.com/
echo    - Note your public IP address
echo.
echo 5. Update ALLOWED_HOSTS in api\.env:
echo    ALLOWED_HOSTS=localhost,127.0.0.1,DESKTOP-V63D78O,192.168.1.138,YOUR_PUBLIC_IP
echo.
echo 6. Test public access:
echo    curl http://YOUR_PUBLIC_IP:8000/health/
echo.
goto end

:test_connectivity
echo.
echo 🧪 Testing Network Connectivity...
echo.

echo 🔍 Testing local connectivity...
ping -n 1 127.0.0.1
if %ERRORLEVEL% EQU 0 (
    echo ✅ Localhost connectivity: OK
) else (
    echo ❌ Localhost connectivity: FAILED
)

echo.
echo 🔍 Testing gateway connectivity...
ping -n 1 192.168.1.1
if %ERRORLEVEL% EQU 0 (
    echo ✅ Gateway connectivity: OK
) else (
    echo ❌ Gateway connectivity: FAILED
)

echo.
echo 🔍 Testing DNS resolution...
nslookup google.com
if %ERRORLEVEL% EQU 0 (
    echo ✅ DNS resolution: OK
) else (
    echo ❌ DNS resolution: FAILED
)

echo.
echo 🔍 Testing port availability...
netstat -an | findstr :8000
if %ERRORLEVEL% EQU 0 (
    echo ⚠️  Port 8000 is already in use
) else (
    echo ✅ Port 8000 is available
)

echo.
echo 🔍 Testing Redis port...
netstat -an | findstr :6379
if %ERRORLEVEL% EQU 0 (
    echo ⚠️  Port 6379 (Redis) is already in use
) else (
    echo ✅ Port 6379 (Redis) is available
)
echo.
goto end

:firewall_setup
echo.
echo 🔥 Configuring Windows Firewall Rules...
echo.

echo 📋 Adding firewall rules for DreamBees API...
echo.

echo 🔧 Adding rule for port 8000 (Django)...
netsh advfirewall firewall add rule name="DreamBees API - Django" dir=in action=allow protocol=TCP localport=8000
if %ERRORLEVEL% EQU 0 (
    echo ✅ Firewall rule for port 8000 added
) else (
    echo ❌ Failed to add firewall rule for port 8000
)

echo.
echo 🔧 Adding rule for port 6379 (Redis)...
netsh advfirewall firewall add rule name="DreamBees API - Redis" dir=in action=allow protocol=TCP localport=6379
if %ERRORLEVEL% EQU 0 (
    echo ✅ Firewall rule for port 6379 added
) else (
    echo ❌ Failed to add firewall rule for port 6379
)

echo.
echo 🔧 Adding rule for port 80 (HTTP)...
netsh advfirewall firewall add rule name="DreamBees API - HTTP" dir=in action=allow protocol=TCP localport=80
if %ERRORLEVEL% EQU 0 (
    echo ✅ Firewall rule for port 80 added
) else (
    echo ❌ Failed to add firewall rule for port 80
)

echo.
echo 🔧 Adding rule for port 443 (HTTPS)...
netsh advfirewall firewall add rule name="DreamBees API - HTTPS" dir=in action=allow protocol=TCP localport=443
if %ERRORLEVEL% EQU 0 (
    echo ✅ Firewall rule for port 443 added
) else (
    echo ❌ Failed to add firewall rule for port 443
)

echo.
echo ✅ Firewall configuration completed!
echo.
echo 📋 To view current firewall rules:
echo    netsh advfirewall firewall show rule name="DreamBees API"
echo.
goto end

:ssl_setup
echo.
echo 🔒 Setting up SSL Certificate...
echo.

echo 📁 Creating SSL directory...
if not exist "ssl" mkdir ssl

echo.
echo 🔧 Generating self-signed SSL certificate...
echo.
echo This will create a self-signed certificate for testing.
echo For production, use a real certificate from Let's Encrypt or a CA.
echo.

openssl req -x509 -newkey rsa:4096 -keyout ssl/key.pem -out ssl/cert.pem -days 365 -nodes -subj "/C=US/ST=State/L=City/O=Organization/CN=192.168.1.138"
if %ERRORLEVEL% EQU 0 (
    echo ✅ SSL certificate generated successfully
    echo    Certificate: ssl/cert.pem
    echo    Private Key: ssl/key.pem
    echo    Valid for: 365 days
) else (
    echo ❌ Failed to generate SSL certificate
    echo    Make sure OpenSSL is installed and in PATH
)

echo.
echo 🔧 For production SSL with Let's Encrypt:
echo    1. Install Certbot
echo    2. Run: certbot certonly --standalone -d your-domain.com
echo    3. Copy certificates to ssl/ directory
echo.
goto end

:exit
echo.
echo 👋 Network setup cancelled
goto end

:end
echo.
echo 📚 For detailed network configuration, see YOUR_ACTUAL_DEPLOYMENT_GUIDE.md
echo.
pause
