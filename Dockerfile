# DreamBees API - GPU-Enabled Docker Image
FROM nvidia/cuda:11.8-devel-ubuntu20.04

# Set environment variables
ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1
ENV CUDA_VISIBLE_DEVICES=0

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
    curl \
    wget \
    git \
    && rm -rf /var/lib/apt/lists/*

# Create symbolic link for python
RUN ln -s /usr/bin/python3 /usr/bin/python

# Set working directory
WORKDIR /app

# Copy requirements and install Python dependencies
COPY api/requirements.txt .
RUN pip3 install --no-cache-dir --upgrade pip

# Install PyTorch with CUDA support first
RUN pip3 install --no-cache-dir torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# Install other dependencies
RUN pip3 install --no-cache-dir -r requirements.txt

# Install additional GPU optimization libraries
RUN pip3 install --no-cache-dir \
    xformers \
    flash-attn \
    accelerate \
    transformers \
    diffusers

# Copy application code
COPY . .

# Create necessary directories
RUN mkdir -p /app/api/logs /app/api/media /app/api/staticfiles /app/outputs

# Set permissions
RUN chmod +x /app/api/manage.py

# Create non-root user for security
RUN useradd -m -u 1000 dreambees && \
    chown -R dreambees:dreambees /app
USER dreambees

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=30s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health/ || exit 1

# Default command (can be overridden)
CMD ["python3", "/app/api/manage.py", "runserver", "0.0.0.0:8000"]
