# GPU Access for Public Self-Hosted Deployment 🚀

This guide explains how to deploy your DreamBees API with GPU access when self-hosting and forwarding to a public IP address.

## 🎯 Overview

Your webapp uses PyTorch with CUDA for GPU-accelerated image generation. When deploying publicly, you need to ensure:
1. **GPU Access**: CUDA drivers and libraries are available in the deployment environment
2. **Network Configuration**: Proper port forwarding and firewall settings
3. **Security**: Secure configuration for public access
4. **Performance**: Optimized settings for remote GPU access

## 🖥️ Deployment Options

### Option 1: Direct Server Deployment (Recommended)

Deploy directly on a server with GPU access:

#### Prerequisites
- **GPU Server**: NVIDIA GPU with CUDA support
- **Operating System**: Ubuntu 20.04+ or Windows Server
- **CUDA Toolkit**: 11.8+ (compatible with your PyTorch version)
- **Python**: 3.8+
- **Network**: Public IP with port forwarding capability

#### Server Setup

1. **Install CUDA Toolkit**:
```bash
# Ubuntu
wget https://developer.download.nvidia.com/compute/cuda/repos/ubuntu2004/x86_64/cuda-ubuntu2004.pin
sudo mv cuda-ubuntu2004.pin /etc/apt/preferences.d/cuda-repository-pin-600
wget https://developer.download.nvidia.com/compute/cuda/11.8.0/local_installers/cuda-repo-ubuntu2004-11-8-local_11.8.0-520.61.05-1_amd64.deb
sudo dpkg -i cuda-repo-ubuntu2004-11-8-local_11.8.0-520.61.05-1_amd64.deb
sudo cp /var/cuda-repo-ubuntu2004-11-8-local/cuda-*-keyring.gpg /usr/share/keyrings/
sudo apt-get update
sudo apt-get -y install cuda

# Verify installation
nvidia-smi
```

2. **Install Python Dependencies**:
```bash
# Install PyTorch with CUDA support
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Install other dependencies
pip install -r requirements.txt
```

3. **Configure Environment**:
```bash
# Create production environment file
cp env.example .env
```

### Option 2: Docker Deployment with GPU Support

Use Docker with NVIDIA Container Toolkit for easier deployment:

#### Prerequisites
- **Docker**: 20.10+
- **NVIDIA Container Toolkit**: For GPU access in containers
- **NVIDIA Driver**: Compatible with your GPU

#### Docker Setup

1. **Install NVIDIA Container Toolkit**:
```bash
# Ubuntu
distribution=$(. /etc/os-release;echo $ID$VERSION_ID)
curl -s -L https://nvidia.github.io/nvidia-docker/gpgkey | sudo apt-key add -
curl -s -L https://nvidia.github.io/nvidia-docker/$distribution/nvidia-docker.list | sudo tee /etc/apt/sources.list.d/nvidia-docker.list

sudo apt-get update && sudo apt-get install -y nvidia-docker2
sudo systemctl restart docker
```

2. **Test GPU Access**:
```bash
docker run --rm --gpus all nvidia/cuda:11.8-base-ubuntu20.04 nvidia-smi
```

## 🔧 Configuration for Public Deployment

### 1. Environment Configuration

Create a production `.env` file:

```env
# Django Settings
SECRET_KEY=your-very-secure-secret-key-here
DEBUG=False
ALLOWED_HOSTS=your-domain.com,your-public-ip,localhost,127.0.0.1

# Model Configuration
MODEL_PATH=../models/GALGen_pruned.safetensors
DIFFUSER_SCRIPT_PATH=../dreambees-diffuser/src/final_working_diffuser.py

# Image Generation Settings
MAX_IMAGE_SIZE=1024
MIN_IMAGE_SIZE=256
DEFAULT_IMAGE_SIZE=512
MAX_PROMPT_LENGTH=500
MAX_NEGATIVE_PROMPT_LENGTH=500

# Performance Settings (Optimized for public deployment)
MAX_VRAM_MB=8000
DEFAULT_QUALITY_MODE=balanced
DEFAULT_SCHEDULER=euler_a
DEFAULT_STEPS=20

# Celery Configuration
CELERY_BROKER_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/0
AUTO_START_CELERY=True

# Security Settings
CORS_ALLOWED_ORIGINS=https://your-domain.com,https://your-frontend.com
CORS_ALLOW_CREDENTIALS=True
```

### 2. Network Configuration

#### Port Forwarding
Configure your router/firewall to forward ports:

```bash
# Forward external port 80/443 to internal port 8000
# External Port 80 (HTTP) -> Internal Port 8000
# External Port 443 (HTTPS) -> Internal Port 8000 (if using SSL)
```

#### Firewall Configuration
```bash
# Ubuntu UFW
sudo ufw allow 8000/tcp
sudo ufw allow 6379/tcp  # Redis
sudo ufw allow 22/tcp    # SSH
sudo ufw enable

# Or using iptables
sudo iptables -A INPUT -p tcp --dport 8000 -j ACCEPT
sudo iptables -A INPUT -p tcp --dport 6379 -j ACCEPT
```

### 3. Production Django Settings

Update your `settings.py` for production:

```python
# Security settings for production
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# HTTPS settings (if using SSL)
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# CORS settings
CORS_ALLOWED_ORIGINS = [
    "https://your-domain.com",
    "https://your-frontend.com",
]
CORS_ALLOW_CREDENTIALS = True
```

## 🐳 Docker Deployment

### Dockerfile for GPU Support

```dockerfile
FROM nvidia/cuda:11.8-devel-ubuntu20.04

# Set environment variables
ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1

# Install system dependencies
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    python3-dev \
    build-essential \
    libgl1-mesa-glx \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

# Set working directory
WORKDIR /app

# Copy requirements and install Python dependencies
COPY api/requirements.txt .
RUN pip3 install --no-cache-dir torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
RUN pip3 install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create necessary directories
RUN mkdir -p /app/api/logs /app/api/media /app/api/staticfiles

# Set permissions
RUN chmod +x /app/api/manage.py

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health/ || exit 1

# Start command
CMD ["python3", "/app/api/manage.py", "runserver", "0.0.0.0:8000"]
```

### Docker Compose for Full Stack

```yaml
version: '3.8'

services:
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    restart: unless-stopped

  web:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DEBUG=False
      - ALLOWED_HOSTS=your-domain.com,your-public-ip
      - CELERY_BROKER_URL=redis://redis:6379/0
      - CELERY_RESULT_BACKEND=redis://redis:6379/0
    volumes:
      - ./models:/app/models
      - ./api/media:/app/api/media
      - ./api/logs:/app/api/logs
    depends_on:
      - redis
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]
    restart: unless-stopped

  celery:
    build: .
    command: celery -A dreambees_api worker --loglevel=info --pool=solo
    environment:
      - CELERY_BROKER_URL=redis://redis:6379/0
      - CELERY_RESULT_BACKEND=redis://redis:6379/0
    volumes:
      - ./models:/app/models
      - ./api/media:/app/api/media
    depends_on:
      - redis
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]
    restart: unless-stopped

volumes:
  redis_data:
```

## 🚀 Deployment Commands

### Direct Server Deployment

```bash
# 1. Clone and setup
git clone <your-repo>
cd dreambeesapi

# 2. Install dependencies
pip install -r api/requirements.txt

# 3. Configure environment
cp api/env.example api/.env
# Edit api/.env with your production settings

# 4. Start services
cd api
python manage.py migrate
python manage.py collectstatic --noinput

# 5. Start with production server (Gunicorn)
pip install gunicorn
gunicorn --bind 0.0.0.0:8000 --workers 4 dreambees_api.wsgi:application

# 6. Start Celery worker (in separate terminal)
celery -A dreambees_api worker --loglevel=info --pool=solo
```

### Docker Deployment

```bash
# 1. Build and start
docker-compose up -d --build

# 2. Run migrations
docker-compose exec web python manage.py migrate

# 3. Collect static files
docker-compose exec web python manage.py collectstatic --noinput

# 4. Check logs
docker-compose logs -f web
docker-compose logs -f celery
```

## 🔍 GPU Verification

### Test GPU Access

Create a test script to verify GPU functionality:

```python
# test_gpu.py
import torch
import sys

def test_gpu():
    print("🔍 Testing GPU Access...")
    
    # Check CUDA availability
    if torch.cuda.is_available():
        print(f"✅ CUDA is available")
        print(f"   GPU Count: {torch.cuda.device_count()}")
        print(f"   Current Device: {torch.cuda.current_device()}")
        print(f"   Device Name: {torch.cuda.get_device_name(0)}")
        
        # Test tensor operations
        x = torch.randn(1000, 1000).cuda()
        y = torch.randn(1000, 1000).cuda()
        z = torch.mm(x, y)
        print(f"✅ GPU tensor operations working")
        print(f"   Result shape: {z.shape}")
        
        # Test memory
        memory_allocated = torch.cuda.memory_allocated() / 1024**2
        memory_reserved = torch.cuda.memory_reserved() / 1024**2
        print(f"   Memory allocated: {memory_allocated:.1f} MB")
        print(f"   Memory reserved: {memory_reserved:.1f} MB")
        
        return True
    else:
        print("❌ CUDA is not available")
        print("   PyTorch version:", torch.__version__)
        return False

if __name__ == "__main__":
    success = test_gpu()
    sys.exit(0 if success else 1)
```

Run the test:
```bash
python test_gpu.py
```

## 🛡️ Security Considerations

### 1. SSL/TLS Configuration

Use a reverse proxy (Nginx) with SSL:

```nginx
# /etc/nginx/sites-available/dreambees-api
server {
    listen 80;
    server_name your-domain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name your-domain.com;

    ssl_certificate /path/to/your/certificate.crt;
    ssl_certificate_key /path/to/your/private.key;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### 2. Rate Limiting

Implement rate limiting to prevent abuse:

```python
# In your Django settings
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

### 3. API Authentication

Add API key authentication:

```python
# In your views
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import TokenAuthentication

class ImageGenerationView(APIView):
    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
    # ... rest of your view
```

## 📊 Monitoring and Logging

### 1. GPU Monitoring

Monitor GPU usage:

```bash
# Real-time GPU monitoring
watch -n 1 nvidia-smi

# Or use nvtop for better visualization
sudo apt install nvtop
nvtop
```

### 2. Application Logging

Configure comprehensive logging:

```python
# In settings.py
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': BASE_DIR / 'logs' / 'django.log',
            'maxBytes': 1024*1024*15,  # 15MB
            'backupCount': 10,
            'formatter': 'verbose',
        },
        'gpu_file': {
            'level': 'DEBUG',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': BASE_DIR / 'logs' / 'gpu.log',
            'maxBytes': 1024*1024*15,  # 15MB
            'backupCount': 10,
            'formatter': 'verbose',
        },
    },
    'loggers': {
        'image_generation': {
            'handlers': ['file', 'gpu_file'],
            'level': 'DEBUG',
            'propagate': False,
        },
    },
}
```

## 🔧 Troubleshooting

### Common Issues

1. **CUDA Out of Memory**:
   - Reduce `MAX_VRAM_MB` in settings
   - Enable more aggressive memory optimizations
   - Use smaller image sizes

2. **GPU Not Detected**:
   - Check NVIDIA driver installation: `nvidia-smi`
   - Verify CUDA toolkit: `nvcc --version`
   - Test PyTorch CUDA: `python -c "import torch; print(torch.cuda.is_available())"`

3. **Network Issues**:
   - Check firewall settings
   - Verify port forwarding
   - Test local access first

4. **Performance Issues**:
   - Monitor GPU utilization
   - Check memory usage
   - Optimize batch sizes

### Debug Commands

```bash
# Check GPU status
nvidia-smi

# Test CUDA installation
python -c "import torch; print(torch.cuda.is_available())"

# Check network connectivity
curl -I http://your-public-ip:8000/

# Monitor system resources
htop
iotop
```

## 📈 Performance Optimization

### 1. GPU Memory Optimization

```python
# In your diffuser service
config = FinalOptimizationConfig(
    max_vram_mb=6000,  # Adjust based on your GPU
    enable_cpu_offload=True,
    enable_sequential_processing=True,
    enable_memory_efficient_attention=True,
    enable_emergency_mode=False,  # Set to True if memory issues
)
```

### 2. Batch Processing

Enable batch processing for multiple requests:

```python
# Process multiple images in one GPU call
images = diffuser.generate_batch(
    prompts=["prompt1", "prompt2", "prompt3"],
    width=512,
    height=512
)
```

### 3. Caching

Implement smart caching for repeated requests:

```python
# Cache embeddings and results
if self.memory_manager.smart_cache:
    cached_result = self.memory_manager.smart_cache.get_cached_embeddings(
        prompt, negative_prompt, width, height
    )
```

## 🎯 Production Checklist

- [ ] GPU drivers and CUDA toolkit installed
- [ ] Environment variables configured for production
- [ ] SSL/TLS certificate installed
- [ ] Firewall and port forwarding configured
- [ ] Rate limiting implemented
- [ ] Monitoring and logging set up
- [ ] Backup strategy in place
- [ ] Performance testing completed
- [ ] Security audit performed
- [ ] Documentation updated

## 🆘 Support

If you encounter issues:

1. Check the logs: `tail -f api/logs/django.log`
2. Verify GPU status: `nvidia-smi`
3. Test network connectivity
4. Review firewall settings
5. Check resource usage

Your DreamBees API is now ready for public deployment with full GPU acceleration! 🚀
