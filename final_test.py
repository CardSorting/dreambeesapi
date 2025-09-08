#!/usr/bin/env python3
"""
Final comprehensive test for the DreamBees API
"""

import requests
import json
import time
import sys

def test_complete_workflow():
    """Test the complete workflow: health -> model loading -> image generation"""
    
    base_url = "https://api.dreambeesart.com/api/v1"
    
    print("🚀 DreamBees API - Complete Workflow Test")
    print("=" * 60)
    
    # Step 1: Health Check
    print("\n1️⃣ Testing Health Check...")
    try:
        response = requests.get(f"{base_url}/health/", timeout=10)
        if response.status_code == 200:
            print("✅ Health check passed")
            health_data = response.json()
            print(f"   Status: {health_data.get('status', 'unknown')}")
            print(f"   Version: {health_data.get('version', 'unknown')}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False
    
    # Step 2: Model Loading
    print("\n2️⃣ Loading AI Model...")
    model_config = {
        "max_vram_mb": 2500,
        "quality_preservation_mode": "balanced",
        "scheduler_type": "euler_a",
        "num_inference_steps": 20,
        "enable_cpu_offload": True,
        "enable_sequential_processing": True,
        "enable_memory_efficient_attention": True
    }
    
    try:
        response = requests.post(
            f"{base_url}/model/load/",
            json={"config": model_config},
            headers={"Content-Type": "application/json"},
            timeout=120
        )
        
        if response.status_code == 200:
            print("✅ Model loaded successfully")
            print(f"   Response: {response.text}")
        else:
            print(f"❌ Model loading failed: {response.status_code}")
            print(f"   Error: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Model loading error: {e}")
        return False
    
    # Step 3: Image Generation
    print("\n3️⃣ Testing Image Generation...")
    generation_request = {
        "prompt": "A beautiful sunset over mountains with a lake in the foreground, photorealistic, high quality",
        "negative_prompt": "blurry, low quality, distorted, ugly, bad anatomy",
        "width": 512,
        "height": 512,
        "guidance_scale": 7.5,
        "num_inference_steps": 20,
        "scheduler_type": "euler_a",
        "quality_mode": "balanced"
    }
    
    try:
        print(f"   Prompt: {generation_request['prompt']}")
        print(f"   Size: {generation_request['width']}x{generation_request['height']}")
        print(f"   Steps: {generation_request['num_inference_steps']}")
        
        response = requests.post(
            f"{base_url}/generate/",
            json=generation_request,
            headers={"Content-Type": "application/json"},
            timeout=180  # 3 minutes for image generation
        )
        
        if response.status_code == 201:
            print("✅ Image generated successfully!")
            try:
                result = response.json()
                print(f"   Generation time: {result.get('generation_time', 'unknown')}s")
                print(f"   Image URL: {result.get('image_url', 'unknown')}")
                print(f"   Request ID: {result.get('request_id', 'unknown')}")
            except:
                print(f"   Response: {response.text[:200]}...")
            return True
        else:
            print(f"❌ Image generation failed: {response.status_code}")
            print(f"   Error: {response.text}")
            return False
    except Exception as e:
        print(f"❌ Image generation error: {e}")
        return False

if __name__ == "__main__":
    success = test_complete_workflow()
    
    print("\n" + "=" * 60)
    if success:
        print("🎉 SUCCESS! All tests passed!")
        print("✅ ALLOWED_HOSTS issue is fixed")
        print("✅ AI model is loaded and working")
        print("✅ Image generation is working")
        print("✅ Subdomain api.dreambeesart.com is fully functional")
    else:
        print("❌ Some tests failed. Check the output above for details.")
    
    print("=" * 60)
