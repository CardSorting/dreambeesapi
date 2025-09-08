#!/usr/bin/env python3
"""
Test script for Cloudflare Tunnel setup
"""

import requests
import json
import time
import sys
from urllib.parse import urljoin

def test_local_api():
    """Test the local API"""
    print("🔍 Testing local API...")
    
    try:
        response = requests.get("http://localhost:8000/api/v1/health/", timeout=10)
        if response.status_code == 200:
            print("✅ Local API is running")
            print(f"   Response: {response.json()}")
            return True
        else:
            print(f"❌ Local API returned status {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Local API is not accessible: {e}")
        return False

def test_tunnel_url(tunnel_url):
    """Test the tunnel URL"""
    print(f"🔍 Testing tunnel URL: {tunnel_url}")
    
    try:
        # Test health endpoint
        health_url = urljoin(tunnel_url, "/api/v1/health/")
        response = requests.get(health_url, timeout=30)
        
        if response.status_code == 200:
            print("✅ Tunnel is working")
            print(f"   Response: {response.json()}")
            
            # Test system status
            status_url = urljoin(tunnel_url, "/api/v1/status/")
            status_response = requests.get(status_url, timeout=30)
            
            if status_response.status_code == 200:
                print("✅ System status endpoint accessible")
                print(f"   Model loaded: {status_response.json().get('model_loaded', 'Unknown')}")
            else:
                print(f"⚠️  System status endpoint returned {status_response.status_code}")
            
            return True
        else:
            print(f"❌ Tunnel returned status {response.status_code}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Tunnel is not accessible: {e}")
        return False

def test_image_generation(tunnel_url):
    """Test image generation through tunnel"""
    print("🔍 Testing image generation...")
    
    try:
        generate_url = urljoin(tunnel_url, "/api/v1/generate/")
        
        payload = {
            "prompt": "A simple test image",
            "width": 256,
            "height": 256,
            "num_inference_steps": 5,
            "quality_mode": "speed"
        }
        
        response = requests.post(
            generate_url, 
            json=payload, 
            timeout=120,  # Image generation can take time
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 201:
            print("✅ Image generation successful")
            result = response.json()
            print(f"   Request ID: {result.get('id')}")
            print(f"   Status: {result.get('status')}")
            if result.get('image_url'):
                print(f"   Image URL: {result.get('image_url')}")
            return True
        else:
            print(f"❌ Image generation failed with status {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Image generation test failed: {e}")
        return False

def main():
    """Main test function"""
    print("=" * 60)
    print("🚀 Cloudflare Tunnel Test Suite")
    print("=" * 60)
    
    # Test local API first
    local_ok = test_local_api()
    
    if not local_ok:
        print("\n❌ Local API is not running. Please start your API first:")
        print("   python manage.py runserver 0.0.0.0:8000")
        sys.exit(1)
    
    # Get tunnel URL from user
    print("\n" + "=" * 60)
    tunnel_url = input("Enter your tunnel URL (e.g., https://dreambees-api-abc123.trycloudflare.com): ").strip()
    
    if not tunnel_url:
        print("❌ No tunnel URL provided")
        sys.exit(1)
    
    if not tunnel_url.startswith(('http://', 'https://')):
        tunnel_url = 'https://' + tunnel_url
    
    # Test tunnel
    tunnel_ok = test_tunnel_url(tunnel_url)
    
    if not tunnel_ok:
        print("\n❌ Tunnel is not working. Please check:")
        print("   1. Tunnel is running (start_tunnel.bat)")
        print("   2. Tunnel URL is correct")
        print("   3. DNS has propagated (wait 1-2 minutes)")
        sys.exit(1)
    
    # Test image generation
    print("\n" + "=" * 60)
    test_gen = input("Test image generation? (y/n): ").strip().lower()
    
    if test_gen == 'y':
        gen_ok = test_image_generation(tunnel_url)
        
        if gen_ok:
            print("\n🎉 All tests passed! Your Cloudflare Tunnel is working perfectly!")
        else:
            print("\n⚠️  Tunnel is working but image generation failed. Check model loading.")
    else:
        print("\n🎉 Tunnel is working! Your API is accessible through Cloudflare.")
    
    print("\n" + "=" * 60)
    print("📋 Your API endpoints:")
    print(f"   Health: {urljoin(tunnel_url, '/api/v1/health/')}")
    print(f"   Status: {urljoin(tunnel_url, '/api/v1/status/')}")
    print(f"   Generate: {urljoin(tunnel_url, '/api/v1/generate/')}")
    print(f"   Docs: {urljoin(tunnel_url, '/api/docs/')}")
    print("=" * 60)

if __name__ == "__main__":
    main()
