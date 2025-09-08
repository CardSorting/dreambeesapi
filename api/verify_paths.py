#!/usr/bin/env python3
"""
Verify that the model paths are correctly configured
"""

import os
import sys
from pathlib import Path

def verify_paths():
    """Verify that all required paths exist"""
    print("🔍 Verifying DreamBees API Paths")
    print("=" * 50)
    
    # Get the base directory
    base_dir = Path(__file__).parent
    print(f"📁 API Directory: {base_dir}")
    
    # Check model path
    model_path = base_dir.parent / "models" / "GALGen_pruned.safetensors"
    print(f"🤖 Model Path: {model_path}")
    if model_path.exists():
        print("✅ Model file found")
        print(f"   Size: {model_path.stat().st_size / (1024*1024):.1f} MB")
    else:
        print("❌ Model file not found")
    
    # Check diffuser script path
    script_path = base_dir.parent / "dreambees-diffuser" / "src" / "final_working_diffuser.py"
    print(f"🐍 Diffuser Script: {script_path}")
    if script_path.exists():
        print("✅ Diffuser script found")
    else:
        print("❌ Diffuser script not found")
    
    # Check other important files
    print(f"\n📋 Other Important Files:")
    
    files_to_check = [
        'manage.py',
        'requirements.txt',
        'dreambees_api/settings.py',
        'image_generation/models.py',
        'image_generation/views.py',
        'image_generation/diffuser_service.py'
    ]
    
    for file_path in files_to_check:
        full_path = base_dir / file_path
        if full_path.exists():
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path}")
    
    # Check directories
    print(f"\n📁 Important Directories:")
    
    dirs_to_check = [
        'dreambees_api',
        'image_generation',
        'media',
        'logs',
        'staticfiles'
    ]
    
    for dir_path in dirs_to_check:
        full_path = base_dir / dir_path
        if full_path.exists() and full_path.is_dir():
            print(f"✅ {dir_path}/")
        else:
            print(f"❌ {dir_path}/")
    
    print("\n" + "=" * 50)
    print("🎯 Path verification complete!")
    
    # Summary
    model_exists = model_path.exists()
    script_exists = script_path.exists()
    
    if model_exists and script_exists:
        print("🎉 All critical files found! The API should work correctly.")
        return True
    else:
        print("⚠️  Some critical files are missing. Please check the paths.")
        return False

if __name__ == "__main__":
    success = verify_paths()
    sys.exit(0 if success else 1)
