#!/usr/bin/env python3
"""
Emergency mode usage example for DreamBees Ultra Diffuser
This example shows how to use the diffuser with very limited VRAM
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from final_working_diffuser import FinalUltraDiffuser, FinalOptimizationConfig

def main():
    """Emergency mode example for low VRAM systems"""
    
    # Create emergency configuration for low VRAM
    config = FinalOptimizationConfig(
        max_vram_mb=500,  # Very low VRAM limit
        quality_preservation_mode="aggressive",  # Aggressive memory optimization
        scheduler_type="ddim",  # Faster scheduler
        num_inference_steps=10,  # Fewer steps for speed
        enable_emergency_mode=True,
        enable_advanced_quantization=True,  # Enable quantization for memory savings
        enable_smart_caching=True,
        enable_cpu_offload=True,
        enable_sequential_processing=True,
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
        
        # Generate image with emergency optimizations
        image = diffuser.generate_image(
            prompt="simple landscape, mountains, lake, peaceful",
            negative_prompt="complex, detailed, high resolution, 8k, masterpiece",
            width=512,
            height=512,
            guidance_scale=6.0,  # Lower guidance for faster generation
            seed=456
        )
        
        # Save image
        image.save("emergency_mode_output.png")
        print("✅ Emergency mode image saved as emergency_mode_output.png")
        
        # Print emergency stats
        stats = diffuser.get_memory_stats()
        print(f"\n📊 Emergency Mode Generation Stats:")
        print(f"   Peak memory: {stats['peak_memory']:.1f}MB")
        print(f"   Memory efficiency: {stats['memory_usage']['usage_ratio']:.2f}")
        print(f"   Device: {stats['device']}")
        print(f"   Quality mode: {stats['config']['quality_mode']}")
        print(f"   Steps: {stats['config']['steps']}")
        print(f"   Max VRAM: {stats['config']['max_vram_mb']}MB")
        
        # Show emergency optimizations
        speed_opts = stats['speed_optimizations']
        print(f"\n🚨 Emergency Optimizations:")
        print(f"   Model quantization: {'✅' if speed_opts['model_quantized'] else '❌'}")
        print(f"   CPU offloading: {'✅' if speed_opts['cpu_offload_enabled'] else '❌'}")
        print(f"   Sequential processing: {'✅' if speed_opts['sequential_processing_enabled'] else '❌'}")
        print(f"   Gradient checkpointing: {'✅' if speed_opts['gradient_checkpointing_enabled'] else '❌'}")
        print(f"   Memory efficient attention: {'✅' if speed_opts['memory_efficient_attention_enabled'] else '❌'}")
        
        # Show cache stats if available
        if 'cache_stats' in stats:
            cache_stats = stats['cache_stats']
            print(f"\n💾 Cache Performance:")
            print(f"   Hit rate: {cache_stats['hit_rate']:.2%}")
            print(f"   Cache size: {cache_stats['cache_size']}/{cache_stats['max_cache_size']}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Try reducing max_vram_mb further or using a smaller model")
    finally:
        # Cleanup
        diffuser.cleanup()

if __name__ == "__main__":
    main()
