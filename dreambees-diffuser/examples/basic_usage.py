#!/usr/bin/env python3
"""
Basic usage example for DreamBees Ultra Diffuser
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from final_working_diffuser import FinalUltraDiffuser, FinalOptimizationConfig

def main():
    """Basic usage example"""
    
    # Create configuration
    config = FinalOptimizationConfig(
        max_vram_mb=1000,
        quality_preservation_mode="balanced",
        scheduler_type="euler_a",
        num_inference_steps=20,
        enable_advanced_quantization=False,  # Disable for quality
        enable_smart_caching=True,
        enable_cpu_offload=True
    )
    
    # Initialize diffuser
    diffuser = FinalUltraDiffuser(
        model_path="GALGen_pruned.safetensors",
        config=config
    )
    
    try:
        # Load model
        diffuser.load_model()
        
        # Generate image
        image = diffuser.generate_image(
            prompt="a beautiful landscape with mountains and a lake, sunset, photorealistic",
            negative_prompt="blurry, low quality, distorted, ugly",
            width=512,
            height=512,
            guidance_scale=7.5,
            seed=42
        )
        
        # Save image
        image.save("example_output.png")
        print("✅ Image saved as example_output.png")
        
        # Print stats
        stats = diffuser.get_memory_stats()
        print(f"\n📊 Generation Stats:")
        print(f"   Peak memory: {stats['peak_memory']:.1f}MB")
        print(f"   Device: {stats['device']}")
        print(f"   Quality mode: {stats['config']['quality_mode']}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        # Cleanup
        diffuser.cleanup()

if __name__ == "__main__":
    main()
