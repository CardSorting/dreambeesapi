#!/usr/bin/env python3
"""
Simple script to load the AI model directly
"""

import os
import sys
import django

# Add the api directory to the path
sys.path.append('api')

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dreambees_api.settings')
django.setup()

from image_generation.diffuser_service import diffuser_service

def load_model():
    """Load the AI model"""
    print("🤖 Loading AI Model...")
    print(f"📁 Model path: {diffuser_service.model_path}")
    print(f"📊 Model exists: {os.path.exists(diffuser_service.model_path)}")
    
    try:
        result = diffuser_service.load_model()
        if result:
            print("✅ Model loaded successfully!")
            print(f"🎯 Device: {diffuser_service.device}")
            print(f"📊 Model loaded: {diffuser_service.model_loaded}")
            return True
        else:
            print("❌ Failed to load model")
            return False
    except Exception as e:
        print(f"💥 Error loading model: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Simple Model Loader")
    print("=" * 40)
    
    success = load_model()
    
    if success:
        print("\n🎉 Model is ready for image generation!")
    else:
        print("\n❌ Model loading failed")
