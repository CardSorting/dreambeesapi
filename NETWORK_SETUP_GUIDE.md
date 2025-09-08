# DreamBees API - Network Setup Guide for DESKTOP-V63D78O 🌐

## 🔍 Your Actual Network Configuration

Based on your system analysis:

### Network Details
- **Device**: DESKTOP-V63D78O
- **Local IP**: 192.168.1.138
- **Gateway**: 192.168.1.1
- **Subnet**: 192.168.1.0/24
- **DNS**: 192.168.1.1
- **Interface**: Ethernet (DHCP enabled)

## 🚀 Quick Network Setup

### 1. Configure Network Environment
```bash
# Copy your network configuration
copy api\env.network api\.env
```

### 2. Start Network Services
```bash
# Run the network service starter
start_network_services.bat
```

### 3. Test Network Access
```bash
# Test local access
curl http://localhost:8000/health/

# Test network access (from another device)
curl http://192.168.1.138:8000/health/
```

## 🌐 Network Access Points

Your API will be accessible at:

### Local Access
- **Localhost**: http://localhost:8000
- **Loopback**: http://127.0.0.1:8000

### Network Access
- **Local IP**: http://192.168.1.138:8000
- **Hostname**: http://DESKTOP-V63D78O:8000

### Public Access (after port forwarding)
- **Public IP**: http://YOUR_PUBLIC_IP:8000

## 🔧 Network Configuration Files

### 1. Environment Configuration (`api/env.network`)
```env
ALLOWED_HOSTS=localhost,127.0.0.1,DESKTOP-V63D78O,192.168.1.138,192.168.1.1
CORS_ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000,http://192.168.1.138:3000,http://192.168.1.138:8000
```

### 2. Network Setup Script (`setup_network.bat`)
- Configure local network access
- Setup public access (port forwarding)
- Test network connectivity
- Configure firewall rules
- Setup SSL certificates

### 3. Service Management (`start_network_services.bat`)
- Start all services (Django + Celery)
- Start individual services
- Check service status
- Stop all services

## 🔥 Firewall Configuration

### Windows Firewall Rules
The setup script automatically adds these rules:
- **Port 8000**: Django API server
- **Port 6379**: Redis database
- **Port 80**: HTTP (for public access)
- **Port 443**: HTTPS (for public access)

### Manual Firewall Setup
```bash
# Add Django API rule
netsh advfirewall firewall add rule name="DreamBees API - Django" dir=in action=allow protocol=TCP localport=8000

# Add Redis rule
netsh advfirewall firewall add rule name="DreamBees API - Redis" dir=in action=allow protocol=TCP localport=6379
```

## 🌍 Public Access Setup

### 1. Port Forwarding Configuration
Access your router at: http://192.168.1.1

**Port Forwarding Rules**:
- **External Port**: 80
- **Internal IP**: 192.168.1.138
- **Internal Port**: 8000
- **Protocol**: TCP

**Optional HTTPS**:
- **External Port**: 443
- **Internal IP**: 192.168.1.138
- **Internal Port**: 8000
- **Protocol**: TCP

### 2. Find Your Public IP
```bash
# Visit: https://whatismyipaddress.com/
# Or use command line:
curl https://ipinfo.io/ip
```

### 3. Update Configuration
Add your public IP to `ALLOWED_HOSTS` in `api/.env`:
```env
ALLOWED_HOSTS=localhost,127.0.0.1,DESKTOP-V63D78O,192.168.1.138,YOUR_PUBLIC_IP
```

## 🧪 Network Testing

### 1. Connectivity Tests
```bash
# Test localhost
ping 127.0.0.1

# Test gateway
ping 192.168.1.1

# Test DNS
nslookup google.com
```

### 2. Port Tests
```bash
# Check if ports are available
netstat -an | findstr :8000
netstat -an | findstr :6379
```

### 3. API Tests
```bash
# Test health endpoint
curl http://192.168.1.138:8000/health/

# Test image generation
curl -X POST http://192.168.1.138:8000/api/generate/ \
  -H "Content-Type: application/json" \
  -d '{"prompt": "a beautiful sunset", "width": 512, "height": 512}'
```

## 🔒 SSL Certificate Setup

### 1. Self-Signed Certificate (Testing)
```bash
# Generate self-signed certificate
openssl req -x509 -newkey rsa:4096 -keyout ssl/key.pem -out ssl/cert.pem -days 365 -nodes -subj "/C=US/ST=State/L=City/O=Organization/CN=192.168.1.138"
```

### 2. Production Certificate (Let's Encrypt)
```bash
# Install Certbot
# Run: certbot certonly --standalone -d your-domain.com
# Copy certificates to ssl/ directory
```

## 📊 Performance Expectations

### Network Performance
- **Local Access**: < 1ms latency
- **Network Access**: 1-5ms latency
- **Public Access**: 10-100ms latency (depending on location)

### GPU Performance (GTX 1060 3GB)
- **512x512 images**: ~15-30 seconds
- **1024x1024 images**: ~60-120 seconds (may cause OOM)
- **Emergency mode**: ~10-20 seconds

## 🆘 Troubleshooting

### Common Network Issues

1. **Cannot access from other devices**:
   ```bash
   # Check firewall rules
   netsh advfirewall firewall show rule name="DreamBees API"
   
   # Check if service is binding to 0.0.0.0
   netstat -an | findstr :8000
   ```

2. **Port forwarding not working**:
   ```bash
   # Test local access first
   curl http://192.168.1.138:8000/health/
   
   # Check router configuration
   # Verify external IP address
   ```

3. **SSL certificate issues**:
   ```bash
   # Check certificate files
   dir ssl\
   
   # Test SSL connection
   curl -k https://192.168.1.138:8000/health/
   ```

## 🎯 Next Steps

1. **Run Network Setup**:
   ```bash
   setup_network.bat
   ```

2. **Start Services**:
   ```bash
   start_network_services.bat
   ```

3. **Test Access**:
   ```bash
   curl http://192.168.1.138:8000/health/
   ```

4. **Configure Public Access** (optional):
   - Setup port forwarding
   - Get public IP
   - Update ALLOWED_HOSTS

Your DreamBees API is now ready for network access! 🚀
