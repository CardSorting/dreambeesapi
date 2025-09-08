#!/usr/bin/env python3
"""
Simple Redis connection test script
"""
import socket
import sys

def test_redis_connection():
    """Test if Redis is accessible on localhost:6379"""
    try:
        # Test if port 6379 is open
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5)
        result = sock.connect_ex(('localhost', 6379))
        sock.close()
        
        if result == 0:
            print("✅ Redis is running and accessible on localhost:6379")
            return True
        else:
            print("❌ Redis is not accessible on localhost:6379")
            return False
    except Exception as e:
        print(f"❌ Error testing Redis connection: {e}")
        return False

def test_redis_with_python_client():
    """Test Redis with Python redis client if available"""
    try:
        import redis
        r = redis.Redis(host='localhost', port=6379, db=0)
        response = r.ping()
        if response:
            print("✅ Redis Python client connection successful!")
            print(f"Redis server info: {r.info()['redis_version']}")
            return True
        else:
            print("❌ Redis ping failed")
            return False
    except ImportError:
        print("⚠️  Redis Python client not installed. Install with: pip install redis")
        return False
    except Exception as e:
        print(f"❌ Redis Python client error: {e}")
        return False

if __name__ == "__main__":
    print("Testing Redis connection...")
    print("=" * 40)
    
    # Test basic connectivity
    basic_test = test_redis_connection()
    
    # Test with Python client if available
    python_test = test_redis_with_python_client()
    
    print("=" * 40)
    if basic_test:
        print("🎉 Redis is ready for your Django project!")
        print("You can now start Celery workers and use Redis as your message broker.")
    else:
        print("❌ Redis setup needs attention.")
