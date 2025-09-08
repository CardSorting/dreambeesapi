from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import uuid

class GenerationRequest(models.Model):
    """Model to store image generation requests"""
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('cancelled', 'Cancelled'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    
    # Request parameters
    prompt = models.TextField(max_length=1000, help_text="The text prompt for image generation")
    negative_prompt = models.TextField(max_length=1000, blank=True, default="", help_text="Negative prompt to avoid certain elements")
    width = models.IntegerField(default=512, help_text="Image width in pixels")
    height = models.IntegerField(default=512, help_text="Image height in pixels")
    guidance_scale = models.FloatField(default=7.5, help_text="Guidance scale for generation")
    num_inference_steps = models.IntegerField(default=20, help_text="Number of inference steps")
    seed = models.IntegerField(null=True, blank=True, help_text="Random seed for reproducibility")
    
    # Generation settings
    scheduler_type = models.CharField(max_length=50, default="euler_a", help_text="Scheduler type")
    quality_mode = models.CharField(max_length=20, default="balanced", help_text="Quality preservation mode")
    enable_emergency_mode = models.BooleanField(default=False, help_text="Enable emergency memory mode")
    
    # Status and metadata
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    # Error handling
    error_message = models.TextField(blank=True, null=True)
    
    # Performance metrics
    generation_time = models.FloatField(null=True, blank=True, help_text="Generation time in seconds")
    memory_usage = models.FloatField(null=True, blank=True, help_text="Peak memory usage in MB")
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"GenerationRequest {self.id} - {self.status} - {self.prompt[:50]}..."

class GeneratedImage(models.Model):
    """Model to store generated images and their metadata"""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    generation_request = models.OneToOneField(GenerationRequest, on_delete=models.CASCADE, related_name='generated_image')
    
    # Image file
    image = models.ImageField(upload_to='generated_images/%Y/%m/%d/', help_text="Generated image file")
    
    # Image metadata
    file_size = models.IntegerField(help_text="File size in bytes")
    image_format = models.CharField(max_length=10, default='PNG', help_text="Image format")
    
    # Generation metadata
    actual_seed = models.IntegerField(null=True, blank=True, help_text="Actual seed used for generation")
    actual_steps = models.IntegerField(null=True, blank=True, help_text="Actual number of steps used")
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"GeneratedImage {self.id} for {self.generation_request.id}"
