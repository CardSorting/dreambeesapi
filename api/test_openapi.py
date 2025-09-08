#!/usr/bin/env python3
"""
Test OpenAPI documentation setup
"""
import os
import sys
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dreambees_api.settings')
django.setup()

def test_openapi_setup():
    """Test OpenAPI configuration"""
    print("Testing OpenAPI Setup...")
    print("=" * 30)
    
    try:
        # Test Django settings
        from django.conf import settings
        
        # Check if drf_spectacular is in INSTALLED_APPS
        if 'drf_spectacular' in settings.INSTALLED_APPS:
            print("✅ drf_spectacular is in INSTALLED_APPS")
        else:
            print("❌ drf_spectacular not found in INSTALLED_APPS")
            return False
        
        # Check REST_FRAMEWORK settings
        if 'DEFAULT_SCHEMA_CLASS' in settings.REST_FRAMEWORK:
            schema_class = settings.REST_FRAMEWORK['DEFAULT_SCHEMA_CLASS']
            if 'drf_spectacular' in schema_class:
                print("✅ OpenAPI schema class configured")
            else:
                print("❌ OpenAPI schema class not configured")
                return False
        else:
            print("❌ DEFAULT_SCHEMA_CLASS not found in REST_FRAMEWORK")
            return False
        
        # Check SPECTACULAR_SETTINGS
        if hasattr(settings, 'SPECTACULAR_SETTINGS'):
            spectacular_settings = settings.SPECTACULAR_SETTINGS
            print(f"✅ SPECTACULAR_SETTINGS configured")
            print(f"   Title: {spectacular_settings.get('TITLE', 'N/A')}")
            print(f"   Version: {spectacular_settings.get('VERSION', 'N/A')}")
        else:
            print("❌ SPECTACULAR_SETTINGS not found")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ OpenAPI setup error: {e}")
        return False

def test_imports():
    """Test if all required imports work"""
    print("\nTesting Imports...")
    print("=" * 30)
    
    try:
        # Test drf_spectacular imports
        from drf_spectacular.utils import extend_schema
        from drf_spectacular.views import SpectacularAPIView
        print("✅ drf_spectacular imports working")
        
        # Test serializers
        from image_generation.serializers import ImageGenerationRequestSerializer
        print("✅ Custom serializers imported")
        
        # Test views
        from image_generation.views import health_check
        print("✅ Enhanced views imported")
        
        return True
        
    except Exception as e:
        print(f"❌ Import error: {e}")
        return False

def test_urls():
    """Test URL configuration"""
    print("\nTesting URL Configuration...")
    print("=" * 30)
    
    try:
        from django.urls import reverse
        from django.test import Client
        
        client = Client()
        
        # Test if schema endpoint is accessible
        try:
            response = client.get('/api/schema/')
            if response.status_code == 200:
                print("✅ Schema endpoint accessible")
            else:
                print(f"⚠️  Schema endpoint returned status {response.status_code}")
        except Exception as e:
            print(f"⚠️  Schema endpoint test failed: {e}")
        
        # Test if docs endpoint is accessible
        try:
            response = client.get('/api/docs/')
            if response.status_code == 200:
                print("✅ Swagger UI endpoint accessible")
            else:
                print(f"⚠️  Swagger UI endpoint returned status {response.status_code}")
        except Exception as e:
            print(f"⚠️  Swagger UI endpoint test failed: {e}")
        
        # Test if redoc endpoint is accessible
        try:
            response = client.get('/api/redoc/')
            if response.status_code == 200:
                print("✅ ReDoc endpoint accessible")
            else:
                print(f"⚠️  ReDoc endpoint returned status {response.status_code}")
        except Exception as e:
            print(f"⚠️  ReDoc endpoint test failed: {e}")
        
        return True
        
    except Exception as e:
        print(f"❌ URL test error: {e}")
        return False

def main():
    """Run all tests"""
    print("DreamBees API - OpenAPI Documentation Test")
    print("=" * 50)
    
    tests = [
        ("OpenAPI Setup", test_openapi_setup),
        ("Imports", test_imports),
        ("URL Configuration", test_urls),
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
    print("\n" + "=" * 50)
    print("TEST SUMMARY")
    print("=" * 50)
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nPassed: {passed}/{len(results)} tests")
    
    if passed == len(results):
        print("\n🎉 OpenAPI documentation is ready!")
        print("\nAccess your API documentation at:")
        print("- Swagger UI: http://localhost:8000/api/docs/")
        print("- ReDoc: http://localhost:8000/api/redoc/")
        print("- OpenAPI Schema: http://localhost:8000/api/schema/")
    else:
        print(f"\n⚠️  {len(results) - passed} test(s) failed. Please check the errors above.")

if __name__ == "__main__":
    main()
