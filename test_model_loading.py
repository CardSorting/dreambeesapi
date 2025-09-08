#!/usr/bin/env python3
"""
Test script to diagnose model loading issues
"""

import requests
import json

def test_model_loading():
    """Test model loading with detailed error reporting"""
    
    url = "https://api.dreambeesart.com/api/v1/model/load/"
    
    # Simple configuration
    config = {
        "max_vram_mb": 2500,
        "quality_preservation_mode": "balanced",
        "scheduler_type": "euler_a",
        "num_inference_steps": 20,
        "enable_cpu_offload": True,
        "enable_sequential_processing": True,
        "enable_memory_efficient_attention": True
    }
    
    payload = {"config": config}
    headers = {"Content-Type": "application/json"}
    
    print("🤖 Testing Model Loading...")
    print(f"🎯 URL: {url}")
    print(f"⚙️  Config: {json.dumps(config, indent=2)}")
    print("-" * 50)
    
    try:
        # Try with a shorter timeout first
        response = requests.post(url, json=payload, headers=headers, timeout=30)
        
        print(f"📊 Status: {response.status_code}")
        print(f"📄 Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ Model loaded successfully!")
            return True
        else:
            print(f"❌ Model loading failed: {response.status_code}")
            return False
            
    except requests.exceptions.Timeout:
        print("⏰ Request timed out after 30 seconds")
        return False
    except Exception as e:
        print(f"💥 Error: {e}")
        return False

def test_image_generation():
    """Test image generation after model loading"""
    
    url = "https://api.dreambeesart.com/api/v1/generate/"
    
    payload = {
        "prompt": "A simple test image",
        "width": 256,
        "height": 256,
        "num_inference_steps": 10,
        "guidance_scale": 7.5
    }
    
    headers = {"Content-Type": "application/json"}
    
    print("\n🎨 Testing Image Generation...")
    print(f"🎯 URL: {url}")
    print(f"📝 Prompt: {payload['prompt']}")
    print("-" * 50)
    
    try:
        response = requests.post(url, json=payload, headers=headers, timeout=60)
        
        print(f"📊 Status: {response.status_code}")
        print(f"📄 Response: {response.text[:500]}...")  # First 500 chars
        
        if response.status_code == 201:
            print("✅ Image generated successfully!")
            return True
        else:
            print(f"❌ Image generation failed: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"💥 Error: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Model Loading & Image Generation Test")
    print("=" * 60)
    
    # Test model loading
    model_loaded = test_model_loading()
    
    if model_loaded:
        # Test image generation
        test_image_generation()
    else:
        print("\n❌ Skipping image generation test due to model loading failure")
    
    print("\n🏁 Test completed!")
