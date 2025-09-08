# Models Directory

This directory contains the AI model files used by the DreamBees API.

## Current Models

- `GALGen_pruned.safetensors` - The main image generation model

## Adding New Models

To add new models:

1. Place the model file in this directory
2. Update the `MODEL_PATH` setting in `../api/dreambees_api/settings.py`
3. Or set the `MODEL_PATH` environment variable in your `.env` file

## Model Requirements

- Models should be in `.safetensors` format for security
- Ensure sufficient disk space for model files
- Models are typically several GB in size

## Security Note

This directory contains large model files. Make sure to:
- Keep models in version control if needed
- Use appropriate access controls
- Consider using model hosting services for production
