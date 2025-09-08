"""
Django management command to run the development server with Celery worker
"""
import os
import sys
import threading
import time
import signal
import subprocess
from django.core.management.base import BaseCommand, CommandError
from django.core.management import call_command
from django.conf import settings


class Command(BaseCommand):
    help = 'Run Django development server with Celery worker in the same process'

    def add_arguments(self, parser):
        parser.add_argument(
            '--host',
            default='127.0.0.1',
            help='Host to bind to (default: 127.0.0.1)'
        )
        parser.add_argument(
            '--port',
            type=int,
            default=8000,
            help='Port to bind to (default: 8000)'
        )
        parser.add_argument(
            '--celery-loglevel',
            default='info',
            choices=['debug', 'info', 'warning', 'error', 'critical'],
            help='Celery worker log level (default: info)'
        )
        parser.add_argument(
            '--celery-pool',
            default='solo',
            help='Celery worker pool type (default: solo)'
        )
        parser.add_argument(
            '--no-celery',
            action='store_true',
            help='Run only Django server without Celery worker'
        )

    def handle(self, *args, **options):
        self.stdout.write(
            self.style.SUCCESS('🚀 Starting DreamBees API with integrated services...')
        )
        
        # Check if Redis is available
        if not self._check_redis():
            raise CommandError(
                '❌ Redis is not available. Please start Redis service first.\n'
                'Run: net start redis'
            )
        
        # Start Celery worker in a separate thread if not disabled
        celery_thread = None
        if not options['no_celery']:
            celery_thread = self._start_celery_worker(options)
            if celery_thread:
                self.stdout.write(
                    self.style.SUCCESS('✅ Celery worker started successfully')
                )
            else:
                self.stdout.write(
                    self.style.WARNING('⚠️  Failed to start Celery worker')
                )
        
        # Start Django development server
        self.stdout.write(
            self.style.SUCCESS(f'🌐 Starting Django server on {options["host"]}:{options["port"]}')
        )
        
        try:
            # Set up signal handlers for graceful shutdown
            signal.signal(signal.SIGINT, self._signal_handler)
            signal.signal(signal.SIGTERM, self._signal_handler)
            
            # Start Django server
            call_command(
                'runserver',
                f'{options["host"]}:{options["port"]}',
                verbosity=options.get('verbosity', 1)
            )
        except KeyboardInterrupt:
            self.stdout.write(
                self.style.WARNING('\n🛑 Shutting down services...')
            )
        finally:
            # Clean up Celery worker
            if celery_thread and celery_thread.is_alive():
                self._stop_celery_worker(celery_thread)

    def _check_redis(self):
        """Check if Redis is available"""
        try:
            import redis
            r = redis.Redis(host='localhost', port=6379, db=0)
            r.ping()
            return True
        except Exception:
            return False

    def _start_celery_worker(self, options):
        """Start Celery worker in a separate thread"""
        def run_celery():
            try:
                # Change to the api directory
                api_dir = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
                os.chdir(api_dir)
                
                # Build Celery command
                cmd = [
                    sys.executable, '-m', 'celery',
                    '-A', 'dreambees_api',
                    'worker',
                    '--loglevel', options['celery_loglevel'],
                    '--pool', options['celery_pool']
                ]
                
                # Start Celery worker
                process = subprocess.Popen(
                    cmd,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    universal_newlines=True,
                    bufsize=1
                )
                
                # Store process reference for cleanup
                self.celery_process = process
                
                # Stream output
                for line in iter(process.stdout.readline, ''):
                    if line.strip():
                        self.stdout.write(f'[Celery] {line.strip()}')
                
                process.wait()
                
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'❌ Celery worker error: {e}')
                )
        
        # Start Celery in a separate thread
        thread = threading.Thread(target=run_celery, daemon=True)
        thread.start()
        
        # Give Celery a moment to start
        time.sleep(2)
        
        return thread

    def _stop_celery_worker(self, thread):
        """Stop the Celery worker"""
        if hasattr(self, 'celery_process') and self.celery_process:
            try:
                self.celery_process.terminate()
                self.celery_process.wait(timeout=5)
                self.stdout.write(
                    self.style.SUCCESS('✅ Celery worker stopped')
                )
            except subprocess.TimeoutExpired:
                self.celery_process.kill()
                self.stdout.write(
                    self.style.WARNING('⚠️  Celery worker force killed')
                )

    def _signal_handler(self, signum, frame):
        """Handle shutdown signals"""
        self.stdout.write(
            self.style.WARNING('\n🛑 Received shutdown signal...')
        )
        sys.exit(0)
