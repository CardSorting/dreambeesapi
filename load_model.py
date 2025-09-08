#!/usr/bin/env python3
"""
Script to load the AI model for image generation
"""

import requests
import json
import time

def load_model():
    """Load the AI model using the API endpoint"""
    
    # API endpoint for loading the model
    url = "https://api.dreambeesart.com/api/v1/model/load/"
    
    # Configuration for the model (optimized for GTX 1060 3GB)
    config = {
        "max_vram_mb": 2500,  # Conservative for 3GB GPU
        "quality_preservation_mode": "balanced",
        "scheduler_type": "euler_a",
        "num_inference_steps": 20,
        "enable_cpu_offload": True,
        "enable_sequential_processing": True,
        "enable_memory_efficient_attention": True,
        "enable_gradient_checkpointing": True,
        "enable_smart_caching": True,
        "enable_emergency_mode": False
    }
    
    payload = {
        "config": config
    }
    
    headers = {
        "Content-Type": "application/json",
        "User-Agent": "DreamBees-Model-Loader/1.0"
    }
    
    print("🤖 Loading AI Model...")
    print(f"🎯 Target: {url}")
    print(f"⚙️  Configuration: {json.dumps(config, indent=2)}")
    print("-" * 60)
    
    try:
        # Send the request
        start_time = time.time()
        response = requests.post(url, json=payload, headers=headers, timeout=300)  # 5 minute timeout
        end_time = time.time()
        
        print(f"⏱️  Request completed in {end_time - start_time:.2f} seconds")
        print(f"📊 Status Code: {response.status_code}")
        
        if response.status_code == 200:
            print("✅ SUCCESS! Model loaded successfully")
            try:
                response_data = response.json()
                print(f"📄 Response: {json.dumps(response_data, indent=2)}")
            except json.JSONDecodeError:
                print(f"📄 Response Text: {response.text}")
            return True
        else:
            print(f"❌ ERROR: Failed to load model (status {response.status_code})")
            print(f"📄 Error Response: {response.text}")
            return False
            
    except requests.exceptions.Timeout:
        print("⏰ ERROR: Request timed out (5 minutes)")
        return False
    except requests.exceptions.ConnectionError as e:
        print(f"🔌 ERROR: Connection failed - {e}")
        return False
    except requests.exceptions.RequestException as e:
        print(f"🚫 ERROR: Request failed - {e}")
        return False
    except Exception as e:
        print(f"💥 ERROR: Unexpected error - {e}")
        return False

def check_model_status():
    """Check if the model is loaded"""
    
    url = "https://api.dreambeesart.com/api/v1/status/"
    
    print("🔍 Checking model status...")
    
    try:
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            try:
                status_data = response.json()
                model_loaded = status_data.get('model_loaded', False)
                
                if model_loaded:
                    print("✅ Model is loaded and ready!")
                    print(f"📊 Status: {json.dumps(status_data, indent=2)}")
                    return True
                else:
                    print("❌ Model is not loaded")
                    print(f"📊 Status: {json.dumps(status_data, indent=2)}")
                    return False
            except json.JSONDecodeError:
                print(f"📄 Status Response: {response.text}")
                return False
        else:
            print(f"❌ Status check failed: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"💥 Status check error: {e}")
        return False

if __name__ == "__main__":
    print("🚀 DreamBees AI Model Loader")
    print("=" * 60)
    
    # First check current status
    print("\n1️⃣ Checking current model status...")
    model_loaded = check_model_status()
    
    if not model_loaded:
        print("\n2️⃣ Loading the AI model...")
        success = load_model()
        
        if success:
            print("\n3️⃣ Verifying model is loaded...")
            time.sleep(2)  # Give it a moment
            check_model_status()
        else:
            print("\n❌ Model loading failed")
    else:
        print("\n✅ Model is already loaded and ready!")
    
    print("\n🏁 Model loading process completed!")
