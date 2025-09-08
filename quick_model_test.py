#!/usr/bin/env python3
"""
Quick test to load the model after server restart
"""

import requests
import json
import time

def test_model_loading():
    """Quick test of model loading"""
    
    # Wait a moment for server to start
    print("⏳ Waiting for server to start...")
    time.sleep(5)
    
    # Test health first
    health_url = "https://api.dreambeesart.com/api/v1/health/"
    try:
        health_response = requests.get(health_url, timeout=10)
        if health_response.status_code == 200:
            print("✅ Server is running and healthy")
        else:
            print(f"❌ Health check failed: {health_response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False
    
    # Test model loading
    load_url = "https://api.dreambeesart.com/api/v1/model/load/"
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
    
    print("🤖 Loading model...")
    try:
        response = requests.post(load_url, json=payload, headers=headers, timeout=120)
        print(f"📊 Status: {response.status_code}")
        print(f"📄 Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ Model loaded successfully!")
            return True
        else:
            print(f"❌ Model loading failed: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"💥 Error: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Quick Model Loading Test")
    print("=" * 40)
    
    success = test_model_loading()
    
    if success:
        print("\n🎉 Model is ready!")
    else:
        print("\n❌ Model loading failed")
