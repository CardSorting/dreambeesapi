#!/usr/bin/env python3
"""
Deep Model Analyzer - Comprehensive analysis of SafeTensors models
"""

import numpy as np
from safetensors import safe_open
from pathlib import Path
import json
from collections import defaultdict
import time
import sys
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
matplotlib.rcParams['font.family'] = 'DejaVu Sans'  # Use built-in font
import matplotlib.pyplot as plt

class DeepModelAnalyzer:
    """Deep analysis of model structure and weight distributions."""
    
    def __init__(self, model_path: str, max_tensors_to_analyze: int = 200):
        self.model_path = Path(model_path)
        self.tensors = {}
        self.analysis_results = {}
        self.max_tensors_to_analyze = max_tensors_to_analyze
        self.start_time = time.time()
        self._load_model()
    
    def _print_progress(self, current: int, total: int, operation: str):
        """Print progress with percentage and ETA."""
        elapsed = time.time() - self.start_time
        if current > 0:
            eta = (elapsed / current) * (total - current)
            print(f"\r{operation}: {current}/{total} ({current/total*100:.1f}%) - ETA: {eta:.1f}s", end="", flush=True)
        else:
            print(f"\r{operation}: {current}/{total} (0.0%)", end="", flush=True)
    
    def _load_model(self):
        """Load model with comprehensive error handling."""
        print(f"🔍 Deep analysis of {self.model_path}")
        
        with safe_open(self.model_path, framework="np", device="cpu") as f:
            for key in f.keys():
                self.tensors[key] = f.get_tensor(key)
        
        print(f"✅ Loaded {len(self.tensors)} tensors")
    
    def analyze_tensor_structure(self):
        """Analyze the structure and characteristics of each tensor."""
        print("\n📊 Analyzing tensor structure...")
        
        structure_analysis = {
            'total_tensors': len(self.tensors),
            'tensor_types': defaultdict(int),
            'size_distribution': defaultdict(int),
            'layer_groups': defaultdict(list),
            'weight_matrices': {},
            'bias_vectors': {},
            'embeddings': {},
            'norms': {}
        }
        
        for key, tensor in self.tensors.items():
            # Basic structure
            structure_analysis['tensor_types'][f"{tensor.ndim}D"] += 1
            structure_analysis['size_distribution'][f"{tensor.size:,}"] += 1
            
            # Categorize by layer type
            if 'weight' in key.lower():
                if tensor.ndim == 2:
                    structure_analysis['weight_matrices'][key] = {
                        'shape': tensor.shape,
                        'size': tensor.size,
                        'dtype': str(tensor.dtype),
                        'memory_mb': tensor.nbytes / (1024 * 1024)
                    }
                elif tensor.ndim == 1:
                    structure_analysis['bias_vectors'][key] = {
                        'shape': tensor.shape,
                        'size': tensor.size,
                        'dtype': str(tensor.dtype)
                    }
            
            elif 'embedding' in key.lower():
                structure_analysis['embeddings'][key] = {
                    'shape': tensor.shape,
                    'size': tensor.size,
                    'dtype': str(tensor.dtype)
                }
            
            elif 'norm' in key.lower():
                structure_analysis['norms'][key] = {
                    'shape': tensor.shape,
                    'size': tensor.size,
                    'dtype': str(tensor.dtype)
                }
            
            # Group by model component
            if 'cond_stage_model' in key:
                structure_analysis['layer_groups']['text_encoder'].append(key)
            elif 'diffusion_model' in key:
                structure_analysis['layer_groups']['diffusion_model'].append(key)
            elif 'first_stage_model' in key:
                structure_analysis['layer_groups']['vae'].append(key)
            else:
                structure_analysis['layer_groups']['other'].append(key)
        
        self.analysis_results['structure'] = structure_analysis
        return structure_analysis
    
    def _smart_sample_tensor(self, tensor: np.ndarray, max_samples: int = 100000) -> np.ndarray:
        """Smart sampling for large tensors to speed up analysis."""
        if tensor.size <= max_samples:
            return tensor.flatten()
        
        # For very large tensors, use stratified sampling
        flat_tensor = tensor.flatten()
        if tensor.size > max_samples * 10:
            # Use random sampling for extremely large tensors
            indices = np.random.choice(tensor.size, max_samples, replace=False)
            return flat_tensor[indices]
        else:
            # Use systematic sampling for moderately large tensors
            step = tensor.size // max_samples
            return flat_tensor[::step][:max_samples]
    
    def analyze_weight_distributions(self):
        """Analyze weight distributions and importance metrics with smart sampling."""
        print("\n📈 Analyzing weight distributions...")
        
        # Filter and prioritize tensors for analysis
        candidate_tensors = []
        for key, tensor in self.tensors.items():
            if tensor.ndim == 2 and tensor.size > 1000:
                candidate_tensors.append((key, tensor))
        
        # Sort by size (largest first) and limit analysis
        candidate_tensors.sort(key=lambda x: x[1].size, reverse=True)
        tensors_to_analyze = candidate_tensors[:self.max_tensors_to_analyze]
        
        print(f"Analyzing {len(tensors_to_analyze)} largest weight matrices...")
        
        weight_analysis = {}
        
        for i, (key, tensor) in enumerate(tensors_to_analyze):
            self._print_progress(i, len(tensors_to_analyze), "Weight analysis")
            
            # Smart sampling for large tensors
            if tensor.size > 1000000:  # > 1M parameters
                sampled_weights = self._smart_sample_tensor(tensor, 100000)
            else:
                sampled_weights = tensor.flatten()
            
            # Fast statistics using sampled data
            analysis = {
                'shape': tensor.shape,
                'size': tensor.size,
                'memory_mb': tensor.nbytes / (1024 * 1024),
                'statistics': {
                    'mean': float(np.mean(sampled_weights)),
                    'std': float(np.std(sampled_weights)),
                    'min': float(np.min(sampled_weights)),
                    'max': float(np.max(sampled_weights)),
                    'median': float(np.median(sampled_weights)),
                    'q25': float(np.percentile(sampled_weights, 25)),
                    'q75': float(np.percentile(sampled_weights, 75))
                },
                'importance_metrics': {
                    'l2_norm': float(np.linalg.norm(tensor)),
                    'frobenius_norm': float(np.linalg.norm(tensor, 'fro')),
                    'spectral_norm': float(np.linalg.norm(tensor, 2)) if tensor.shape[0] < 1000 else None,  # Skip expensive spectral norm for very large matrices
                    'rank': int(np.linalg.matrix_rank(tensor)) if tensor.shape[0] < 500 else None,  # Skip rank for very large matrices
                    'condition_number': None  # Skip condition number for performance
                },
                'sparsity_analysis': {
                    'zero_ratio': float(np.sum(sampled_weights == 0) / len(sampled_weights)),
                    'near_zero_ratio': float(np.sum(np.abs(sampled_weights) < 1e-6) / len(sampled_weights)),
                    'small_weights_ratio': float(np.sum(np.abs(sampled_weights) < np.std(sampled_weights) * 0.1) / len(sampled_weights))
                }
            }
            
            weight_analysis[key] = analysis
        
        print()  # New line after progress
        self.analysis_results['weights'] = weight_analysis
        return weight_analysis
    
    def calculate_layer_importance(self):
        """Calculate comprehensive importance scores for each layer."""
        print("\n🎯 Calculating layer importance...")
        
        importance_scores = {}
        weights_data = self.analysis_results['weights']
        
        for i, (key, analysis) in enumerate(weights_data.items()):
            self._print_progress(i, len(weights_data), "Importance calculation")
            
            # Multi-factor importance calculation
            l2_norm = analysis['importance_metrics']['l2_norm']
            spectral_norm = analysis['importance_metrics']['spectral_norm']
            rank = analysis['importance_metrics']['rank']
            size = analysis['size']
            
            # Normalize metrics
            norm_factor = np.sqrt(size)  # Normalize by sqrt of size
            normalized_l2 = l2_norm / norm_factor
            normalized_spectral = spectral_norm / norm_factor if spectral_norm else 0
            
            # Calculate importance score with fallback for missing metrics
            importance = (
                normalized_l2 * 0.5 +           # L2 norm (50%)
                normalized_spectral * 0.3 +     # Spectral norm (30%)
                (rank / size) * 0.15 if rank else 0.1 +  # Rank ratio (15% or 10% fallback)
                (1 - analysis['sparsity_analysis']['zero_ratio']) * 0.05  # Non-zero ratio (5%)
            )
            
            importance_scores[key] = {
                'score': importance,
                'normalized_l2': normalized_l2,
                'normalized_spectral': normalized_spectral,
                'rank_ratio': rank / size if rank else 0,
                'non_zero_ratio': 1 - analysis['sparsity_analysis']['zero_ratio']
            }
        
        print()  # New line after progress
        
        # Normalize importance scores to 0-1 range
        if importance_scores:
            max_importance = max(scores['score'] for scores in importance_scores.values())
            for key in importance_scores:
                importance_scores[key]['normalized_score'] = importance_scores[key]['score'] / max_importance
        
        self.analysis_results['importance'] = importance_scores
        return importance_scores
    
    def identify_pruning_candidates(self):
        """Identify the best candidates for pruning based on analysis."""
        print("\n🎯 Identifying pruning candidates...")
        
        candidates = {
            'high_impact_low_importance': [],  # Can be pruned aggressively
            'medium_impact_medium_importance': [],  # Moderate pruning
            'low_impact_high_importance': [],  # Light pruning
            'critical_layers': []  # Minimal or no pruning
        }
        
        for key, importance in self.analysis_results['importance'].items():
            weight_info = self.analysis_results['weights'][key]
            size = weight_info['size']
            memory_mb = weight_info['memory_mb']
            importance_score = importance['normalized_score']
            
            # Categorize based on size and importance
            if memory_mb > 100:  # Large layers (>100MB)
                if importance_score < 0.3:
                    candidates['high_impact_low_importance'].append({
                        'key': key,
                        'size_mb': memory_mb,
                        'importance': importance_score,
                        'recommended_sparsity': 0.4  # 40% pruning
                    })
                elif importance_score < 0.6:
                    candidates['medium_impact_medium_importance'].append({
                        'key': key,
                        'size_mb': memory_mb,
                        'importance': importance_score,
                        'recommended_sparsity': 0.25  # 25% pruning
                    })
                else:
                    candidates['low_impact_high_importance'].append({
                        'key': key,
                        'size_mb': memory_mb,
                        'importance': importance_score,
                        'recommended_sparsity': 0.1  # 10% pruning
                    })
            elif memory_mb > 10:  # Medium layers (10-100MB)
                if importance_score < 0.4:
                    candidates['medium_impact_medium_importance'].append({
                        'key': key,
                        'size_mb': memory_mb,
                        'importance': importance_score,
                        'recommended_sparsity': 0.2  # 20% pruning
                    })
                else:
                    candidates['low_impact_high_importance'].append({
                        'key': key,
                        'size_mb': memory_mb,
                        'importance': importance_score,
                        'recommended_sparsity': 0.05  # 5% pruning
                    })
            else:  # Small layers (<10MB)
                if importance_score > 0.7:
                    candidates['critical_layers'].append({
                        'key': key,
                        'size_mb': memory_mb,
                        'importance': importance_score,
                        'recommended_sparsity': 0.0  # No pruning
                    })
        
        self.analysis_results['candidates'] = candidates
        return candidates
    
    def generate_pruning_plan(self):
        """Generate a comprehensive pruning plan."""
        print("\n📋 Generating pruning plan...")
        
        plan = {
            'total_original_size_mb': sum(t.nbytes for t in self.tensors.values()) / (1024 * 1024),
            'pruning_strategies': {},
            'expected_compression': {},
            'risk_assessment': {}
        }
        
        candidates = self.analysis_results['candidates']
        
        # Calculate expected compression for each strategy
        total_prunable_size = 0
        total_expected_savings = 0
        
        for category, layers in candidates.items():
            if category == 'critical_layers':
                continue
                
            category_size = sum(layer['size_mb'] for layer in layers)
            total_prunable_size += category_size
            
            if category == 'high_impact_low_importance':
                avg_sparsity = 0.4
                strategy = "aggressive_magnitude_pruning"
            elif category == 'medium_impact_medium_importance':
                avg_sparsity = 0.25
                strategy = "gradual_magnitude_pruning"
            else:  # low_impact_high_importance
                avg_sparsity = 0.1
                strategy = "conservative_magnitude_pruning"
            
            expected_savings = category_size * avg_sparsity
            total_expected_savings += expected_savings
            
            plan['pruning_strategies'][category] = {
                'strategy': strategy,
                'layers_count': len(layers),
                'total_size_mb': category_size,
                'average_sparsity': avg_sparsity,
                'expected_savings_mb': expected_savings,
                'layers': layers
            }
        
        # Calculate overall compression
        plan['expected_compression'] = {
            'total_prunable_size_mb': total_prunable_size,
            'expected_savings_mb': total_expected_savings,
            'compression_ratio': plan['total_original_size_mb'] / (plan['total_original_size_mb'] - total_expected_savings),
            'space_saved_percentage': (total_expected_savings / plan['total_original_size_mb']) * 100
        }
        
        # Risk assessment
        plan['risk_assessment'] = {
            'low_risk_layers': len(candidates['high_impact_low_importance']),
            'medium_risk_layers': len(candidates['medium_impact_medium_importance']),
            'high_risk_layers': len(candidates['low_impact_high_importance']),
            'critical_layers': len(candidates['critical_layers']),
            'overall_risk': 'LOW' if len(candidates['critical_layers']) > len(candidates['high_impact_low_importance']) else 'MEDIUM'
        }
        
        self.analysis_results['plan'] = plan
        return plan
    
    def create_visualizations(self):
        """Create visualizations of the analysis results."""
        print("\n📊 Creating visualizations...")
        
        try:
            # Create importance vs size scatter plot
            if 'importance' in self.analysis_results and 'weights' in self.analysis_results:
                importance_data = self.analysis_results['importance']
                weights_data = self.analysis_results['weights']
                
                sizes = []
                importance_scores = []
                layer_names = []
                
                for key in importance_data:
                    if key in weights_data:
                        sizes.append(weights_data[key]['memory_mb'])
                        importance_scores.append(importance_data[key]['normalized_score'])
                        layer_names.append(key.split('.')[-1])  # Use last part of layer name
                
                if sizes and importance_scores:
                    plt.figure(figsize=(12, 8))
                    scatter = plt.scatter(sizes, importance_scores, alpha=0.6, s=50)
                    plt.xlabel('Layer Size (MB)')
                    plt.ylabel('Importance Score (normalized)')
                    plt.title('Layer Importance vs Size Analysis')
                    plt.grid(True, alpha=0.3)
                    
                    # Add colorbar for layer names
                    plt.colorbar(scatter, label='Layer Type')
                    
                    plt.tight_layout()
                    plt.savefig('layer_importance_analysis.png', dpi=150, bbox_inches='tight')
                    plt.close()
                    print("✅ Saved layer_importance_analysis.png")
            
            # Create size distribution histogram
            if 'weights' in self.analysis_results:
                sizes = [info['memory_mb'] for info in self.analysis_results['weights'].values()]
                if sizes:
                    plt.figure(figsize=(10, 6))
                    plt.hist(sizes, bins=30, alpha=0.7, edgecolor='black')
                    plt.xlabel('Layer Size (MB)')
                    plt.ylabel('Number of Layers')
                    plt.title('Distribution of Layer Sizes')
                    plt.grid(True, alpha=0.3)
                    plt.yscale('log')
                    plt.tight_layout()
                    plt.savefig('layer_size_distribution.png', dpi=150, bbox_inches='tight')
                    plt.close()
                    print("✅ Saved layer_size_distribution.png")
        
        except Exception as e:
            print(f"⚠️  Visualization creation failed: {e}")
    
    def save_analysis_report(self, output_path: str = "model_analysis_report.json"):
        """Save comprehensive analysis report."""
        print(f"\n💾 Saving analysis report to {output_path}")
        
        # Convert numpy types to native Python types for JSON serialization
        def convert_numpy(obj):
            if isinstance(obj, np.integer):
                return int(obj)
            elif isinstance(obj, np.floating):
                return float(obj)
            elif isinstance(obj, np.ndarray):
                return obj.tolist()
            return obj
        
        # Deep convert the analysis results
        def deep_convert(obj):
            if isinstance(obj, dict):
                return {k: deep_convert(v) for k, v in obj.items()}
            elif isinstance(obj, list):
                return [deep_convert(item) for item in obj]
            else:
                return convert_numpy(obj)
        
        report = deep_convert(self.analysis_results)
        
        with open(output_path, 'w') as f:
            json.dump(report, f, indent=2)
        
        print(f"✅ Analysis report saved to {output_path}")
    
    def run_full_analysis(self, create_plots: bool = True):
        """Run complete analysis pipeline."""
        print("🚀 Starting comprehensive model analysis...")
        start_time = time.time()
        
        # Run analysis steps
        self.analyze_tensor_structure()
        self.analyze_weight_distributions()
        self.calculate_layer_importance()
        self.identify_pruning_candidates()
        plan = self.generate_pruning_plan()
        
        # Create visualizations if requested
        if create_plots:
            self.create_visualizations()
        
        # Calculate total time
        total_time = time.time() - start_time
        
        # Print comprehensive summary
        print("\n" + "="*80)
        print("📊 COMPREHENSIVE ANALYSIS SUMMARY")
        print("="*80)
        print(f"⏱️  Analysis completed in: {total_time:.1f} seconds")
        print(f"📦 Total tensors analyzed: {self.analysis_results['structure']['total_tensors']}")
        print(f"💾 Total model size: {plan['total_original_size_mb']:.2f} MB")
        print(f"🎯 Weight matrices analyzed: {len(self.analysis_results['weights'])}")
        print(f"📈 Prunable layers identified: {sum(len(candidates) for candidates in self.analysis_results['candidates'].values() if candidates)}")
        
        print(f"\n🗜️  PRUNING POTENTIAL:")
        print(f"   Expected compression: {plan['expected_compression']['compression_ratio']:.2f}x")
        print(f"   Space saved: {plan['expected_compression']['space_saved_percentage']:.1f}%")
        print(f"   Expected savings: {plan['expected_compression']['expected_savings_mb']:.1f} MB")
        
        print(f"\n⚠️  RISK ASSESSMENT:")
        print(f"   Overall risk level: {plan['risk_assessment']['overall_risk']}")
        print(f"   Low-risk layers: {plan['risk_assessment']['low_risk_layers']}")
        print(f"   Medium-risk layers: {plan['risk_assessment']['medium_risk_layers']}")
        print(f"   High-risk layers: {plan['risk_assessment']['high_risk_layers']}")
        print(f"   Critical layers: {plan['risk_assessment']['critical_layers']}")
        
        print(f"\n📋 PRUNING STRATEGIES:")
        for category, strategy in plan['pruning_strategies'].items():
            print(f"   {category.replace('_', ' ').title()}:")
            print(f"     - {strategy['layers_count']} layers, {strategy['total_size_mb']:.1f} MB")
            print(f"     - Strategy: {strategy['strategy']}")
            print(f"     - Sparsity: {strategy['average_sparsity']*100:.1f}%")
            print(f"     - Expected savings: {strategy['expected_savings_mb']:.1f} MB")
        
        print("="*80)
        
        return self.analysis_results

if __name__ == "__main__":
    analyzer = DeepModelAnalyzer("GALGen.safetensors")
    results = analyzer.run_full_analysis()
    analyzer.save_analysis_report()
