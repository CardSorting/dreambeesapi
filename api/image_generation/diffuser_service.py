"""
Simplified diffuser service that integrates with the final_working_diffuser.py script
"""

import os
import sys
import logging
import threading
import time
from pathlib import Path
from typing import Optional, Dict, Any, List
from PIL import Image
import torch

# Add the parent directory to the path to import the diffuser
parent_dir = Path(__file__).parent.parent.parent
sys.path.append(str(parent_dir / 'dreambees-diffuser' / 'src'))

from django.conf import settings

logger = logging.getLogger(__name__)

# Import the diffuser classes
try:
    from final_working_diffuser import FinalUltraDiffuser, FinalOptimizationConfig
except ImportError as e:
    logger.error(f"Failed to import final_working_diffuser: {e}")
    FinalUltraDiffuser = None
    FinalOptimizationConfig = None

class DiffuserService:
    """Service class for managing the diffuser model and generation requests"""
    
    _instance = None
    _lock = threading.Lock()
    
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        
        self.diffuser = None
        self.model_loaded = False
        self.model_path = None
        self.device = "cpu"
        self.memory_usage = {}
        self.active_requests = 0
        self.start_time = time.time()
        
        # Load model configuration
        self._load_model_configuration()
        
        self._initialized = True
        logger.info("DiffuserService initialized")
    
    def _load_model_configuration(self):
        """Load model configuration from settings"""
        self.model_path = getattr(settings, 'MODEL_PATH', '../GALGen_pruned.safetensors')
        
        # Convert relative path to absolute path
        if not os.path.isabs(self.model_path):
            # If it starts with ../, go up one level from BASE_DIR
            if self.model_path.startswith('../'):
                self.model_path = os.path.join(settings.BASE_DIR.parent, self.model_path[3:])
            else:
                self.model_path = os.path.join(settings.BASE_DIR, self.model_path)
        
        logger.info(f"Model path configured: {self.model_path}")
    
    def load_model(self, config_dict: Optional[Dict[str, Any]] = None) -> bool:
        """Load the diffuser model"""
        if self.model_loaded and self.diffuser is not None:
            logger.info("Model already loaded")
            return True
        
        if FinalUltraDiffuser is None or FinalOptimizationConfig is None:
            logger.error("FinalUltraDiffuser classes not available")
            return False
        
        try:
            # Create configuration
            if config_dict:
                config = FinalOptimizationConfig(**config_dict)
            else:
                config = FinalOptimizationConfig(
                    max_vram_mb=getattr(settings, 'MAX_VRAM_MB', 1000),
                    quality_preservation_mode=getattr(settings, 'DEFAULT_QUALITY_MODE', 'balanced'),
                    scheduler_type=getattr(settings, 'DEFAULT_SCHEDULER', 'euler_a'),
                    num_inference_steps=getattr(settings, 'DEFAULT_STEPS', 20),
                    enable_cpu_offload=True,
                    enable_sequential_processing=True,
                    enable_memory_efficient_attention=True,
                    enable_gradient_checkpointing=True,
                    enable_smart_caching=True,
                )
            
            # Initialize diffuser
            self.diffuser = FinalUltraDiffuser(
                model_path=self.model_path,
                config=config
            )
            
            # Load the model
            self.diffuser.load_model()
            
            self.model_loaded = True
            self.device = self.diffuser.device
            
            logger.info(f"Model loaded successfully on device: {self.device}")
            return True
            
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            self.model_loaded = False
            return False
    
    def unload_model(self):
        """Unload the diffuser model to free memory"""
        if self.diffuser is not None:
            try:
                self.diffuser.cleanup()
                self.diffuser = None
                self.model_loaded = False
                logger.info("Model unloaded successfully")
            except Exception as e:
                logger.error(f"Error unloading model: {e}")
    
    def generate_image(self, 
                      prompt: str,
                      negative_prompt: str = "",
                      width: int = 512,
                      height: int = 512,
                      guidance_scale: float = 7.5,
                      num_inference_steps: int = 20,
                      seed: Optional[int] = None,
                      scheduler_type: str = "euler_a",
                      quality_mode: str = "balanced",
                      enable_emergency_mode: bool = False) -> Dict[str, Any]:
        """Generate a single image"""
        
        if not self.model_loaded or self.diffuser is None:
            raise RuntimeError("Model not loaded. Please load the model first.")
        
        self.active_requests += 1
        
        try:
            # Update diffuser configuration if needed
            if (self.diffuser.config.scheduler_type != scheduler_type or 
                self.diffuser.config.quality_preservation_mode != quality_mode or
                self.diffuser.config.num_inference_steps != num_inference_steps or
                self.diffuser.config.enable_emergency_mode != enable_emergency_mode):
                
                self.diffuser.config.scheduler_type = scheduler_type
                self.diffuser.config.quality_preservation_mode = quality_mode
                self.diffuser.config.num_inference_steps = num_inference_steps
                self.diffuser.config.enable_emergency_mode = enable_emergency_mode
                
                # Re-setup scheduler if needed
                self.diffuser._setup_scheduler()
            
            # Generate image
            start_time = time.time()
            
            image = self.diffuser.generate_image(
                prompt=prompt,
                negative_prompt=negative_prompt,
                width=width,
                height=height,
                guidance_scale=guidance_scale,
                seed=seed
            )
            
            generation_time = time.time() - start_time
            
            # Get memory stats
            memory_stats = self.diffuser.get_memory_stats()
            
            result = {
                'image': image,
                'generation_time': generation_time,
                'memory_usage': memory_stats.get('peak_memory', 0),
                'actual_seed': seed,
                'actual_steps': num_inference_steps,
                'device': self.device,
                'memory_stats': memory_stats
            }
            
            logger.info(f"Image generated successfully in {generation_time:.2f}s")
            return result
            
        except Exception as e:
            logger.error(f"Error generating image: {e}")
            raise e
        finally:
            self.active_requests -= 1
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get current system status"""
        memory_stats = {}
        if self.diffuser is not None:
            memory_stats = self.diffuser.get_memory_stats()
        
        return {
            'model_loaded': self.model_loaded,
            'model_path': self.model_path,
            'device': self.device,
            'memory_usage': memory_stats.get('memory_usage', {}),
            'active_requests': self.active_requests,
            'system_uptime': time.time() - self.start_time,
            'memory_stats': memory_stats
        }

# Global service instance
diffuser_service = DiffuserService()
