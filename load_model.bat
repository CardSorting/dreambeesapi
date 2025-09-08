@echo off
echo Loading AI Model...
cd api
python -c "import os; import sys; import django; sys.path.append('.'); os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dreambees_api.settings'); django.setup(); from image_generation.diffuser_service import diffuser_service; print('Loading model...'); result = diffuser_service.load_model(); print(f'Model loaded: {result}')"
pause
