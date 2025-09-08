#!/usr/bin/env python3
"""
Quality-first usage example for DreamBees Ultra Diffuser
This example prioritizes image quality over memory optimization
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from final_working_diffuser import FinalUltraDiffuser, FinalOptimizationConfig

def main():
    """Quality-first example"""
    
    # Create quality-first configuration
    config = FinalOptimizationConfig(
        max_vram_mb=2000,  # Higher VRAM limit for quality
        quality_preservation_mode="conservative",  # Most conservative quality mode
        scheduler_type="euler_a",
        num_inference_steps=30,  # More steps for better quality
        enable_advanced_quantization=False,  # Disable quantization for quality
        enable_smart_caching=True,
        enable_cpu_offload=True,
        enable_gradient_checkpointing=True,
        enable_memory_efficient_attention=True
    )
    
    # Initialize diffuser
    diffuser = FinalUltraDiffuser(
        model_path="GALGen_pruned.safetensors",
        config=config
    )
    
    try:
        # Load model
        diffuser.load_model()
        
        # Generate high-quality image
        image = diffuser.generate_image(
            prompt="masterpiece, photorealistic portrait of a person, detailed face, professional photography, high resolution, 8k",
            negative_prompt="blurry, low quality, distorted, ugly, bad anatomy, deformed, amateur, poorly drawn, sketchy, unfinished, low resolution, jpeg artifacts, compression artifacts, noise",
            width=512,
            height=512,
            guidance_scale=8.0,  # Higher guidance for better prompt following
            seed=123
        )
        
        # Save image
        image.save("quality_first_output.png")
        print("✅ High-quality image saved as quality_first_output.png")
        
        # Print detailed stats
        stats = diffuser.get_memory_stats()
        print(f"\n📊 Quality-First Generation Stats:")
        print(f"   Peak memory: {stats['peak_memory']:.1f}MB")
        print(f"   Device: {stats['device']}")
        print(f"   Quality mode: {stats['config']['quality_mode']}")
        print(f"   Steps: {stats['config']['steps']}")
        print(f"   Mixed precision: {stats['config']['mixed_precision']}")
        
        # Show optimization status
        speed_opts = stats['speed_optimizations']
        print(f"\n🚀 Optimization Status:")
        print(f"   Model quantization: {'❌' if not speed_opts['model_quantized'] else '✅'} (disabled for quality)")
        print(f"   Smart caching: {'✅' if speed_opts['smart_caching_enabled'] else '❌'}")
        print(f"   CPU offloading: {'✅' if speed_opts['cpu_offload_enabled'] else '❌'}")
        print(f"   Gradient checkpointing: {'✅' if speed_opts['gradient_checkpointing_enabled'] else '❌'}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
    finally:
        # Cleanup
        diffuser.cleanup()

if __name__ == "__main__":
    main()
