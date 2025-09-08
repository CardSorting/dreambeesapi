#!/usr/bin/env python3
"""
Test PostgreSQL setup for DreamBees API
"""
import os
import sys
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dreambees_api.settings')
django.setup()

def test_postgres_connection():
    """Test PostgreSQL connection"""
    print("Testing PostgreSQL connection...")
    
    try:
        import psycopg2
        
        conn = psycopg2.connect(
            host='localhost',
            port=5432,
            user='postgres',
            password='63dc28340a274244a92ed6c148498adb',
            database='dreambees'
        )
        
        cursor = conn.cursor()
        cursor.execute("SELECT version();")
        version = cursor.fetchone()[0]
        print(f"✅ PostgreSQL connection successful: {version}")
        
        cursor.close()
        conn.close()
        return True
        
    except ImportError:
        print("❌ psycopg2 not installed. Install with: pip install psycopg2-binary")
        return False
    except Exception as e:
        print(f"❌ PostgreSQL connection failed: {e}")
        return False

def test_django_database():
    """Test Django database connection"""
    print("\nTesting Django database connection...")
    
    try:
        from django.db import connection
        
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            result = cursor.fetchone()
            if result[0] == 1:
                print("✅ Django database connection successful")
                
                # Test database info
                cursor.execute("SELECT current_database(), current_user, version();")
                db_info = cursor.fetchone()
                print(f"   Database: {db_info[0]}")
                print(f"   User: {db_info[1]}")
                print(f"   Version: {db_info[2]}")
                
                return True
            else:
                print("❌ Django database connection failed")
                return False
                
    except Exception as e:
        print(f"❌ Django database connection error: {e}")
        return False

def test_django_models():
    """Test Django models with PostgreSQL"""
    print("\nTesting Django models...")
    
    try:
        from django.contrib.auth.models import User
        from image_generation.models import GenerationRequest
        
        # Test User model
        user_count = User.objects.count()
        print(f"✅ User model working: {user_count} users")
        
        # Test GenerationRequest model
        request_count = GenerationRequest.objects.count()
        print(f"✅ GenerationRequest model working: {request_count} requests")
        
        return True
        
    except Exception as e:
        print(f"❌ Django models error: {e}")
        return False

def test_database_performance():
    """Test database performance"""
    print("\nTesting database performance...")
    
    try:
        import time
        from django.db import connection
        
        # Test query performance
        start_time = time.time()
        
        with connection.cursor() as cursor:
            cursor.execute("SELECT COUNT(*) FROM information_schema.tables WHERE table_schema = 'public';")
            table_count = cursor.fetchone()[0]
        
        end_time = time.time()
        query_time = (end_time - start_time) * 1000  # Convert to milliseconds
        
        print(f"✅ Database performance test: {query_time:.2f}ms for table count query")
        print(f"   Tables in database: {table_count}")
        
        return True
        
    except Exception as e:
        print(f"❌ Database performance test error: {e}")
        return False

def main():
    """Run all PostgreSQL tests"""
    print("DreamBees API - PostgreSQL Test")
    print("=" * 40)
    
    tests = [
        ("PostgreSQL Connection", test_postgres_connection),
        ("Django Database", test_django_database),
        ("Django Models", test_django_models),
        ("Database Performance", test_database_performance),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} failed with exception: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 40)
    print("TEST SUMMARY")
    print("=" * 40)
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nPassed: {passed}/{len(results)} tests")
    
    if passed == len(results):
        print("\n🎉 PostgreSQL setup is working perfectly!")
        print("\nBenefits of PostgreSQL over SQLite:")
        print("- Better performance for concurrent users")
        print("- Advanced data types and features")
        print("- Better scalability")
        print("- ACID compliance")
        print("- Full-text search capabilities")
    else:
        print(f"\n⚠️  {len(results) - passed} test(s) failed.")
        print("Please check the error messages above.")

if __name__ == "__main__":
    main()
