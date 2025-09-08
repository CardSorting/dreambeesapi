# Port Forwarding Troubleshooting Guide

## 🔍 Current Status
- ✅ **Django Server**: Running and accessible locally
- ✅ **Windows Firewall**: Configured correctly
- ✅ **Public IP**: Reachable (ping works)
- ❌ **Port Forwarding**: Not working (TCP connection fails)

## 🎯 Root Cause
Your Google Fiber router port forwarding is not configured correctly or is not working.

## 🔧 Step-by-Step Fix

### Step 1: Access Google Fiber Router
1. Open browser: **http://192.168.1.1**
2. Login with your Google Fiber credentials
3. Look for **"Advanced Settings"** or **"Port Forwarding"**

### Step 2: Configure Port Forwarding
Add this rule:
- **Service Name**: DreamBees API
- **External Port**: 8000
- **Internal IP**: 192.168.1.138
- **Internal Port**: 8000
- **Protocol**: TCP
- **Status**: Enabled

### Step 3: Alternative - Use DMZ (Easier)
If port forwarding is complex:
1. Find **"DMZ"** settings
2. Set DMZ IP to: **192.168.1.138**
3. Enable DMZ
4. **⚠️ Remember to disable DMZ after testing!**

### Step 4: Restart Router
Some changes require a router restart:
1. Save settings
2. Restart router
3. Wait 2-3 minutes for full restart

### Step 5: Test Connection
```bash
# Test from your machine
powershell -Command "Test-NetConnection -ComputerName 136.36.127.72 -Port 8000"

# Should show: TcpTestSucceeded : True
```

## 🚨 Common Issues

### Issue 1: Port Range Required
Some Google Fiber routers require port ranges:
- **External Port**: 8000-8000
- **Internal Port**: 8000-8000

### Issue 2: Service Name Required
Try adding a service name:
- **Service Name**: DreamBees API
- **Description**: Image Generation API

### Issue 3: Protocol Selection
Make sure protocol is set to:
- **TCP** (not UDP or Both)

### Issue 4: IP Address Verification
Verify your internal IP is correct:
- **Current IP**: 192.168.1.138
- **Check with**: `ipconfig`

## 🔄 Alternative Solutions

### Solution 1: Use Different Port
Try a common port like 80 or 443:
```bash
# Start server on port 80
python manage.py runserver 0.0.0.0:80
```

### Solution 2: Use ngrok (Temporary)
For testing, use ngrok:
```bash
# Install ngrok
# Run: ngrok http 8000
# Use the provided public URL
```

### Solution 3: Use Cloudflare Tunnel
For production, use Cloudflare Tunnel:
```bash
# Install cloudflared
# Run: cloudflared tunnel --url http://localhost:8000
```

## 📋 Testing Checklist

- [ ] Router port forwarding configured
- [ ] Windows Firewall allows port 8000
- [ ] Django server running on 0.0.0.0:8000
- [ ] Public IP accessible (ping works)
- [ ] TCP connection to port 8000 succeeds
- [ ] API responds to HTTP requests

## 🆘 If Still Not Working

1. **Contact Google Fiber Support**
   - Ask about port forwarding configuration
   - Request help with router settings

2. **Try Different Port**
   - Use port 80, 443, or 8080
   - Some ISPs block certain ports

3. **Use VPN/Proxy**
   - Set up a VPN server
   - Use a proxy service

4. **Alternative Hosting**
   - Use cloud hosting (AWS, Google Cloud)
   - Deploy to a VPS

## 🎯 Expected Result

After successful configuration:
```bash
powershell -Command "Test-NetConnection -ComputerName 136.36.127.72 -Port 8000"
# Should show: TcpTestSucceeded : True

# Then test API:
curl http://136.36.127.72:8000/api/v1/health/
# Should return: {"status": "healthy", ...}
```

## 📞 Next Steps

1. **Configure port forwarding** on Google Fiber router
2. **Test connection** using the commands above
3. **If successful**, test the API endpoint
4. **If still failing**, contact Google Fiber support

Your API is working perfectly - it's just a network configuration issue!
