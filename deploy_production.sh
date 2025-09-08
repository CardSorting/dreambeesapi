#!/bin/bash

echo "DreamBees API - Production Deployment Script"
echo "============================================"
echo

# Check if we're in the right directory
if [ ! -f "api/manage.py" ]; then
    echo "❌ Error: manage.py not found. Please run this script from the project root directory."
    echo "Current directory: $(pwd)"
    exit 1
fi

echo "🔍 Checking system requirements..."

# Check if Docker is installed
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed or not in PATH"
    echo "Please install Docker: https://docs.docker.com/get-docker/"
    exit 1
fi

# Check if Docker Compose is installed
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed or not in PATH"
    echo "Please install Docker Compose: https://docs.docker.com/compose/install/"
    exit 1
fi

# Check if NVIDIA Container Toolkit is available
if ! docker run --rm --gpus all nvidia/cuda:11.8-base-ubuntu20.04 nvidia-smi &> /dev/null; then
    echo "⚠️  NVIDIA Container Toolkit not detected"
    echo "GPU acceleration may not work properly"
    read -p "Continue anyway? (y/n): " continue
    if [[ ! $continue =~ ^[Yy]$ ]]; then
        echo "Deployment cancelled"
        exit 1
    fi
fi

echo "✅ System requirements check passed"
echo

echo "📋 Deployment Options:"
echo "1. Docker Compose (Recommended)"
echo "2. Direct Server Deployment"
echo "3. Test GPU Access Only"
echo "4. Exit"
echo

read -p "Enter your choice (1-4): " choice

case $choice in
    1)
        docker_deploy
        ;;
    2)
        direct_deploy
        ;;
    3)
        test_gpu
        ;;
    4)
        echo "👋 Deployment cancelled"
        exit 0
        ;;
    *)
        echo "Invalid choice. Please try again."
        exit 1
        ;;
esac

docker_deploy() {
    echo
    echo "🐳 Starting Docker Compose deployment..."
    echo

    # Check if .env file exists
    if [ ! -f "api/.env" ]; then
        echo "📝 Creating production environment file..."
        cp "api/env.production" "api/.env"
        echo
        echo "⚠️  IMPORTANT: Please edit api/.env file with your production settings:"
        echo "   - Update SECRET_KEY"
        echo "   - Update ALLOWED_HOSTS with your domain/IP"
        echo "   - Update CORS_ALLOWED_ORIGINS"
        echo "   - Configure other settings as needed"
        echo
        read -p "Press Enter to continue after editing .env file..."
    fi

    # Create SSL directory if it doesn't exist
    mkdir -p ssl

    echo "🔧 Building and starting services..."
    docker-compose down
    docker-compose up -d --build

    echo
    echo "⏳ Waiting for services to start..."
    sleep 10

    echo "🔍 Checking service health..."
    docker-compose ps

    echo
    echo "📊 Running database migrations..."
    docker-compose exec web python manage.py migrate

    echo
    echo "📁 Collecting static files..."
    docker-compose exec web python manage.py collectstatic --noinput

    echo
    echo "🧪 Testing GPU access..."
    docker-compose exec web python -c "import torch; print('CUDA available:', torch.cuda.is_available()); print('GPU count:', torch.cuda.device_count() if torch.cuda.is_available() else 0)"

    echo
    echo "✅ Docker deployment completed!"
    echo
    echo "🌐 Your API should be available at:"
    echo "   HTTP:  http://your-domain.com"
    echo "   HTTPS: https://your-domain.com (if SSL configured)"
    echo
    echo "📋 Useful commands:"
    echo "   View logs: docker-compose logs -f"
    echo "   Stop services: docker-compose down"
    echo "   Restart services: docker-compose restart"
    echo "   Update services: docker-compose up -d --build"
    echo
}

direct_deploy() {
    echo
    echo "🖥️  Starting direct server deployment..."
    echo

    # Check if Python is available
    if ! command -v python3 &> /dev/null; then
        echo "❌ Python 3 is not installed or not in PATH"
        exit 1
    fi

    # Check if pip is available
    if ! command -v pip3 &> /dev/null; then
        echo "❌ pip3 is not installed or not in PATH"
        exit 1
    fi

    echo "📦 Installing dependencies..."
    cd api
    pip3 install -r requirements.txt

    echo
    echo "🔧 Configuring environment..."
    if [ ! -f ".env" ]; then
        cp "env.production" ".env"
        echo
        echo "⚠️  IMPORTANT: Please edit .env file with your production settings"
        read -p "Press Enter to continue after editing .env file..."
    fi

    echo
    echo "🗄️  Running database migrations..."
    python3 manage.py migrate

    echo
    echo "📁 Collecting static files..."
    python3 manage.py collectstatic --noinput

    echo
    echo "🧪 Testing GPU access..."
    python3 -c "import torch; print('CUDA available:', torch.cuda.is_available()); print('GPU count:', torch.cuda.device_count() if torch.cuda.is_available() else 0)"

    echo
    echo "✅ Direct deployment setup completed!"
    echo
    echo "🚀 To start the services:"
    echo "   1. Start Redis: redis-server"
    echo "   2. Start Celery: celery -A dreambees_api worker --loglevel=info --pool=solo"
    echo "   3. Start Django: python3 manage.py runserver 0.0.0.0:8000"
    echo
    echo "🌐 Your API will be available at: http://your-domain.com:8000"
    echo
    cd ..
}

test_gpu() {
    echo
    echo "🧪 Testing GPU access..."
    echo

    # Check if Python is available
    if ! command -v python3 &> /dev/null; then
        echo "❌ Python 3 is not installed or not in PATH"
        exit 1
    fi

    echo "🔍 Testing CUDA availability..."
    python3 -c "import torch; print('PyTorch version:', torch.__version__); print('CUDA available:', torch.cuda.is_available()); print('CUDA version:', torch.version.cuda if torch.cuda.is_available() else 'N/A'); print('GPU count:', torch.cuda.device_count() if torch.cuda.is_available() else 0)"

    if [ $? -eq 0 ]; then
        echo
        echo "🔍 Testing GPU memory..."
        python3 -c "import torch; print('GPU memory:', torch.cuda.get_device_properties(0).total_memory / 1024**3, 'GB') if torch.cuda.is_available() else print('No GPU available')"
        
        echo
        echo "🔍 Testing tensor operations..."
        python3 -c "import torch; x = torch.randn(1000, 1000).cuda() if torch.cuda.is_available() else torch.randn(1000, 1000); y = torch.mm(x, x); print('Tensor operations:', 'Working' if y.shape == (1000, 1000) else 'Failed')"
    else
        echo "❌ GPU test failed"
    fi

    echo
    echo "✅ GPU test completed!"
}

echo
echo "📚 For more information, see GPU_PUBLIC_DEPLOYMENT_GUIDE.md"
echo
