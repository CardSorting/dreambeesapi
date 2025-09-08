#!/usr/bin/env python3
"""
Quick test for DreamBees API setup
"""

import requests
import time
import subprocess
import sys

def test_server():
    """Test if server is running"""
    print("🔍 Testing server...")
    
    # Wait a bit for server to start
    time.sleep(3)
    
    try:
        response = requests.get("http://localhost:8000/api/v1/health/", timeout=5)
        if response.status_code == 200:
            print("✅ Server is running!")
            print(f"   Response: {response.json()}")
            return True
        else:
            print(f"❌ Server returned HTTP {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Server not responding: {e}")
        return False

def test_network():
    """Test network access"""
    print("🔍 Testing network access...")
    
    try:
        response = requests.get("http://192.168.1.138:8000/api/v1/health/", timeout=5)
        if response.status_code == 200:
            print("✅ Network access working!")
            return True
        else:
            print(f"❌ Network access failed: HTTP {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Network access failed: {e}")
        return False

def main():
    print("🚀 Quick DreamBees API Test")
    print("=" * 40)
    
    # Test server
    server_ok = test_server()
    
    # Test network
    network_ok = test_network()
    
    print("\n" + "=" * 40)
    print("📊 RESULTS")
    print("=" * 40)
    print(f"Server: {'✅' if server_ok else '❌'}")
    print(f"Network: {'✅' if network_ok else '❌'}")
    
    if server_ok and network_ok:
        print("\n🎉 SUCCESS! Your API is working!")
        print("🌐 Access URLs:")
        print("   Local: http://localhost:8000")
        print("   Network: http://192.168.1.138:8000")
        print("   Public: http://YOUR_PUBLIC_IP:8000 (after port forwarding)")
    else:
        print("\n⚠️  Some issues detected. Check the errors above.")
    
    return server_ok and network_ok

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
