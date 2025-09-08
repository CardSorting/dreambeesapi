# Celery Auto-Start Guide 🚀

This guide explains how to automatically start the Celery worker with your Django application, eliminating the need for separate commands.

## 🎯 Available Startup Methods

### 1. **Auto-Start (Recommended)**
The simplest method - Celery worker starts automatically when Django starts.

**How it works:**
- Uses Django's `AppConfig.ready()` method
- Starts Celery worker in a background thread
- Only works in development mode (`DEBUG=True`)
- Automatically checks for Redis availability

**Usage:**
```bash
# Simple startup
start_auto.bat

# Or manually
cd api
python manage.py runserver
```

**Configuration:**
Add to your `.env` file:
```env
AUTO_START_CELERY=True
```

### 2. **Management Command**
A custom Django management command that runs both services in the same process.

**Usage:**
```bash
cd api
python manage.py runserver_with_celery
```

**Options:**
```bash
python manage.py runserver_with_celery --help
```

### 3. **Integrated Startup Script**
A comprehensive batch script with multiple options.

**Usage:**
```bash
start_with_celery.bat
```

**Options:**
1. Auto-start (Django + Celery in same process)
2. Management Command (Django + Celery integrated)
3. Separate Windows (Django and Celery in different windows)
4. Django Only (no Celery worker)
5. Test Setup

### 4. **Traditional Separate Commands**
The original method for comparison.

**Usage:**
```bash
# Terminal 1: Start Celery worker
cd api
celery -A dreambees_api worker --loglevel=info --pool=solo

# Terminal 2: Start Django server
cd api
python manage.py runserver
```

## ⚙️ Configuration Options

### Environment Variables

Add these to your `.env` file:

```env
# Celery Configuration
CELERY_BROKER_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/0

# Auto-start Celery worker with Django (development only)
AUTO_START_CELERY=True
```

### Django Settings

The following settings control the auto-start behavior:

```python
# In settings.py
AUTO_START_CELERY = config('AUTO_START_CELERY', default=True, cast=bool)
```

## 🔧 How It Works

### Auto-Start Method

1. **AppConfig.ready()**: When Django starts, the `ImageGenerationConfig.ready()` method is called
2. **Development Check**: Only runs in development mode (`DEBUG=True`)
3. **Redis Check**: Verifies Redis is available before starting Celery
4. **Background Thread**: Starts Celery worker in a daemon thread
5. **Automatic Cleanup**: Celery worker stops when Django stops

### Management Command Method

1. **Custom Command**: `runserver_with_celery` command starts both services
2. **Process Management**: Uses subprocess to manage Celery worker
3. **Signal Handling**: Graceful shutdown on Ctrl+C
4. **Output Streaming**: Shows both Django and Celery logs

## 🚨 Important Notes

### Development Only
- Auto-start only works in development mode (`DEBUG=True`)
- In production, use proper process managers like systemd, supervisor, or Docker

### Redis Dependency
- All methods require Redis to be running
- Auto-start will skip Celery if Redis is unavailable
- Check Redis with: `net start redis` (Windows)

### Thread Safety
- Celery worker runs in a daemon thread
- Safe for development use
- Production deployments should use separate processes

## 🧪 Testing

### Test Auto-Start
```bash
# Start with auto-start
start_auto.bat

# In another terminal, test Celery
cd api
python test_celery.py
```

### Test Management Command
```bash
# Start with management command
cd api
python manage.py runserver_with_celery

# Test in another terminal
cd api
python test_celery.py
```

### Test Setup
```bash
# Run comprehensive tests
cd api
python test_full_setup.py
```

## 🐛 Troubleshooting

### Redis Not Available
```
❌ Redis connection failed. Please start Redis service first.
Run: net start redis
```
**Solution**: Start Redis service or check Redis configuration

### Celery Worker Fails to Start
```
❌ Failed to start Celery worker: [error message]
```
**Solution**: Check Celery configuration and Redis connection

### Auto-Start Not Working
```
⚠️  Redis not available, skipping Celery worker startup
```
**Solution**: Ensure Redis is running and `AUTO_START_CELERY=True` in settings

### Port Already in Use
```
Error: That port is already in use
```
**Solution**: Use a different port or stop the existing service

## 📁 File Structure

```
dreambeesapi/
├── api/
│   ├── image_generation/
│   │   ├── management/
│   │   │   ├── __init__.py
│   │   │   └── commands/
│   │   │       ├── __init__.py
│   │   │       └── runserver_with_celery.py
│   │   └── apps.py (modified)
│   ├── dreambees_api/
│   │   ├── settings.py (modified)
│   │   └── celery.py
│   └── manage.py
├── start_auto.bat
├── start_with_celery.bat
└── CELERY_AUTO_START_GUIDE.md
```

## 🎉 Benefits

1. **Simplified Development**: No need to manage multiple terminals
2. **Automatic Startup**: Celery worker starts with Django
3. **Error Handling**: Graceful fallback if Redis is unavailable
4. **Multiple Options**: Choose the method that works best for you
5. **Production Ready**: Easy to disable for production deployments

## 🔄 Migration from Manual Startup

If you're currently using manual startup:

1. **Backup**: Your current startup scripts still work
2. **Test**: Try the auto-start method first
3. **Configure**: Add `AUTO_START_CELERY=True` to your `.env`
4. **Switch**: Use `start_auto.bat` instead of separate commands
5. **Verify**: Test that background tasks still work

## 🚀 Quick Start

1. **Ensure Redis is running**: `net start redis`
2. **Use auto-start**: `start_auto.bat`
3. **Access API**: http://localhost:8000
4. **Test Celery**: Background tasks will work automatically

That's it! Your Celery worker now starts automatically with Django. 🎉
