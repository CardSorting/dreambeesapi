#!/usr/bin/env python3
"""
Quick test to verify Redis and Celery are working
"""
import os
import sys
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dreambees_api.settings')
django.setup()

def test_redis():
    """Test Redis connection"""
    try:
        import redis
        r = redis.Redis(host='localhost', port=6379, db=0)
        response = r.ping()
        print(f"✅ Redis: {response}")
        return True
    except Exception as e:
        print(f"❌ Redis: {e}")
        return False

def test_celery():
    """Test Celery connection"""
    try:
        from dreambees_api.celery import app
        
        # Test connection
        with app.connection() as conn:
            conn.ensure_connection(max_retries=3)
            print("✅ Celery: Connected to Redis broker")
        
        # Test task queuing (without waiting for result)
        @app.task
        def test_task():
            return "Hello from Celery!"
        
        result = test_task.delay()
        print(f"✅ Celery: Task queued {result.id}")
        return True
        
    except Exception as e:
        print(f"❌ Celery: {e}")
        return False

def test_django():
    """Test Django setup"""
    try:
        from django.conf import settings
        print(f"✅ Django: {django.get_version()}")
        print(f"✅ Settings: Debug={settings.DEBUG}")
        return True
    except Exception as e:
        print(f"❌ Django: {e}")
        return False

if __name__ == "__main__":
    print("Quick System Test")
    print("=" * 20)
    
    redis_ok = test_redis()
    celery_ok = test_celery()
    django_ok = test_django()
    
    print("\n" + "=" * 20)
    if redis_ok and celery_ok and django_ok:
        print("🎉 All systems working!")
        print("\nYou can now:")
        print("1. Start Celery: python -m celery -A dreambees_api worker --loglevel=info --pool=solo")
        print("2. Start Django: python manage.py runserver")
    else:
        print("❌ Some issues detected")
