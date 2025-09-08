#!/usr/bin/env python3
"""
Test script for DreamBees API setup
Tests GPU, network, and API functionality
"""

import requests
import time
import subprocess
import sys

def test_gpu():
    """Test GPU functionality"""
    print("🔍 Testing GPU...")
    try:
        import torch
        if torch.cuda.is_available():
            gpu_name = torch.cuda.get_device_name(0)
            gpu_memory = torch.cuda.get_device_properties(0).total_memory / 1024**3
            print(f"✅ GPU: {gpu_name} ({gpu_memory:.1f} GB)")
            return True
        else:
            print("❌ GPU: CUDA not available")
            return False
    except Exception as e:
        print(f"❌ GPU test failed: {e}")
        return False

def test_network():
    """Test network configuration"""
    print("🔍 Testing network...")
    try:
        # Test localhost
        response = requests.get("http://localhost:8000/health/", timeout=5)
        if response.status_code == 200:
            print("✅ Local access: Working")
            local_ok = True
        else:
            print(f"❌ Local access: HTTP {response.status_code}")
            local_ok = False
    except Exception as e:
        print(f"❌ Local access: {e}")
        local_ok = False
    
    try:
        # Test network access
        response = requests.get("http://192.168.1.138:8000/health/", timeout=5)
        if response.status_code == 200:
            print("✅ Network access: Working")
            network_ok = True
        else:
            print(f"❌ Network access: HTTP {response.status_code}")
            network_ok = False
    except Exception as e:
        print(f"❌ Network access: {e}")
        network_ok = False
    
    return local_ok and network_ok

def test_api_endpoints():
    """Test API endpoints"""
    print("🔍 Testing API endpoints...")
    
    endpoints = [
        ("/health/", "Health Check"),
        ("/api/status/", "System Status"),
    ]
    
    results = []
    for endpoint, name in endpoints:
        try:
            response = requests.get(f"http://192.168.1.138:8000{endpoint}", timeout=5)
            if response.status_code == 200:
                print(f"✅ {name}: Working")
                results.append(True)
            else:
                print(f"❌ {name}: HTTP {response.status_code}")
                results.append(False)
        except Exception as e:
            print(f"❌ {name}: {e}")
            results.append(False)
    
    return all(results)

def test_image_generation():
    """Test image generation endpoint"""
    print("🔍 Testing image generation...")
    try:
        # Test with a simple prompt
        data = {
            "prompt": "a beautiful sunset",
            "width": 512,
            "height": 512,
            "num_inference_steps": 10  # Reduced for faster testing
        }
        
        response = requests.post(
            "http://192.168.1.138:8000/api/generate/",
            json=data,
            timeout=60  # Allow time for generation
        )
        
        if response.status_code == 201:
            result = response.json()
            print(f"✅ Image generation: Working")
            print(f"   Generation time: {result.get('generation_time', 'N/A')}s")
            print(f"   Memory usage: {result.get('memory_usage', 'N/A')}MB")
            return True
        else:
            print(f"❌ Image generation: HTTP {response.status_code}")
            print(f"   Response: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Image generation: {e}")
        return False

def main():
    """Main test function"""
    print("🚀 DreamBees API Setup Test")
    print("=" * 50)
    
    # Test results
    results = {}
    
    # Test GPU
    results['gpu'] = test_gpu()
    
    # Test network
    results['network'] = test_network()
    
    # Test API endpoints
    results['api'] = test_api_endpoints()
    
    # Test image generation (optional)
    print("\n🎨 Testing image generation (this may take a while)...")
    results['generation'] = test_image_generation()
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 TEST RESULTS SUMMARY")
    print("=" * 50)
    
    for test, result in results.items():
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test.upper()}: {status}")
    
    total_tests = len(results)
    passed_tests = sum(1 for r in results.values() if r)
    
    print(f"\nTests passed: {passed_tests}/{total_tests}")
    print(f"Success rate: {passed_tests/total_tests*100:.1f}%")
    
    if passed_tests == total_tests:
        print("\n🎉 ALL TESTS PASSED!")
        print("Your DreamBees API is ready for public access!")
        print("\n🌐 Access URLs:")
        print("   Local: http://localhost:8000")
        print("   Network: http://192.168.1.138:8000")
        print("   Public: http://YOUR_PUBLIC_IP:8000 (after port forwarding)")
    else:
        print("\n⚠️  Some tests failed. Check the errors above.")
    
    return passed_tests == total_tests

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
