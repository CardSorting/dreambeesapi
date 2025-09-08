# DreamBees API

A Django REST API for AI image generation using the GALGen_pruned.safetensors model.

## Quick Start

1. **Navigate to the API directory:**
   ```bash
   cd api
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment:**
   ```bash
   copy env.example .env
   # Edit .env with your settings
   ```

5. **Run database migrations:**
   ```bash
   python manage.py migrate
   ```

6. **Load the model:**
   ```bash
   python manage.py shell
   >>> from image_generation.diffuser_service import diffuser_service
   >>> diffuser_service.load_model()
   >>> exit()
   ```

7. **Start the server:**
   ```bash
   python manage.py runserver
   ```

## API Endpoints

- `GET /api/v1/health/` - Health check
- `GET /api/v1/status/` - System status
- `POST /api/v1/generate/` - Generate image
- `POST /api/v1/model/load/` - Load model
- `POST /api/v1/model/unload/` - Unload model

## Generate Image Example

```bash
curl -X POST http://localhost:8000/api/v1/generate/ \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "a beautiful landscape with mountains and a lake",
    "negative_prompt": "blurry, low quality",
    "width": 512,
    "height": 512,
    "guidance_scale": 7.5,
    "num_inference_steps": 20,
    "seed": 42
  }'
```

## Directory Structure

```
dreambeesapi/
├── api/                   # Django API
│   ├── dreambees_api/     # Django project
│   ├── image_generation/  # Main app
│   ├── manage.py         # Django management
│   └── requirements.txt  # Dependencies
├── models/               # Model files
│   └── GALGen_pruned.safetensors
├── dreambees-diffuser/   # Diffuser scripts
│   └── src/
│       └── final_working_diffuser.py
└── api/README.md         # This file
```

The API will automatically find your model files at:
- `../models/GALGen_pruned.safetensors` (model file)
- `../dreambees-diffuser/src/final_working_diffuser.py` (diffuser script)
