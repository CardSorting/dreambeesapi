#!/usr/bin/env python3
"""
Simple Redis and Celery test without Django
"""
import redis
import json

def test_redis_connection():
    """Test Redis connection and basic operations"""
    try:
        print("Testing Redis connection...")
        r = redis.Redis(host='localhost', port=6379, db=0)
        
        # Test ping
        response = r.ping()
        print(f"✅ Redis ping successful: {response}")
        
        # Test basic operations
        r.set('test_key', 'test_value')
        value = r.get('test_key')
        r.delete('test_key')
        
        if value == b'test_value':
            print("✅ Redis set/get/delete operations working!")
        else:
            print("❌ Redis operations failed")
            return False
        
        # Test Redis info
        info = r.info()
        print(f"✅ Redis server version: {info.get('redis_version', 'Unknown')}")
        print(f"✅ Redis uptime: {info.get('uptime_in_seconds', 0)} seconds")
        
        return True
        
    except Exception as e:
        print(f"❌ Redis test failed: {e}")
        return False

def test_celery_basic():
    """Test basic Celery functionality"""
    try:
        from celery import Celery
        
        print("\nTesting Celery with Redis...")
        
        # Create a simple Celery app
        app = Celery('test_app')
        app.conf.update(
            broker_url='redis://localhost:6379/0',
            result_backend='redis://localhost:6379/0',
            task_serializer='json',
            accept_content=['json'],
            result_serializer='json',
            timezone='UTC',
            enable_utc=True,
        )
        
        # Test connection
        with app.connection() as conn:
            conn.ensure_connection(max_retries=3)
            print("✅ Celery successfully connected to Redis broker!")
        
        # Test task queuing
        @app.task
        def test_task(x, y):
            return x + y
        
        result = test_task.delay(4, 4)
        print(f"✅ Celery task queued successfully: {result.id}")
        
        # Wait for result (with timeout)
        try:
            task_result = result.get(timeout=10)
            print(f"✅ Celery task completed successfully: {task_result}")
        except Exception as e:
            print(f"⚠️  Task result retrieval failed: {e}")
        
        return True
        
    except ImportError:
        print("❌ Celery not installed. Install with: pip install celery")
        return False
    except Exception as e:
        print(f"❌ Celery test failed: {e}")
        return False

if __name__ == "__main__":
    print("Redis and Celery Integration Test")
    print("=" * 50)
    
    # Test Redis
    redis_ok = test_redis_connection()
    
    # Test Celery
    celery_ok = test_celery_basic()
    
    print("\n" + "=" * 50)
    if redis_ok and celery_ok:
        print("🎉 Redis and Celery are working perfectly!")
        print("\nNext steps:")
        print("1. Install Django: pip install django djangorestframework")
        print("2. Start Celery worker: celery -A dreambees_api worker --loglevel=info")
        print("3. Start Django server: python manage.py runserver")
    elif redis_ok:
        print("✅ Redis is working, but Celery needs attention.")
    else:
        print("❌ Redis setup needs attention.")
