import os
import threading
import time
from django.apps import AppConfig
from django.conf import settings


class ImageGenerationConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'image_generation'
    
    def ready(self):
        """Start Celery worker when Django app is ready"""
        # Only start Celery worker in development mode
        if settings.DEBUG and not os.environ.get('RUN_MAIN'):
            # Check if we should auto-start Celery
            auto_start_celery = getattr(settings, 'AUTO_START_CELERY', True)
            
            if auto_start_celery:
                # Start Celery worker in a separate thread
                celery_thread = threading.Thread(
                    target=self._start_celery_worker,
                    daemon=True,
                    name='CeleryWorker'
                )
                celery_thread.start()
                print("🚀 Celery worker started automatically")
    
    def _start_celery_worker(self):
        """Start Celery worker in background"""
        try:
            import subprocess
            import sys
            
            # Wait a moment for Django to fully initialize
            time.sleep(2)
            
            # Check if Redis is available
            if not self._check_redis():
                print("⚠️  Redis not available, skipping Celery worker startup")
                return
            
            # Change to the api directory
            api_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
            os.chdir(api_dir)
            
            # Start Celery worker
            cmd = [
                sys.executable, '-m', 'celery',
                '-A', 'dreambees_api',
                'worker',
                '--loglevel=info',
                '--pool=solo'
            ]
            
            print("🔄 Starting Celery worker...")
            subprocess.run(cmd, check=True)
            
        except Exception as e:
            print(f"❌ Failed to start Celery worker: {e}")
    
    def _check_redis(self):
        """Check if Redis is available"""
        try:
            import redis
            r = redis.Redis(host='localhost', port=6379, db=0)
            r.ping()
            return True
        except Exception:
            return False
