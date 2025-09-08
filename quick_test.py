#!/usr/bin/env python3
"""
Quick test for DreamBees API
"""

import requests
import json

def test_api():
    base_url = "https://api.dreambeesart.com/api/v1"
    
    print("🚀 DreamBees API - Quick Test")
    print("=" * 40)
    
    # Test 1: Health Check
    print("\n1️⃣ Health Check...")
    try:
        response = requests.get(f"{base_url}/health/", timeout=10)
        if response.status_code == 200:
            print("✅ Health check passed")
            print(f"   Status: {response.json()}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False
    
    # Test 2: Simple Image Generation
    print("\n2️⃣ Image Generation...")
    try:
        payload = {
            "prompt": "A simple test image",
            "width": 256,
            "height": 256,
            "num_inference_steps": 10,
            "guidance_scale": 7.5
        }
        
        print(f"   Prompt: {payload['prompt']}")
        print(f"   Size: {payload['width']}x{payload['height']}")
        
        response = requests.post(
            f"{base_url}/generate/",
            json=payload,
            timeout=60
        )
        
        if response.status_code == 201:
            print("✅ Image generated successfully!")
            result = response.json()
            print(f"   Generation time: {result.get('generation_time', 'unknown')}s")
            print(f"   Image URL: {result.get('image_url', 'unknown')}")
            return True
        else:
            print(f"❌ Image generation failed: {response.status_code}")
            print(f"   Error: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Image generation error: {e}")
        return False

if __name__ == "__main__":
    success = test_api()
    
    print("\n" + "=" * 40)
    if success:
        print("🎉 SUCCESS! API is working!")
    else:
        print("❌ Some tests failed.")
    print("=" * 40)