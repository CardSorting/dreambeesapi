"""
Serializers for image generation API
"""

from rest_framework import serializers
from .models import GenerationRequest, GeneratedImage


class GenerationRequestSerializer(serializers.ModelSerializer):
    """Serializer for image generation requests"""
    
    class Meta:
        model = GenerationRequest
        fields = [
            'id', 'prompt', 'negative_prompt', 'width', 'height',
            'guidance_scale', 'num_inference_steps', 'seed',
            'scheduler_type', 'quality_mode', 'enable_emergency_mode',
            'status', 'created_at', 'generation_time', 'memory_usage',
            'error_message'
        ]
        read_only_fields = [
            'id', 'status', 'created_at', 'generation_time', 
            'memory_usage', 'error_message'
        ]


class GeneratedImageSerializer(serializers.ModelSerializer):
    """Serializer for generated images"""
    
    class Meta:
        model = GeneratedImage
        fields = [
            'id', 'generation_request', 'image', 'file_size',
            'image_format', 'actual_seed', 'actual_steps', 'created_at'
        ]
        read_only_fields = [
            'id', 'file_size', 'image_format', 'actual_seed',
            'actual_steps', 'created_at'
        ]


class ImageGenerationRequestSerializer(serializers.Serializer):
    """Serializer for image generation request payload"""
    
    prompt = serializers.CharField(
        max_length=500,
        help_text="The text prompt describing the image to generate"
    )
    negative_prompt = serializers.CharField(
        max_length=500,
        required=False,
        default="",
        help_text="Text describing what should not be in the image"
    )
    width = serializers.IntegerField(
        min_value=256,
        max_value=1024,
        default=512,
        help_text="Width of the generated image in pixels"
    )
    height = serializers.IntegerField(
        min_value=256,
        max_value=1024,
        default=512,
        help_text="Height of the generated image in pixels"
    )
    guidance_scale = serializers.FloatField(
        min_value=1.0,
        max_value=20.0,
        default=7.5,
        help_text="How closely to follow the prompt (higher = more adherence)"
    )
    num_inference_steps = serializers.IntegerField(
        min_value=1,
        max_value=100,
        default=20,
        help_text="Number of denoising steps (higher = better quality, slower)"
    )
    seed = serializers.IntegerField(
        required=False,
        allow_null=True,
        help_text="Random seed for reproducible results (optional)"
    )
    scheduler_type = serializers.ChoiceField(
        choices=[
            ('euler_a', 'Euler Ancestral'),
            ('ddim', 'DDIM'),
            ('dpm_2', 'DPM++ 2M'),
            ('dpm_2_k', 'DPM++ 2M Karras'),
        ],
        default='euler_a',
        help_text="Scheduler algorithm for image generation"
    )
    quality_mode = serializers.ChoiceField(
        choices=[
            ('fast', 'Fast'),
            ('balanced', 'Balanced'),
            ('quality', 'Quality'),
        ],
        default='balanced',
        help_text="Quality vs speed tradeoff"
    )
    enable_emergency_mode = serializers.BooleanField(
        default=False,
        help_text="Enable emergency mode for low memory situations"
    )


class ImageGenerationResponseSerializer(serializers.Serializer):
    """Serializer for image generation response"""
    
    id = serializers.UUIDField(help_text="Unique identifier for the generation request")
    status = serializers.CharField(help_text="Current status of the generation")
    prompt = serializers.CharField(help_text="The prompt used for generation")
    created_at = serializers.DateTimeField(help_text="When the request was created")
    generation_time = serializers.FloatField(
        allow_null=True,
        help_text="Time taken to generate the image in seconds"
    )
    memory_usage = serializers.FloatField(
        allow_null=True,
        help_text="Memory usage during generation in MB"
    )
    image_url = serializers.URLField(
        allow_null=True,
        help_text="URL to the generated image"
    )


class SystemStatusSerializer(serializers.Serializer):
    """Serializer for system status response"""
    
    model_loaded = serializers.BooleanField(help_text="Whether the AI model is loaded")
    model_name = serializers.CharField(help_text="Name of the loaded model")
    model_path = serializers.CharField(help_text="Path to the model file")
    device = serializers.CharField(help_text="Device being used (CPU/GPU)")
    memory_available = serializers.FloatField(help_text="Available memory in MB")
    memory_used = serializers.FloatField(help_text="Used memory in MB")
    uptime = serializers.FloatField(help_text="System uptime in seconds")


class HealthCheckSerializer(serializers.Serializer):
    """Serializer for health check response"""
    
    status = serializers.CharField(help_text="Health status")
    timestamp = serializers.DateTimeField(help_text="Current timestamp")
    version = serializers.CharField(help_text="API version")


class ModelLoadRequestSerializer(serializers.Serializer):
    """Serializer for model loading request"""
    
    config = serializers.DictField(
        required=False,
        default=dict,
        help_text="Configuration options for model loading"
    )


class ModelResponseSerializer(serializers.Serializer):
    """Serializer for model operation responses"""
    
    message = serializers.CharField(help_text="Success or error message")
    error = serializers.CharField(
        required=False,
        allow_null=True,
        help_text="Error message if operation failed"
    )
