# DreamBees API - YOUR ACTUAL SYSTEM DEPLOYMENT GUIDE 🚀

## 🖥️ Your System Specifications

Based on the GPU test results, here's your actual system configuration:

### Hardware
- **GPU**: NVIDIA GeForce GTX 1060 3GB
- **GPU Memory**: 3.0 GB total VRAM
- **Compute Capability**: 6.1
- **Multiprocessors**: 9
- **CPU**: 4 cores @ 3.19 GHz
- **RAM**: 32.0 GB total, 19.9 GB available
- **OS**: Windows 10 (Build 19045)

### Software
- **Python**: 3.10.10
- **PyTorch**: 2.7.1+cu118
- **CUDA**: Available (version 13.0)
- **NVIDIA Driver**: 581.15
- **Hostname**: DESKTOP-V63D78O

## ⚠️ Important GPU Limitations

Your GTX 1060 3GB has **limited VRAM** (3GB), which means:

1. **Smaller Images**: Max 512x512 for best performance
2. **Lower Quality Settings**: Use "balanced" or "emergency" mode
3. **Memory Management**: CPU offloading is essential
4. **No xFormers**: Not available on your system (optional optimization)

## 🔧 Optimized Configuration for Your System

### 1. Environment Configuration

Copy the actual configuration:
```bash
cp api/.env.actual api/.env
```

### 2. Key Settings for GTX 1060 3GB

```env
# Optimized for your 3GB GPU
MAX_VRAM_MB=2500
DEFAULT_IMAGE_SIZE=512
DEFAULT_QUALITY_MODE=balanced
ENABLE_CPU_OFFLOAD=True
ENABLE_SEQUENTIAL_PROCESSING=True
```

### 3. Network Configuration

Your system is on a local network. To make it publicly accessible:

1. **Find your local IP**:
   ```bash
   ipconfig
   ```
   Look for "IPv4 Address" (usually 192.168.x.x or 10.x.x.x)

2. **Update ALLOWED_HOSTS** in `api/.env`:
   ```env
   ALLOWED_HOSTS=localhost,127.0.0.1,DESKTOP-V63D78O,192.168.1.100,your-public-ip
   ```

3. **Port Forwarding** (on your router):
   - External Port 80 → Internal IP:8000
   - External Port 443 → Internal IP:8000 (for HTTPS)

## 🚀 Deployment Steps for Your System

### Option 1: Direct Deployment (Recommended for your setup)

```bash
# 1. Install dependencies
cd api
pip install -r requirements.txt

# 2. Configure environment
copy .env.actual .env
# Edit .env with your actual IP addresses

# 3. Start Redis (if not running)
# Download Redis for Windows or use Docker

# 4. Run migrations
python manage.py migrate

# 5. Start services
# Terminal 1: Start Celery
celery -A dreambees_api worker --loglevel=info --pool=solo

# Terminal 2: Start Django
python manage.py runserver 0.0.0.0:8000
```

### Option 2: Docker Deployment

```bash
# 1. Install Docker Desktop for Windows
# 2. Install NVIDIA Container Toolkit for Windows

# 3. Configure environment
copy api/.env.actual api/.env
# Edit with your actual settings

# 4. Deploy
docker-compose up -d --build
```

## 🎯 Performance Expectations for GTX 1060 3GB

### Image Generation Times
- **512x512 images**: ~15-30 seconds
- **1024x1024 images**: ~60-120 seconds (may cause OOM)
- **Emergency mode**: ~10-20 seconds (lower quality)

### Memory Usage
- **Peak VRAM**: ~2.5GB (leaving 500MB buffer)
- **System RAM**: ~4-8GB during generation
- **Model loading**: ~2GB VRAM

## 🔍 Testing Your Setup

### 1. Test GPU Access
```bash
python test_gpu_access.py
```

### 2. Test Local Access
```bash
# Test health endpoint
curl http://localhost:8000/health/

# Test image generation
curl -X POST http://localhost:8000/api/generate/ \
  -H "Content-Type: application/json" \
  -d '{"prompt": "a beautiful sunset", "width": 512, "height": 512}'
```

### 3. Test Network Access
```bash
# From another device on your network
curl http://192.168.1.100:8000/health/
```

## 🌐 Making It Public

### 1. Router Configuration
- **Port Forwarding**: 80→8000, 443→8000
- **Dynamic DNS**: Use services like No-IP or DuckDNS
- **Firewall**: Allow ports 80, 443, 8000

### 2. SSL Certificate (Optional)
```bash
# Generate self-signed certificate for testing
openssl req -x509 -newkey rsa:4096 -keyout ssl/key.pem -out ssl/cert.pem -days 365 -nodes
```

### 3. Domain Setup
- **Free Domain**: Use No-IP, DuckDNS, or similar
- **Update ALLOWED_HOSTS**: Add your domain
- **Update CORS_ALLOWED_ORIGINS**: Add your frontend domain

## ⚡ Performance Optimization Tips

### For GTX 1060 3GB:
1. **Use smaller images**: 512x512 is optimal
2. **Enable CPU offloading**: Essential for your GPU
3. **Use emergency mode**: For faster generation
4. **Monitor memory**: Use `nvidia-smi` to watch VRAM usage
5. **Batch processing**: Process one image at a time

### Memory Management:
```python
# In your generation requests, use these settings:
{
    "width": 512,
    "height": 512,
    "quality_mode": "balanced",
    "enable_emergency_mode": false,
    "num_inference_steps": 20
}
```

## 🆘 Troubleshooting for Your System

### Common Issues with GTX 1060 3GB:

1. **Out of Memory Error**:
   ```bash
   # Reduce VRAM usage
   MAX_VRAM_MB=2000
   # Or enable emergency mode
   enable_emergency_mode=true
   ```

2. **Slow Generation**:
   ```bash
   # Use smaller images
   width=512
   height=512
   # Reduce steps
   num_inference_steps=15
   ```

3. **Model Loading Issues**:
   ```bash
   # Ensure model file exists
   ls ../models/GALGen_pruned.safetensors
   ```

## 📊 Monitoring Your System

### GPU Monitoring:
```bash
# Real-time GPU usage
nvidia-smi -l 1

# Check memory usage
nvidia-smi --query-gpu=memory.used,memory.total --format=csv -l 1
```

### System Monitoring:
```bash
# Check system resources
tasklist /fi "imagename eq python.exe"
# Or use Task Manager
```

## 🎉 Your System is Ready!

Your GTX 1060 3GB system is **fully capable** of running the DreamBees API with GPU acceleration. The key is using the optimized settings for your 3GB VRAM limitation.

**Expected Performance**:
- ✅ GPU acceleration working
- ✅ 512x512 images in ~20 seconds
- ✅ Stable operation with proper memory management
- ✅ Public access via port forwarding

**Next Steps**:
1. Copy `api/.env.actual` to `api/.env`
2. Update IP addresses in the .env file
3. Start the services
4. Test locally first
5. Configure port forwarding for public access

Your system is ready for GPU-accelerated public deployment! 🚀
