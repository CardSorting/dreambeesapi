#!/usr/bin/env python3
"""
Test public IP access for DreamBees API
"""

import requests
import time

def test_public_ip():
    """Test public IP access"""
    public_ip = "136.36.127.72"
    port = "8000"
    url = f"http://{public_ip}:{port}/api/v1/health/"
    
    print(f"🔍 Testing public IP access: {url}")
    
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            print("✅ Public IP access working!")
            print(f"   Status: {response.status_code}")
            print(f"   Response: {response.json()}")
            return True
        else:
            print(f"❌ Public IP access failed: HTTP {response.status_code}")
            print(f"   Response: {response.text}")
            return False
    except requests.exceptions.ConnectionError as e:
        print(f"❌ Connection failed: {e}")
        print("   This usually means port forwarding is not configured")
        return False
    except requests.exceptions.Timeout as e:
        print(f"❌ Request timed out: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

def test_local_access():
    """Test local access for comparison"""
    print("🔍 Testing local access for comparison...")
    
    try:
        response = requests.get("http://localhost:8000/api/v1/health/", timeout=5)
        if response.status_code == 200:
            print("✅ Local access working!")
            return True
        else:
            print(f"❌ Local access failed: HTTP {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Local access failed: {e}")
        return False

def main():
    print("🚀 Public IP Access Test")
    print("=" * 50)
    
    # Test local first
    local_ok = test_local_access()
    print()
    
    # Test public IP
    public_ok = test_public_ip()
    
    print("\n" + "=" * 50)
    print("📊 RESULTS")
    print("=" * 50)
    print(f"Local Access: {'✅' if local_ok else '❌'}")
    print(f"Public Access: {'✅' if public_ok else '❌'}")
    
    if public_ok:
        print("\n🎉 SUCCESS! Your API is accessible from the internet!")
        print("🌐 Public URL: http://136.36.127.72:8000")
        print("📚 API Docs: http://136.36.127.72:8000/api/docs/")
    elif local_ok:
        print("\n⚠️  Local access works but public access failed.")
        print("🔧 This usually means:")
        print("   1. Port forwarding is not configured on your router")
        print("   2. Windows Firewall is blocking the connection")
        print("   3. Your ISP is blocking incoming connections")
        print("\n📋 Next steps:")
        print("   1. Check Google Fiber router port forwarding settings")
        print("   2. Verify Windows Firewall allows port 8000")
        print("   3. Test from a different network (mobile hotspot)")
    else:
        print("\n❌ Both local and public access failed.")
        print("🔧 Check if Django server is running on port 8000")
    
    return public_ok

if __name__ == "__main__":
    main()
