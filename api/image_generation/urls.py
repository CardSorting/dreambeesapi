from django.urls import path
from . import views

urlpatterns = [
    # Health and system endpoints
    path('health/', views.health_check, name='health_check'),
    path('status/', views.system_status, name='system_status'),
    
    # Model management
    path('model/load/', views.load_model, name='load_model'),
    path('model/unload/', views.unload_model, name='unload_model'),
    
    # Image generation endpoints
    path('generate/', views.GenerateImageView.as_view(), name='generate_image'),
]
