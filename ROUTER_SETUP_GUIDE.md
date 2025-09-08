# Router Setup Guide for DreamBees API 🛡️

## 📋 Device Information

### Your DreamBees API Server
- **Device Name**: DESKTOP-V63D78O
- **Local IP Address**: 192.168.1.138
- **MAC Address**: 4C-CC-6A-8C-D6-C4
- **Network Interface**: Realtek PCIe Gb Ethernet
- **Gateway**: 192.168.1.1
- **Subnet**: 192.168.1.0/24
- **DNS**: 192.168.1.1

## 🎯 Required Port Forwarding Rules

### Essential Ports for DreamBees API

| Service | External Port | Internal Port | Protocol | Description |
|---------|---------------|---------------|----------|-------------|
| **HTTP** | 80 | 8000 | TCP | Web API access |
| **HTTPS** | 443 | 8000 | TCP | Secure web API access |
| **API Direct** | 8000 | 8000 | TCP | Direct API access |
| **Redis** | 6379 | 6379 | TCP | Database (optional external) |
| **SSH** | 22 | 22 | TCP | Remote management (optional) |

## 🔧 Router Configuration Steps

### Step 1: Access Router Admin Panel
1. **Open web browser**
2. **Navigate to**: `http://192.168.1.1`
3. **Login** with your router credentials
   - Default username: `admin`
   - Default password: `admin` or `password` (check router label)

### Step 2: Configure Static IP (Recommended)

#### Option A: DHCP Reservation
1. **Navigate to**: DHCP Settings → DHCP Reservation
2. **Add new reservation**:
   - **MAC Address**: `4C-CC-6A-8C-D6-C4`
   - **IP Address**: `192.168.1.138`
   - **Hostname**: `DESKTOP-V63D78O`
   - **Description**: `DreamBees API Server`

#### Option B: Static IP Assignment
1. **Navigate to**: Network Settings → LAN Settings
2. **Configure static IP**:
   - **IP Address**: `192.168.1.138`
   - **Subnet Mask**: `255.255.255.0`
   - **Gateway**: `192.168.1.1`
   - **DNS**: `192.168.1.1`

### Step 3: Port Forwarding Configuration

#### Primary Port Forwarding Rules

**Rule 1: HTTP Access**
- **Service Name**: `DreamBees-HTTP`
- **External Port**: `80`
- **Internal IP**: `192.168.1.138`
- **Internal Port**: `8000`
- **Protocol**: `TCP`
- **Status**: `Enabled`

**Rule 2: HTTPS Access**
- **Service Name**: `DreamBees-HTTPS`
- **External Port**: `443`
- **Internal IP**: `192.168.1.138`
- **Internal Port**: `8000`
- **Protocol**: `TCP`
- **Status**: `Enabled`

**Rule 3: Direct API Access**
- **Service Name**: `DreamBees-API`
- **External Port**: `8000`
- **Internal IP**: `192.168.1.138`
- **Internal Port**: `8000`
- **Protocol**: `TCP`
- **Status**: `Enabled`

**Rule 4: Redis Database (Optional)**
- **Service Name**: `DreamBees-Redis`
- **External Port**: `6379`
- **Internal IP**: `192.168.1.138`
- **Internal Port**: `6379`
- **Protocol**: `TCP`
- **Status**: `Disabled` (Enable only if needed)

**Rule 5: SSH Access (Optional)**
- **Service Name**: `DreamBees-SSH`
- **External Port**: `22`
- **Internal IP**: `192.168.1.138`
- **Internal Port**: `22`
- **Protocol**: `TCP`
- **Status**: `Disabled` (Enable only if needed)

### Step 4: Google Fiber Specific Configuration

#### Google Fiber Router Limitations
- **No Advanced Firewall**: Google Fiber routers have limited firewall configuration
- **No Custom Rules**: Cannot add custom firewall rules
- **Port Forwarding Only**: Primary method is port forwarding
- **Built-in Security**: Relies on Google's built-in security features

#### Port Forwarding (Primary Method)
1. **Navigate to**: Network → Port Forwarding
2. **Add Port Forwarding Rules**:
   - **HTTP**: External 80 → Internal 192.168.1.138:8000
   - **HTTPS**: External 443 → Internal 192.168.1.138:8000
   - **API**: External 8000 → Internal 192.168.1.138:8000

#### DMZ Configuration (Alternative for Google Fiber)
1. **Navigate to**: Network → DMZ
2. **Enable DMZ**: `Yes`
3. **DMZ Host IP**: `192.168.1.138`
4. **Warning**: This exposes all ports to the internet
5. **Note**: Use only if port forwarding doesn't work

### Step 5: Dynamic DNS Setup (Optional)

#### Configure Dynamic DNS
1. **Navigate to**: Dynamic DNS
2. **Enable**: `Dynamic DNS`
3. **Service Provider**: Choose from:
   - No-IP (free)
   - DuckDNS (free)
   - DynDNS (paid)
4. **Domain Name**: `your-domain.ddns.net`
5. **Username/Password**: Your DDNS credentials

## 🔍 Router-Specific Instructions

### Google Fiber Router (Your Router)
1. **Access**: `http://192.168.1.1` or `http://192.168.1.1:8080`
2. **Alternative Access**: 
   - Google Fiber app (mobile)
   - https://fiber.google.com/account
   - Google Home app
3. **Navigate**: Network → Port Forwarding
4. **Add Rules**: Use the port forwarding configuration above
5. **Note**: Limited firewall options, relies on port forwarding

### Common Router Brands (Alternative Routers)

#### TP-Link Routers
1. **Access**: `http://192.168.1.1`
2. **Navigate**: Advanced → NAT Forwarding → Port Forwarding
3. **Add Rule**: Fill in the port forwarding table above

#### Netgear Routers
1. **Access**: `http://192.168.1.1`
2. **Navigate**: Advanced → Port Forwarding/Port Triggering
3. **Add Custom Service**: Use the port forwarding rules above

#### Linksys Routers
1. **Access**: `http://192.168.1.1`
2. **Navigate**: Smart Wi-Fi Tools → Port Forwarding
3. **Add Port Forwarding Rule**: Use the configuration above

#### ASUS Routers
1. **Access**: `http://192.168.1.1`
2. **Navigate**: WAN → Virtual Server/Port Forwarding
3. **Add Rule**: Configure with the settings above

#### D-Link Routers
1. **Access**: `http://192.168.1.1`
2. **Navigate**: Advanced → Port Forwarding
3. **Add Rule**: Use the port forwarding configuration above

## 🧪 Testing Configuration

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
```

### Step 4: Test Port Forwarding
```bash
# Test HTTP port forwarding
curl http://YOUR_PUBLIC_IP:80/health/

# Test HTTPS port forwarding
curl -k https://YOUR_PUBLIC_IP:443/health/

# Test direct API access
curl http://YOUR_PUBLIC_IP:8000/health/
```

## 🔒 Security Considerations

### Recommended Security Settings

#### 1. Change Default Credentials
- **Router Admin**: Change default username/password
- **WiFi Password**: Use strong WPA3 encryption
- **API Authentication**: Enable token-based authentication

#### 2. Google Fiber Security (Limited Options)
- **Built-in Security**: Google Fiber has built-in security features
- **No Custom Firewall**: Cannot configure custom firewall rules
- **Port Forwarding Only**: Primary security method is port forwarding
- **Automatic Updates**: Google Fiber updates automatically

#### 3. Application-Level Security
- **API Authentication**: Enable token-based authentication in Django
- **Rate Limiting**: Configure rate limiting in Django settings
- **CORS Configuration**: Restrict CORS origins
- **SSL/TLS**: Use HTTPS for secure connections

#### 4. Network-Level Security
- **VPN Access**: Consider VPN for remote management
- **Strong Passwords**: Use strong passwords for all services
- **Regular Updates**: Keep application software updated
- **Monitor Logs**: Monitor application and system logs

## 📊 Network Performance Optimization

### QoS Configuration
1. **Navigate to**: QoS Settings
2. **Enable QoS**: `Yes`
3. **Priority Rules**:
   - **High Priority**: Port 8000 (DreamBees API)
   - **Medium Priority**: Port 80, 443 (Web traffic)
   - **Low Priority**: Other traffic

### Bandwidth Allocation
- **API Traffic**: 50% of available bandwidth
- **Web Traffic**: 30% of available bandwidth
- **Other Traffic**: 20% of available bandwidth

## 🆘 Troubleshooting

### Common Issues

#### 1. Port Forwarding Not Working
```bash
# Check if service is running
netstat -an | findstr :8000

# Check firewall rules
netsh advfirewall firewall show rule name="DreamBees API"

# Test local access first
curl http://192.168.1.138:8000/health/
```

#### 2. Cannot Access Google Fiber Router
```bash
# Try alternative IPs for Google Fiber
ping 192.168.1.1
ping 192.168.1.1:8080
ping 192.168.0.1

# Google Fiber specific access methods:
# 1. Use Google Fiber app on mobile
# 2. Visit: https://fiber.google.com/account
# 3. Use Google Home app
# 4. Reset router to factory defaults (hold reset button for 30 seconds)
```

#### 3. Dynamic IP Changes
```bash
# Check current public IP
curl https://ipinfo.io/ip

# Update ALLOWED_HOSTS in api/.env
ALLOWED_HOSTS=localhost,127.0.0.1,DESKTOP-V63D78O,192.168.1.138,YOUR_PUBLIC_IP
```

#### 4. Slow Performance
```bash
# Check bandwidth usage
# Monitor router traffic logs
# Optimize QoS settings
# Consider upgrading internet plan
```

## 📋 Configuration Checklist

### Pre-Configuration
- [ ] Router admin credentials available
- [ ] Device MAC address noted: `4C-CC-6A-8C-D6-C4`
- [ ] Device IP address confirmed: `192.168.1.138`
- [ ] Public IP address obtained

### Router Configuration
- [ ] Static IP assigned to device
- [ ] Port forwarding rules configured
- [ ] Google Fiber security settings reviewed
- [ ] Dynamic DNS configured (optional)
- [ ] Application-level security configured

### Testing
- [ ] Local access working
- [ ] Network access working
- [ ] Public access working
- [ ] All ports responding correctly

### Security
- [ ] Default credentials changed
- [ ] Google Fiber security features enabled
- [ ] Application-level security configured
- [ ] Regular updates scheduled

## 🎯 Final Configuration Summary

### Your DreamBees API Server
- **Device**: DESKTOP-V63D78O
- **MAC**: 4C-CC-6A-8C-D6-C4
- **IP**: 192.168.1.138
- **Gateway**: 192.168.1.1

### Port Forwarding Rules
- **HTTP**: 80 → 192.168.1.138:8000
- **HTTPS**: 443 → 192.168.1.138:8000
- **API**: 8000 → 192.168.1.138:8000

### Access URLs
- **Local**: http://192.168.1.138:8000
- **Public**: http://YOUR_PUBLIC_IP:8000
- **Domain**: http://your-domain.ddns.net:8000

Your DreamBees API is now ready for public access! 🚀
