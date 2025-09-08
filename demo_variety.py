#!/usr/bin/env python3
"""
Demo Variety Test - Shows different types of image generation
"""

import requests
import json
import time

def generate_and_show(test_name, prompt, **kwargs):
    """Generate an image and show the result"""
    base_url = "https://api.dreambeesart.com/api/v1"
    
    payload = {
        "prompt": prompt,
        "width": kwargs.get("width", 512),
        "height": kwargs.get("height", 512),
        "num_inference_steps": kwargs.get("steps", 15),
        "guidance_scale": kwargs.get("guidance_scale", 7.5),
        "negative_prompt": kwargs.get("negative_prompt", "blurry, low quality, distorted"),
        "scheduler_type": kwargs.get("scheduler", "euler_a"),
        "quality_mode": kwargs.get("quality_mode", "balanced")
    }
    
    print(f"\n🎨 {test_name}")
    print(f"   Prompt: {prompt}")
    print(f"   Size: {payload['width']}x{payload['height']}")
    print(f"   Steps: {payload['num_inference_steps']}")
    print("   Generating...")
    
    try:
        start_time = time.time()
        response = requests.post(
            f"{base_url}/generate/",
            json=payload,
            timeout=90
        )
        generation_time = time.time() - start_time
        
        if response.status_code == 201:
            result = response.json()
            print(f"   ✅ Success! Generated in {generation_time:.2f}s")
            print(f"   📷 Image URL: {result.get('image_url', 'N/A')}")
            return True
        else:
            print(f"   ❌ Failed: HTTP {response.status_code}")
            print(f"   Error: {response.text[:100]}")
            return False
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False

def main():
    print("🚀 DreamBees API - Image Generation Variety Demo")
    print("=" * 60)
    
    # Test health first
    try:
        response = requests.get("https://api.dreambeesart.com/api/v1/health/", timeout=10)
        if response.status_code == 200:
            print("✅ API is healthy and ready!")
        else:
            print("❌ API health check failed")
            return
    except Exception as e:
        print(f"❌ Cannot connect to API: {e}")
        return
    
    # Demo different types of images
    demos = [
        {
            "name": "Portrait Photography",
            "prompt": "Professional headshot portrait of a person, high quality, detailed",
            "width": 512,
            "height": 512,
            "steps": 12
        },
        {
            "name": "Landscape Art",
            "prompt": "Beautiful mountain landscape with a lake and forest, golden hour lighting",
            "width": 512,
            "height": 512,
            "steps": 12
        },
        {
            "name": "Abstract Digital Art",
            "prompt": "Abstract digital art with vibrant colors and geometric shapes",
            "width": 512,
            "height": 512,
            "steps": 12
        },
        {
            "name": "Architecture Photography",
            "prompt": "Modern futuristic building with glass and steel, architectural photography",
            "width": 512,
            "height": 512,
            "steps": 12
        },
        {
            "name": "Wide Format Landscape",
            "prompt": "A serene landscape with mountains and a peaceful lake",
            "width": 1024,
            "height": 512,
            "steps": 10
        },
        {
            "name": "Small Square Art",
            "prompt": "A simple geometric pattern, minimalist design",
            "width": 256,
            "height": 256,
            "steps": 8
        }
    ]
    
    successful = 0
    total = len(demos)
    
    for demo in demos:
        if generate_and_show(
            demo["name"],
            demo["prompt"],
            width=demo["width"],
            height=demo["height"],
            steps=demo["steps"]
        ):
            successful += 1
        
        # Small delay between generations
        time.sleep(2)
    
    print(f"\n" + "=" * 60)
    print(f"📊 Demo Results: {successful}/{total} images generated successfully")
    print(f"📊 Success Rate: {(successful/total)*100:.1f}%")
    print("=" * 60)

if __name__ == "__main__":
    main()
