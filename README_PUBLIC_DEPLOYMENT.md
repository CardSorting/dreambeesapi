# DreamBees API - Public Deployment Guide 🚀

This guide provides everything you need to deploy your DreamBees API with GPU access to a public IP address.

## 📋 Quick Start

### 1. Test Your System
```bash
# Test GPU access and system requirements
python test_gpu_access.py
```

### 2. Choose Deployment Method

#### Option A: Docker Deployment (Recommended)
```bash
# Windows
deploy_production.bat

# Linux/Mac
./deploy_production.sh
```

#### Option B: Direct Server Deployment
```bash
# Follow the manual setup in GPU_PUBLIC_DEPLOYMENT_GUIDE.md
```

## 🎯 What You Get

✅ **GPU-Accelerated Image Generation** - Full CUDA support for fast AI image generation  
✅ **Production-Ready Security** - Rate limiting, authentication, SSL/TLS support  
✅ **Scalable Architecture** - Docker containers with Redis and Celery  
✅ **Monitoring & Logging** - Comprehensive logging and health checks  
✅ **Public Access** - Configured for public IP forwarding  

## 📁 Files Created

### Core Deployment Files
- `GPU_PUBLIC_DEPLOYMENT_GUIDE.md` - Comprehensive deployment guide
- `Dockerfile` - GPU-enabled Docker image
- `docker-compose.yml` - Full stack deployment
- `nginx.conf` - Reverse proxy with SSL and rate limiting

### Configuration Files
- `api/env.production` - Production environment template
- `api/dreambees_api/settings_production.py` - Production Django settings

### Deployment Scripts
- `deploy_production.bat` - Windows deployment script
- `deploy_production.sh` - Linux/Mac deployment script
- `test_gpu_access.py` - GPU and system testing

## 🔧 Key Features

### GPU Acceleration
- **CUDA Support**: Full NVIDIA GPU acceleration
- **Memory Management**: Optimized VRAM usage
- **Performance**: Advanced optimizations (xFormers, Flash Attention)
- **Fallback**: Automatic CPU fallback if GPU unavailable

### Security
- **Rate Limiting**: API and generation rate limits
- **Authentication**: Token-based API authentication
- **SSL/TLS**: HTTPS support with security headers
- **CORS**: Configurable cross-origin policies

### Production Features
- **Health Checks**: System and GPU monitoring
- **Logging**: Comprehensive logging with rotation
- **Error Tracking**: Sentry integration ready
- **Caching**: Redis-based caching support

## 🌐 Network Configuration

### Port Forwarding
Forward these ports from your router to your server:
- **Port 80** (HTTP) → Internal port 8000
- **Port 443** (HTTPS) → Internal port 8000
- **Port 6379** (Redis) → Internal port 6379 (optional, for external access)

### Firewall Rules
```bash
# Ubuntu UFW
sudo ufw allow 8000/tcp
sudo ufw allow 6379/tcp
sudo ufw allow 22/tcp

# Or using iptables
sudo iptables -A INPUT -p tcp --dport 8000 -j ACCEPT
```

## 🚀 Deployment Steps

### 1. Prerequisites
- NVIDIA GPU with CUDA support
- Docker and Docker Compose
- Public IP address
- Domain name (optional, for SSL)

### 2. Configuration
```bash
# Copy and edit production environment
cp api/env.production api/.env
# Edit api/.env with your settings:
# - SECRET_KEY
# - ALLOWED_HOSTS
# - CORS_ALLOWED_ORIGINS
```

### 3. Deploy
```bash
# Start services
docker-compose up -d --build

# Run migrations
docker-compose exec web python manage.py migrate

# Collect static files
docker-compose exec web python manage.py collectstatic --noinput
```

### 4. Verify
```bash
# Check service health
docker-compose ps

# Test GPU access
docker-compose exec web python -c "import torch; print('CUDA:', torch.cuda.is_available())"

# Test API
curl http://your-public-ip:8000/health/
```

## 📊 Monitoring

### Health Endpoints
- `GET /health/` - Basic health check
- `GET /api/status/` - System and GPU status
- `GET /api/generate/` - Image generation endpoint

### Logs
```bash
# View logs
docker-compose logs -f web
docker-compose logs -f celery

# Log files
tail -f api/logs/django.log
tail -f api/logs/gpu.log
```

### GPU Monitoring
```bash
# Real-time GPU monitoring
nvidia-smi
watch -n 1 nvidia-smi

# Or use nvtop
nvtop
```

## 🔒 Security Checklist

- [ ] Change default SECRET_KEY
- [ ] Configure ALLOWED_HOSTS with your domain/IP
- [ ] Set up SSL/TLS certificates
- [ ] Configure CORS_ALLOWED_ORIGINS
- [ ] Enable authentication (change AllowAny to IsAuthenticated)
- [ ] Set up rate limiting
- [ ] Configure firewall rules
- [ ] Enable logging and monitoring

## 🆘 Troubleshooting

### Common Issues

1. **GPU Not Detected**
   ```bash
   # Check NVIDIA drivers
   nvidia-smi
   
   # Test CUDA in container
   docker run --rm --gpus all nvidia/cuda:11.8-base-ubuntu20.04 nvidia-smi
   ```

2. **Out of Memory**
   ```bash
   # Reduce VRAM usage in .env
   MAX_VRAM_MB=4000
   ```

3. **Network Issues**
   ```bash
   # Test local access first
   curl http://localhost:8000/health/
   
   # Check firewall
   sudo ufw status
   ```

4. **SSL Issues**
   ```bash
   # Generate self-signed certificate for testing
   openssl req -x509 -newkey rsa:4096 -keyout ssl/key.pem -out ssl/cert.pem -days 365 -nodes
   ```

## 📚 Additional Resources

- **Full Guide**: `GPU_PUBLIC_DEPLOYMENT_GUIDE.md`
- **API Documentation**: Available at `/api/schema/` when running
- **Docker Documentation**: [Docker GPU Support](https://docs.docker.com/config/containers/resource_constraints/#gpu)
- **NVIDIA Container Toolkit**: [Installation Guide](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/install-guide.html)

## 🎉 Success!

Once deployed, your DreamBees API will be accessible at:
- **HTTP**: `http://your-public-ip:8000`
- **HTTPS**: `https://your-domain.com` (if SSL configured)

Your GPU-accelerated image generation API is now ready for public use! 🚀
