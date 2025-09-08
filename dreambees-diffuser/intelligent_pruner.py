#!/usr/bin/env python3
"""
Intelligent Model Pruner - Uses deep analysis results for optimal pruning
"""

import numpy as np
from safetensors import safe_open
from safetensors.numpy import save_file
from pathlib import Path
import json
import time

class IntelligentPruner:
    """Intelligent pruner that uses deep analysis results for optimal pruning."""
    
    def __init__(self, model_path: str, analysis_report_path: str = "model_analysis_report.json"):
        self.model_path = Path(model_path)
        self.analysis_report_path = Path(analysis_report_path)
        self.tensors = {}
        self.analysis_data = {}
        self._load_model()
        self._load_analysis()
    
    def _load_model(self):
        """Load the model."""
        print(f"📥 Loading model from {self.model_path}")
        with safe_open(self.model_path, framework="np", device="cpu") as f:
            for key in f.keys():
                self.tensors[key] = f.get_tensor(key)
        print(f"✅ Loaded {len(self.tensors)} tensors")
    
    def _load_analysis(self):
        """Load the analysis report."""
        if not self.analysis_report_path.exists():
            raise FileNotFoundError(f"Analysis report not found: {self.analysis_report_path}")
        
        print(f"📊 Loading analysis report from {self.analysis_report_path}")
        with open(self.analysis_report_path, 'r') as f:
            self.analysis_data = json.load(f)
        print("✅ Analysis report loaded")
    
    def intelligent_pruning(self, target_compression: float = 1.2):
        """
        Apply intelligent pruning based on analysis results.
        
        Args:
            target_compression: Target compression ratio (1.2 = 20% size reduction)
        """
        print(f"🧠 Starting intelligent pruning with target compression: {target_compression}x")
        
        # Get pruning candidates from analysis
        candidates = self.analysis_data.get('candidates', {})
        importance_data = self.analysis_data.get('importance', {})
        weights_data = self.analysis_data.get('weights', {})
        
        if not candidates or not importance_data:
            raise ValueError("Invalid analysis data - missing candidates or importance information")
        
        # Calculate target sparsity based on compression ratio
        target_sparsity = 1 - (1 / target_compression)
        print(f"🎯 Target sparsity: {target_sparsity*100:.1f}%")
        
        pruned_tensors = {}
        total_original_params = 0
        total_pruned_params = 0
        
        # Process each category of layers
        for category, layers in candidates.items():
            if not layers or category == 'critical_layers':
                continue
            
            print(f"\n📋 Processing {category.replace('_', ' ').title()}: {len(layers)} layers")
            
            for layer_info in layers:
                key = layer_info['key']
                if key not in self.tensors:
                    continue
                
                tensor = self.tensors[key]
                importance_score = layer_info['importance']
                recommended_sparsity = layer_info['recommended_sparsity']
                
                # Adjust sparsity based on target compression
                if target_compression > 1.1:  # Aggressive compression
                    adjusted_sparsity = min(recommended_sparsity * 1.5, 0.6)
                elif target_compression > 1.05:  # Moderate compression
                    adjusted_sparsity = recommended_sparsity
                else:  # Conservative compression
                    adjusted_sparsity = recommended_sparsity * 0.7
                
                # Apply intelligent pruning
                pruned_tensor = self._apply_intelligent_pruning(
                    tensor, adjusted_sparsity, importance_score, key
                )
                
                pruned_tensors[key] = pruned_tensor
                
                # Statistics
                original_params = tensor.size
                pruned_params = np.count_nonzero(pruned_tensor)
                pruned_count = original_params - pruned_params
                
                total_original_params += original_params
                total_pruned_params += pruned_count
                
                print(f"  {key.split('.')[-1]}: {pruned_count:,}/{original_params:,} params ({pruned_count/original_params*100:.1f}%)")
        
        # Add non-prunable tensors
        prunable_keys = set(pruned_tensors.keys())
        for key, tensor in self.tensors.items():
            if key not in prunable_keys:
                pruned_tensors[key] = tensor
        
        print(f"\n📊 Total pruning: {total_pruned_params:,}/{total_original_params:,} parameters ({total_pruned_params/total_original_params*100:.1f}%)")
        
        return pruned_tensors
    
    def _apply_intelligent_pruning(self, tensor: np.ndarray, sparsity: float, 
                                 importance_score: float, layer_name: str) -> np.ndarray:
        """Apply intelligent pruning based on layer characteristics."""
        
        if tensor.ndim != 2:
            return tensor
        
        # Choose pruning strategy based on importance and layer characteristics
        if 'attention' in layer_name.lower():
            return self._attention_pruning(tensor, sparsity, importance_score)
        elif 'mlp' in layer_name.lower() or 'ff' in layer_name.lower():
            return self._mlp_pruning(tensor, sparsity, importance_score)
        elif 'embedding' in layer_name.lower():
            return self._embedding_pruning(tensor, sparsity, importance_score)
        else:
            return self._standard_pruning(tensor, sparsity, importance_score)
    
    def _attention_pruning(self, tensor: np.ndarray, sparsity: float, importance_score: float) -> np.ndarray:
        """Specialized pruning for attention layers."""
        # Attention layers benefit from structured pruning
        flat_tensor = tensor.flatten()
        threshold = np.quantile(np.abs(flat_tensor), sparsity)
        
        # Apply magnitude pruning with attention-specific considerations
        mask = np.abs(tensor) > threshold
        
        # For attention layers, preserve more important connections
        if importance_score > 0.7:
            # Conservative pruning for important attention layers
            mask = mask | (np.abs(tensor) > threshold * 0.5)
        
        return tensor * mask.astype(tensor.dtype)
    
    def _mlp_pruning(self, tensor: np.ndarray, sparsity: float, importance_score: float) -> np.ndarray:
        """Specialized pruning for MLP/feed-forward layers."""
        # MLP layers can handle more aggressive pruning
        flat_tensor = tensor.flatten()
        
        # Use multiple thresholds for progressive pruning
        thresholds = [
            np.quantile(np.abs(flat_tensor), sparsity * 0.5),
            np.quantile(np.abs(flat_tensor), sparsity * 0.8),
            np.quantile(np.abs(flat_tensor), sparsity)
        ]
        
        pruned_tensor = tensor.copy()
        for threshold in thresholds:
            mask = np.abs(pruned_tensor) > threshold
            pruned_tensor = pruned_tensor * mask.astype(tensor.dtype)
        
        return pruned_tensor
    
    def _embedding_pruning(self, tensor: np.ndarray, sparsity: float, importance_score: float) -> np.ndarray:
        """Specialized pruning for embedding layers."""
        # Embedding layers need very conservative pruning
        if importance_score > 0.8:
            sparsity = min(sparsity * 0.3, 0.05)  # Max 5% pruning for critical embeddings
        
        flat_tensor = tensor.flatten()
        threshold = np.quantile(np.abs(flat_tensor), sparsity)
        mask = np.abs(tensor) > threshold
        
        return tensor * mask.astype(tensor.dtype)
    
    def _standard_pruning(self, tensor: np.ndarray, sparsity: float, importance_score: float) -> np.ndarray:
        """Standard magnitude-based pruning."""
        flat_tensor = tensor.flatten()
        threshold = np.quantile(np.abs(flat_tensor), sparsity)
        mask = np.abs(tensor) > threshold
        
        return tensor * mask.astype(tensor.dtype)
    
    def save_pruned_model(self, pruned_tensors: dict, output_path: str):
        """Save the pruned model with robust error handling."""
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        print(f"💾 Saving pruned model to {output_path}")
        
        # Calculate compression statistics
        original_size = sum(t.nbytes for t in self.tensors.values()) / (1024 * 1024)
        new_size = sum(t.nbytes for t in pruned_tensors.values()) / (1024 * 1024)
        compression_ratio = original_size / new_size
        
        # Save with multiple fallback strategies
        save_strategies = [
            lambda: save_file(pruned_tensors, output_path),
            lambda: save_file(pruned_tensors, output_path, metadata={}),
        ]
        
        for i, strategy in enumerate(save_strategies):
            try:
                strategy()
                break
            except Exception as e:
                print(f"  Save attempt {i+1} failed: {e}")
                if i == len(save_strategies) - 1:
                    raise
        
        print(f"✅ Model saved successfully!")
        print(f"📏 Original size: {original_size:.2f} MB")
        print(f"📏 Pruned size: {new_size:.2f} MB")
        print(f"🗜️  Compression ratio: {compression_ratio:.2f}x")
        print(f"💾 Space saved: {original_size - new_size:.2f} MB ({(1-new_size/original_size)*100:.1f}%)")

def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Intelligent model pruning based on deep analysis")
    parser.add_argument("model_path", help="Path to the input SafeTensors model")
    parser.add_argument("-o", "--output", help="Output path for pruned model", default=None)
    parser.add_argument("-c", "--compression", type=float, default=1.2,
                       help="Target compression ratio (1.2 = 20%% size reduction)")
    parser.add_argument("-a", "--analysis", default="model_analysis_report.json",
                       help="Path to analysis report")
    
    args = parser.parse_args()
    
    # Set default output path
    if args.output is None:
        input_path = Path(args.model_path)
        args.output = input_path.parent / f"{input_path.stem}_intelligent_pruned{input_path.suffix}"
    
    try:
        # Initialize intelligent pruner
        pruner = IntelligentPruner(args.model_path, args.analysis)
        
        # Apply intelligent pruning
        pruned_tensors = pruner.intelligent_pruning(args.compression)
        
        # Save pruned model
        pruner.save_pruned_model(pruned_tensors, args.output)
        
        print(f"\n🎉 Intelligent pruning completed successfully!")
        print(f"📁 Output: {args.output}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit(main())
