#!/usr/bin/env python3
"""
Simple test script for DreamBees API
"""

import requests
import json

def test_api():
    """Test the API endpoints"""
    base_url = "http://localhost:8000/api/v1"
    
    print("🧪 Testing DreamBees API")
    print("=" * 40)
    
    # Test health check
    try:
        response = requests.get(f"{base_url}/health/")
        if response.status_code == 200:
            print("✅ Health check passed")
        else:
            print(f"❌ Health check failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Health check error: {e}")
    
    # Test system status
    try:
        response = requests.get(f"{base_url}/status/")
        if response.status_code == 200:
            data = response.json()
            print("✅ System status retrieved")
            print(f"   Model loaded: {data.get('model_loaded', 'Unknown')}")
            print(f"   Device: {data.get('device', 'Unknown')}")
        else:
            print(f"❌ System status failed: {response.status_code}")
    except Exception as e:
        print(f"❌ System status error: {e}")
    
    # Test image generation (if model is loaded)
    try:
        status_response = requests.get(f"{base_url}/status/")
        if status_response.status_code == 200:
            status_data = status_response.json()
            if status_data.get('model_loaded', False):
                print("\n🎨 Testing image generation...")
                generation_data = {
                    "prompt": "a beautiful landscape with mountains and a lake",
                    "negative_prompt": "blurry, low quality",
                    "width": 512,
                    "height": 512,
                    "guidance_scale": 7.5,
                    "num_inference_steps": 10,  # Reduced for faster testing
                    "seed": 42
                }
                
                response = requests.post(
                    f"{base_url}/generate/",
                    json=generation_data,
                    timeout=120  # 2 minute timeout
                )
                
                if response.status_code == 201:
                    data = response.json()
                    print("✅ Image generation successful")
                    print(f"   Request ID: {data.get('id', 'Unknown')}")
                    print(f"   Generation time: {data.get('generation_time', 'Unknown')}s")
                    if data.get('image_url'):
                        print(f"   Image URL: {data['image_url']}")
                else:
                    print(f"❌ Image generation failed: {response.status_code}")
                    try:
                        error_data = response.json()
                        print(f"   Error: {error_data.get('error', 'Unknown error')}")
                    except:
                        print(f"   Response: {response.text}")
            else:
                print("⚠️  Model not loaded, skipping image generation test")
    except requests.exceptions.Timeout:
        print("⏰ Image generation timed out (this is normal for first generation)")
    except Exception as e:
        print(f"❌ Image generation error: {e}")
    
    print("\n" + "=" * 40)
    print("🎯 API test complete!")

if __name__ == "__main__":
    test_api()
