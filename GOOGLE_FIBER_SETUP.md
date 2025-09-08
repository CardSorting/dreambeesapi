# Google Fiber Router Setup for DreamBees API 🌐

## 🎯 Google Fiber Specific Configuration

### Your Device Information
- **Device**: DESKTOP-V63D78O
- **MAC Address**: 4C-CC-6A-8C-D6-C4
- **Local IP**: 192.168.1.138
- **Gateway**: 192.168.1.1

## ⚠️ Google Fiber Limitations

### What Google Fiber CANNOT Do:
- ❌ **Custom Firewall Rules**: No advanced firewall configuration
- ❌ **Port Filtering**: Cannot block specific ports
- ❌ **Traffic Shaping**: Limited QoS options
- ❌ **VPN Server**: No built-in VPN server
- ❌ **Custom DNS**: Limited DNS configuration

### What Google Fiber CAN Do:
- ✅ **Port Forwarding**: Primary method for external access
- ✅ **DMZ**: Alternative to port forwarding
- ✅ **Static IP**: Assign static IP to devices
- ✅ **WiFi Security**: WPA3 encryption
- ✅ **Automatic Updates**: Firmware updates automatically

## 🔧 Google Fiber Router Access Methods

### Method 1: Web Interface
1. **Open browser**
2. **Navigate to**: `http://192.168.1.1`
3. **Alternative**: `http://192.168.1.1:8080`
4. **Login** with your Google Fiber credentials

### Method 2: Google Fiber App
1. **Download**: Google Fiber app from App Store/Google Play
2. **Login** with your Google Fiber account
3. **Navigate**: Network → Port Forwarding

### Method 3: Google Fiber Account
1. **Visit**: https://fiber.google.com/account
2. **Login** with your Google Fiber credentials
3. **Navigate**: Network settings

### Method 4: Google Home App
1. **Open**: Google Home app
2. **Select**: Your Google Fiber router
3. **Navigate**: Network settings

## 🚀 Port Forwarding Configuration

### Step 1: Access Router
Use any of the methods above to access your Google Fiber router.

### Step 2: Navigate to Port Forwarding
1. **Go to**: Network → Port Forwarding
2. **Click**: Add Port Forwarding Rule

### Step 3: Add Port Forwarding Rules

#### Rule 1: HTTP Access
- **Service Name**: `DreamBees-HTTP`
- **External Port**: `80`
- **Internal IP**: `192.168.1.138`
- **Internal Port**: `8000`
- **Protocol**: `TCP`
- **Status**: `Enabled`

#### Rule 2: HTTPS Access
- **Service Name**: `DreamBees-HTTPS`
- **External Port**: `443`
- **Internal IP**: `192.168.1.138`
- **Internal Port**: `8000`
- **Protocol**: `TCP`
- **Status**: `Enabled`

#### Rule 3: Direct API Access
- **Service Name**: `DreamBees-API`
- **External Port**: `8000`
- **Internal IP**: `192.168.1.138`
- **Internal Port**: `8000`
- **Protocol**: `TCP`
- **Status**: `Enabled`

## 🔒 Security Configuration for Google Fiber

### Application-Level Security (Recommended)
Since Google Fiber has limited firewall options, focus on application-level security:

#### 1. Django Security Settings
```python
# In your Django settings
ALLOWED_HOSTS = ['localhost', '127.0.0.1', 'DESKTOP-V63D78O', '192.168.1.138', 'YOUR_PUBLIC_IP']
CORS_ALLOWED_ORIGINS = ['http://your-frontend.com']
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
```

#### 2. API Authentication
```python
# Enable token authentication
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticated',
    ],
}
```

#### 3. Rate Limiting
```python
# Configure rate limiting
REST_FRAMEWORK = {
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle'
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '10/hour',
        'user': '100/hour'
    }
}
```

## 🌐 Alternative: DMZ Configuration

### When to Use DMZ
- Port forwarding doesn't work
- Need to expose all ports
- Testing purposes only

### DMZ Setup
1. **Navigate to**: Network → DMZ
2. **Enable DMZ**: `Yes`
3. **DMZ Host IP**: `192.168.1.138`
4. **Warning**: This exposes ALL ports to the internet

### DMZ Security Considerations
- ⚠️ **High Risk**: Exposes all ports
- ⚠️ **No Protection**: No firewall protection
- ⚠️ **Use Temporarily**: Only for testing
- ✅ **Application Security**: Must rely on application-level security

## 🧪 Testing Google Fiber Configuration

### Step 1: Test Local Access
```bash
# Test from your server
curl http://192.168.1.138:8000/health/
```

### Step 2: Test Network Access
```bash
# Test from another device on your network
curl http://192.168.1.138:8000/health/
```

### Step 3: Test Public Access
```bash
# Test from external network (mobile data)
curl http://YOUR_PUBLIC_IP:8000/health/
curl http://YOUR_PUBLIC_IP:80/health/
curl -k https://YOUR_PUBLIC_IP:443/health/
```

## 🆘 Google Fiber Troubleshooting

### Common Issues

#### 1. Cannot Access Router
```bash
# Try different access methods
ping 192.168.1.1
ping 192.168.1.1:8080

# Use Google Fiber app
# Visit: https://fiber.google.com/account
# Use Google Home app
```

#### 2. Port Forwarding Not Working
```bash
# Check if service is running
netstat -an | findstr :8000

# Test local access first
curl http://192.168.1.138:8000/health/

# Check Google Fiber app for port forwarding status
```

#### 3. Dynamic IP Changes
```bash
# Check current public IP
curl https://ipinfo.io/ip

# Update ALLOWED_HOSTS in Django settings
ALLOWED_HOSTS = ['localhost', '127.0.0.1', 'DESKTOP-V63D78O', '192.168.1.138', 'YOUR_PUBLIC_IP']
```

#### 4. Google Fiber App Issues
- **Clear app cache**: Clear Google Fiber app cache
- **Reinstall app**: Uninstall and reinstall Google Fiber app
- **Check account**: Verify Google Fiber account status
- **Contact support**: Google Fiber customer support

## 📊 Google Fiber Performance

### Expected Performance
- **Local Access**: < 1ms latency
- **Network Access**: 1-5ms latency
- **Public Access**: 10-100ms latency
- **Bandwidth**: Depends on your Google Fiber plan

### Optimization Tips
- **Use Port 80**: Most reliable for public access
- **Enable HTTPS**: Use port 443 for secure access
- **Monitor Usage**: Check Google Fiber app for usage stats
- **QoS**: Limited QoS options, focus on application optimization

## 🔧 Google Fiber Specific Commands

### Check Router Status
```bash
# Ping router
ping 192.168.1.1

# Check router response
curl -I http://192.168.1.1

# Check port forwarding status
# (Use Google Fiber app or web interface)
```

### Monitor Network
```bash
# Check local network
ipconfig /all

# Check public IP
curl https://ipinfo.io/ip

# Test connectivity
ping google.com
```

## 📋 Google Fiber Checklist

### Pre-Configuration
- [ ] Google Fiber account credentials
- [ ] Device MAC address: 4C-CC-6A-8C-D6-C4
- [ ] Device IP address: 192.168.1.138
- [ ] Public IP address obtained

### Router Configuration
- [ ] Static IP assigned to device
- [ ] Port forwarding rules configured
- [ ] DMZ configured (if needed)
- [ ] Google Fiber app installed

### Application Security
- [ ] Django security settings configured
- [ ] API authentication enabled
- [ ] Rate limiting configured
- [ ] SSL/TLS certificates installed

### Testing
- [ ] Local access working
- [ ] Network access working
- [ ] Public access working
- [ ] All ports responding correctly

## 🎯 Google Fiber Summary

### Your Configuration
- **Router**: Google Fiber
- **Device**: DESKTOP-V63D78O (192.168.1.138)
- **MAC**: 4C-CC-6A-8C-D6-C4
- **Access Method**: Port Forwarding (Primary)

### Port Forwarding Rules
- **HTTP**: 80 → 192.168.1.138:8000
- **HTTPS**: 443 → 192.168.1.138:8000
- **API**: 8000 → 192.168.1.138:8000

### Security Strategy
- **Router**: Google Fiber built-in security
- **Application**: Django security settings
- **Network**: Port forwarding only
- **Monitoring**: Application logs

Your DreamBees API is ready for Google Fiber deployment! 🚀
