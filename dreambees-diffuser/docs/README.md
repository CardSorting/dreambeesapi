# DreamBees Ultra Diffuser

A highly optimized Stable Diffusion pipeline with advanced speed enhancements, memory management, and quality preservation features.

## 🚀 Overview

The DreamBees Ultra Diffuser is a production-ready implementation of Stable Diffusion that incorporates numerous optimizations for speed, memory efficiency, and quality. It's designed to work reliably across different hardware configurations while providing maximum performance.

## 📁 Project Structure

```
dreambees-diffuser/
├── src/
│   └── final_working_diffuser.py    # Main diffuser implementation
├── outputs/                         # Generated images directory
├── docs/                           # Documentation
│   └── README.md                   # This file
└── examples/                       # Usage examples
```

## 🎯 Key Features

### **Speed Optimizations**
- **Advanced Memory Management**: Intelligent memory pooling and cleanup
- **Smart Caching**: Compressed embedding cache with LRU eviction
- **CPU Offloading**: Automatic model offloading for low VRAM systems
- **Gradient Checkpointing**: Memory-efficient training and inference
- **Kernel Fusion**: Optimized CUDA operations
- **Model Sharding**: Distributed processing capabilities

### **Quality Preservation**
- **Meta-Safe Quantization**: Quality-preserving quantization that works with accelerate library
- **Selective Optimization**: Protects critical layers (attention, normalization, embeddings)
- **Adaptive Quality**: Automatically adjusts quality based on memory pressure
- **Quality-First Mode**: Disables aggressive optimizations for maximum quality

### **Compatibility & Reliability**
- **Accelerate Library Compatible**: Works seamlessly with Hugging Face accelerate
- **Meta Tensor Support**: Handles PyTorch meta tensors correctly
- **Graceful Fallbacks**: Automatic fallback when optimizations fail
- **Cross-Platform**: Works on Windows, Linux, and macOS

### **Dynamic Output Management**
- **Unique Filenames**: Automatic timestamp-based naming prevents overwrites
- **Configuration Tracking**: Filenames include run parameters
- **Custom Directories**: Flexible output organization
- **Prompt-Based Naming**: Includes cleaned prompt in filename

## 🛠️ Installation

### Prerequisites
- Python 3.8+
- CUDA-compatible GPU (recommended)
- 4GB+ VRAM (8GB+ recommended)

### Dependencies
```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
pip install diffusers transformers accelerate
pip install xformers  # Optional, for memory efficiency
pip install flash-attn  # Optional, for faster attention
```

## 🎮 Usage

### Basic Usage
```bash
cd dreambees-diffuser/src
python final_working_diffuser.py
```

### Quality-First Mode (Recommended)
```bash
python final_working_diffuser.py --quality-first
```

### Custom Configuration
```bash
python final_working_diffuser.py \
    --prompt "a beautiful landscape with mountains and a lake" \
    --steps 20 \
    --scheduler euler_a \
    --quality-first \
    --output-dir "./outputs"
```

### Emergency Memory Mode
```bash
python final_working_diffuser.py --emergency-mode --steps 10
```

## ⚙️ Configuration Options

### Core Parameters
- `--model`: Path to model file (default: GALGen_pruned.safetensors)
- `--prompt`: Text prompt for image generation
- `--steps`: Number of inference steps (default: 20)
- `--scheduler`: Scheduler type (ddim, lms, pndm, dpm, euler, euler_a)
- `--max-vram`: Maximum VRAM usage in MB (default: 1000)

### Quality & Performance
- `--quality-first`: Prioritize quality over memory optimization
- `--emergency-mode`: Enable aggressive memory optimizations
- `--quality-mode`: Quality preservation mode (aggressive, balanced, conservative)

### Output Control
- `--output`: Custom output filename
- `--output-dir`: Output directory (default: ./)

### Optimization Toggles
- `--disable-torch-compile`: Disable torch.compile optimization
- `--disable-xformers`: Disable xFormers optimization
- `--disable-caching`: Disable smart caching
- `--disable-batch`: Disable batch processing

## 📊 Performance Features

### Memory Management
- **Adaptive Cleanup**: Automatic memory cleanup based on usage
- **Memory Pooling**: Tensor reuse for reduced allocations
- **Smart Caching**: Compressed embedding cache with 80%+ hit rates
- **CPU Offloading**: Automatic offloading for low VRAM systems

### Speed Optimizations
- **Kernel Fusion**: Optimized CUDA operations
- **Model Sharding**: Distributed processing
- **Prompt Optimization**: Intelligent prompt preprocessing
- **Embedding Compression**: Compressed cache storage

### Quality Preservation
- **Selective Quantization**: Only optimizes non-critical layers
- **Meta Tensor Compatibility**: Works with accelerate library
- **Quality-First Mode**: Disables aggressive optimizations
- **Adaptive Quality**: Adjusts based on memory pressure

## 🔧 Advanced Features

### Smart Caching System
- **Compressed Storage**: Up to 80% compression ratio
- **LRU Eviction**: Intelligent cache management
- **Hit Rate Tracking**: Performance monitoring
- **Automatic Cleanup**: Memory-efficient cache management

### Memory Pool System
- **Tensor Reuse**: Reduces allocation overhead
- **Hit Rate Optimization**: Tracks and optimizes reuse patterns
- **Automatic Pooling**: Transparent tensor management
- **Statistics Tracking**: Performance monitoring

### Dynamic Output Naming
- **Timestamp-Based**: Unique filenames with timestamps
- **Configuration Tracking**: Includes run parameters in filename
- **Prompt Integration**: Cleaned prompt in filename
- **Directory Support**: Flexible output organization

## 📈 Performance Statistics

The diffuser provides comprehensive statistics including:
- Memory usage and peak memory
- Cache hit rates and compression ratios
- Speed optimization status
- Quality preservation metrics
- Generation timing and efficiency

## 🐛 Troubleshooting

### Common Issues

**CUDA Out of Memory**
```bash
# Use emergency mode
python final_working_diffuser.py --emergency-mode --steps 10

# Or reduce VRAM limit
python final_working_diffuser.py --max-vram 500
```

**Quality Issues**
```bash
# Use quality-first mode
python final_working_diffuser.py --quality-first

# Or disable quantization
python final_working_diffuser.py --disable-advanced-quantization
```

**Slow Performance**
```bash
# Enable all optimizations
python final_working_diffuser.py --steps 15

# Or use faster scheduler
python final_working_diffuser.py --scheduler ddim
```

### Optimization Warnings

The diffuser may show warnings for disabled optimizations:
- **TorchDynamo**: Disabled due to accelerate compatibility
- **torch.compile**: Disabled due to accelerate compatibility  
- **Advanced Quantization**: Disabled in quality-first mode

These warnings are normal and indicate the system is prioritizing compatibility and quality.

## 🎨 Example Outputs

Generated images are saved with descriptive filenames:
```
final_ultra_output_a_beautiful_landscape_with_mou_quality_20250908_093440.png
final_ultra_output_abstract_art_10steps_ddim_20250908_093441.png
final_ultra_output_portrait_emergency_5steps_20250908_093442.png
```

## 📝 License

This project is provided as-is for educational and research purposes.

## 🤝 Contributing

Contributions are welcome! Please ensure any changes maintain compatibility with the accelerate library and preserve the quality-first approach.

## 📞 Support

For issues or questions, please check the troubleshooting section or create an issue with detailed system information and error logs.
