#!/usr/bin/env python3
"""
Test Celery with Redis backend
"""
import os
import sys
import django
from django.conf import settings

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dreambees_api.settings')
django.setup()

def test_celery_connection():
    """Test Celery connection to Redis"""
    try:
        from celery import Celery
        from dreambees_api.celery import app
        
        print("Testing Celery connection to Redis...")
        print("=" * 50)
        
        # Test basic connection
        with app.connection() as conn:
            conn.ensure_connection(max_retries=3)
            print("✅ Celery successfully connected to Redis broker!")
        
        # Test Redis backend
        try:
            # Try to set a test result
            result = app.send_task('test_task', args=[], kwargs={})
            print(f"✅ Celery task queued successfully: {result.id}")
        except Exception as e:
            print(f"⚠️  Task queuing test failed: {e}")
        
        # Display configuration
        print("\nCelery Configuration:")
        print(f"  Broker URL: {app.conf.broker_url}")
        print(f"  Result Backend: {app.conf.result_backend}")
        print(f"  Task Serializer: {app.conf.task_serializer}")
        print(f"  Result Serializer: {app.conf.result_serializer}")
        
        return True
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        print("Make sure Celery is installed: pip install celery")
        return False
    except Exception as e:
        print(f"❌ Celery connection error: {e}")
        return False

def test_redis_direct():
    """Test Redis connection directly"""
    try:
        import redis
        r = redis.Redis(host='localhost', port=6379, db=0)
        
        # Test basic operations
        r.set('test_key', 'test_value')
        value = r.get('test_key')
        r.delete('test_key')
        
        if value == b'test_value':
            print("✅ Redis direct connection and operations working!")
            return True
        else:
            print("❌ Redis operations failed")
            return False
            
    except Exception as e:
        print(f"❌ Redis direct test error: {e}")
        return False

if __name__ == "__main__":
    print("Testing Celery and Redis integration...")
    print("=" * 50)
    
    # Test Redis directly first
    redis_ok = test_redis_direct()
    
    # Test Celery
    celery_ok = test_celery_connection()
    
    print("\n" + "=" * 50)
    if redis_ok and celery_ok:
        print("🎉 Redis and Celery are properly configured!")
        print("You can now start Celery workers with: celery -A dreambees_api worker --loglevel=info")
    else:
        print("❌ Some issues detected. Check the error messages above.")
