"""
API views for image generation
"""

import os
import logging
from datetime import datetime
from django.conf import settings
from django.http import JsonResponse
from django.utils import timezone
from django.db import transaction
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes, throttle_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.throttling import AnonRateThrottle, UserRateThrottle
from drf_spectacular.utils import extend_schema, extend_schema_view, OpenApiParameter, OpenApiExample
from drf_spectacular.types import OpenApiTypes

from .models import GenerationRequest, GeneratedImage
from .diffuser_service import diffuser_service
from .serializers import (
    ImageGenerationRequestSerializer,
    ImageGenerationResponseSerializer,
    SystemStatusSerializer,
    HealthCheckSerializer,
    ModelLoadRequestSerializer,
    ModelResponseSerializer
)

logger = logging.getLogger(__name__)

@extend_schema(
    operation_id='health_check',
    summary='Health Check',
    description='Check if the API is running and healthy',
    tags=['Health'],
    responses={
        200: HealthCheckSerializer,
    },
    examples=[
        OpenApiExample(
            'Healthy Response',
            value={
                'status': 'healthy',
                'timestamp': '2024-01-01T12:00:00Z',
                'version': '1.0.0'
            }
        )
    ]
)
@api_view(['GET'])
@permission_classes([AllowAny])
@throttle_classes([AnonRateThrottle])
def health_check(request):
    """Health check endpoint"""
    return Response({
        'status': 'healthy',
        'timestamp': timezone.now().isoformat(),
        'version': '1.0.0'
    })

@extend_schema(
    operation_id='system_status',
    summary='System Status',
    description='Get system status and AI model information',
    tags=['Health'],
    responses={
        200: SystemStatusSerializer,
        500: OpenApiTypes.OBJECT,
    },
    examples=[
        OpenApiExample(
            'System Status Response',
            value={
                'model_loaded': True,
                'model_name': 'GALGen',
                'model_path': '/path/to/model.safetensors',
                'device': 'cuda',
                'memory_available': 8192.0,
                'memory_used': 2048.0,
                'uptime': 3600.0
            }
        )
    ]
)
@api_view(['GET'])
@permission_classes([AllowAny])
@throttle_classes([AnonRateThrottle])
def system_status(request):
    """Get system status and model information"""
    try:
        status_data = diffuser_service.get_system_status()
        return Response(status_data)
    except Exception as e:
        logger.error(f"Error getting system status: {e}")
        return Response(
            {'error': 'Failed to get system status'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@extend_schema_view(
    post=extend_schema(
        operation_id='generate_image',
        summary='Generate Image',
        description='Generate an image using AI diffusion models based on a text prompt',
        tags=['Image Generation'],
        request=ImageGenerationRequestSerializer,
        responses={
            201: ImageGenerationResponseSerializer,
            400: OpenApiTypes.OBJECT,
            500: OpenApiTypes.OBJECT,
            503: OpenApiTypes.OBJECT,
        },
        examples=[
            OpenApiExample(
                'Basic Image Generation',
                value={
                    'prompt': 'A beautiful sunset over mountains',
                    'negative_prompt': 'blurry, low quality',
                    'width': 512,
                    'height': 512,
                    'guidance_scale': 7.5,
                    'num_inference_steps': 20,
                    'scheduler_type': 'euler_a',
                    'quality_mode': 'balanced'
                }
            ),
            OpenApiExample(
                'High Quality Generation',
                value={
                    'prompt': 'A detailed portrait of a cat wearing a crown',
                    'negative_prompt': 'blurry, distorted, low quality',
                    'width': 1024,
                    'height': 1024,
                    'guidance_scale': 10.0,
                    'num_inference_steps': 50,
                    'seed': 42,
                    'scheduler_type': 'dpm_2_k',
                    'quality_mode': 'quality'
                }
            )
        ]
    )
)
class GenerateImageView(APIView):
    """Generate a single image"""
    permission_classes = [AllowAny]  # Change to [IsAuthenticated] for production
    throttle_classes = [AnonRateThrottle, UserRateThrottle]
    
    def post(self, request):
        """Generate a single image"""
        # Get parameters from request
        prompt = request.data.get('prompt', '')
        negative_prompt = request.data.get('negative_prompt', '')
        width = request.data.get('width', 512)
        height = request.data.get('height', 512)
        guidance_scale = request.data.get('guidance_scale', 7.5)
        num_inference_steps = request.data.get('num_inference_steps', 20)
        seed = request.data.get('seed', None)
        scheduler_type = request.data.get('scheduler_type', 'euler_a')
        quality_mode = request.data.get('quality_mode', 'balanced')
        enable_emergency_mode = request.data.get('enable_emergency_mode', False)
        
        # Validate required fields
        if not prompt:
            return Response(
                {'error': 'Prompt is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            # Create generation request
            generation_request = GenerationRequest.objects.create(
                prompt=prompt,
                negative_prompt=negative_prompt,
                width=width,
                height=height,
                guidance_scale=guidance_scale,
                num_inference_steps=num_inference_steps,
                seed=seed,
                scheduler_type=scheduler_type,
                quality_mode=quality_mode,
                enable_emergency_mode=enable_emergency_mode,
                status='processing'
            )
            
            # Check if model is loaded
            if not diffuser_service.model_loaded:
                generation_request.status = 'failed'
                generation_request.error_message = 'Model not loaded'
                generation_request.save()
                return Response(
                    {'error': 'Model not loaded. Please contact administrator.'},
                    status=status.HTTP_503_SERVICE_UNAVAILABLE
                )
            
            # Generate image
            try:
                result = diffuser_service.generate_image(
                    prompt=generation_request.prompt,
                    negative_prompt=generation_request.negative_prompt,
                    width=generation_request.width,
                    height=generation_request.height,
                    guidance_scale=generation_request.guidance_scale,
                    num_inference_steps=generation_request.num_inference_steps,
                    seed=generation_request.seed,
                    scheduler_type=generation_request.scheduler_type,
                    quality_mode=generation_request.quality_mode,
                    enable_emergency_mode=generation_request.enable_emergency_mode
                )
                
                # Save generated image
                with transaction.atomic():
                    # Generate filename
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"generated_{generation_request.id}_{timestamp}.png"
                    
                    # Save image to media directory
                    image_path = os.path.join(settings.MEDIA_ROOT, 'generated_images', 
                                            datetime.now().strftime("%Y/%m/%d"))
                    os.makedirs(image_path, exist_ok=True)
                    
                    full_path = os.path.join(image_path, filename)
                    result['image'].save(full_path)
                    
                    # Create GeneratedImage record
                    generated_image = GeneratedImage.objects.create(
                        generation_request=generation_request,
                        image=f"generated_images/{datetime.now().strftime('%Y/%m/%d')}/{filename}",
                        file_size=os.path.getsize(full_path),
                        image_format='PNG',
                        actual_seed=result['actual_seed'],
                        actual_steps=result['actual_steps']
                    )
                    
                    # Update generation request
                    generation_request.status = 'completed'
                    generation_request.generation_time = result['generation_time']
                    generation_request.memory_usage = result['memory_usage']
                    generation_request.save()
                
                # Return response
                response_data = {
                    'id': str(generation_request.id),
                    'status': generation_request.status,
                    'prompt': generation_request.prompt,
                    'created_at': generation_request.created_at.isoformat(),
                    'generation_time': generation_request.generation_time,
                    'memory_usage': generation_request.memory_usage,
                    'image_url': request.build_absolute_uri(generated_image.image.url) if generated_image.image else None
                }
                
                return Response(response_data, status=status.HTTP_201_CREATED)
                
            except Exception as e:
                logger.error(f"Error generating image: {e}")
                generation_request.status = 'failed'
                generation_request.error_message = str(e)
                generation_request.save()
                return Response(
                    {'error': f'Image generation failed: {str(e)}'},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
                
        except Exception as e:
            logger.error(f"Error in GenerateImageView: {e}")
            return Response(
                {'error': 'Internal server error'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

@extend_schema(
    operation_id='load_model',
    summary='Load AI Model',
    description='Load the AI diffusion model into memory for image generation',
    tags=['Model Management'],
    request=ModelLoadRequestSerializer,
    responses={
        200: ModelResponseSerializer,
        500: ModelResponseSerializer,
    },
    examples=[
        OpenApiExample(
            'Load Model Request',
            value={
                'config': {
                    'device': 'cuda',
                    'low_memory_mode': False
                }
            }
        )
    ]
)
@api_view(['POST'])
@permission_classes([AllowAny])  # Change to [IsAuthenticated] for production
@throttle_classes([UserRateThrottle])
def load_model(request):
    """Load the diffuser model"""
    try:
        config_dict = request.data.get('config', {})
        success = diffuser_service.load_model(config_dict)
        
        if success:
            return Response({'message': 'Model loaded successfully'})
        else:
            return Response(
                {'error': 'Failed to load model'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    except Exception as e:
        logger.error(f"Error loading model: {e}")
        return Response(
            {'error': f'Failed to load model: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

@extend_schema(
    operation_id='unload_model',
    summary='Unload AI Model',
    description='Unload the AI diffusion model from memory to free up resources',
    tags=['Model Management'],
    responses={
        200: ModelResponseSerializer,
        500: ModelResponseSerializer,
    },
    examples=[
        OpenApiExample(
            'Unload Model Response',
            value={
                'message': 'Model unloaded successfully'
            }
        )
    ]
)
@api_view(['POST'])
@permission_classes([AllowAny])  # Change to [IsAuthenticated] for production
@throttle_classes([UserRateThrottle])
def unload_model(request):
    """Unload the diffuser model"""
    try:
        diffuser_service.unload_model()
        return Response({'message': 'Model unloaded successfully'})
    except Exception as e:
        logger.error(f"Error unloading model: {e}")
        return Response(
            {'error': f'Failed to unload model: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
