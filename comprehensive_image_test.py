#!/usr/bin/env python3
"""
Comprehensive Image Generation Test Suite for DreamBees API
Tests various prompts, sizes, and parameters to validate API capabilities
"""

import requests
import json
import time
import sys
from datetime import datetime

class DreamBeesAPITester:
    def __init__(self, base_url="https://api.dreambeesart.com/api/v1"):
        self.base_url = base_url
        self.results = []
        self.start_time = datetime.now()
        
    def log_result(self, test_name, success, details, generation_time=None):
        """Log test results"""
        result = {
            "test_name": test_name,
            "success": success,
            "details": details,
            "generation_time": generation_time,
            "timestamp": datetime.now().isoformat()
        }
        self.results.append(result)
        
        status = "✅" if success else "❌"
        print(f"{status} {test_name}: {details}")
        if generation_time:
            print(f"   ⏱️  Generation time: {generation_time:.2f}s")
    
    def test_health(self):
        """Test API health endpoint"""
        try:
            response = requests.get(f"{self.base_url}/health/", timeout=10)
            if response.status_code == 200:
                health_data = response.json()
                self.log_result("Health Check", True, f"Status: {health_data.get('status')}")
                return True
            else:
                self.log_result("Health Check", False, f"HTTP {response.status_code}")
                return False
        except Exception as e:
            self.log_result("Health Check", False, f"Error: {e}")
            return False
    
    def generate_image(self, test_name, prompt, **kwargs):
        """Generate an image with given parameters"""
        payload = {
            "prompt": prompt,
            "width": kwargs.get("width", 512),
            "height": kwargs.get("height", 512),
            "num_inference_steps": kwargs.get("steps", 20),
            "guidance_scale": kwargs.get("guidance_scale", 7.5),
            "negative_prompt": kwargs.get("negative_prompt", "blurry, low quality, distorted"),
            "scheduler_type": kwargs.get("scheduler", "euler_a"),
            "quality_mode": kwargs.get("quality_mode", "balanced")
        }
        
        try:
            start_time = time.time()
            response = requests.post(
                f"{self.base_url}/generate/",
                json=payload,
                timeout=kwargs.get("timeout", 120)
            )
            generation_time = time.time() - start_time
            
            if response.status_code == 201:
                result_data = response.json()
                self.log_result(
                    test_name, 
                    True, 
                    f"Generated {payload['width']}x{payload['height']} image",
                    generation_time
                )
                return result_data
            else:
                self.log_result(
                    test_name, 
                    False, 
                    f"HTTP {response.status_code}: {response.text[:100]}"
                )
                return None
        except Exception as e:
            self.log_result(test_name, False, f"Error: {e}")
            return None
    
    def run_comprehensive_tests(self):
        """Run all comprehensive tests"""
        print("🚀 DreamBees API - Comprehensive Image Generation Test Suite")
        print("=" * 80)
        
        # Test 1: Health Check
        if not self.test_health():
            print("❌ Health check failed. Aborting tests.")
            return False
        
        print("\n🎨 Starting Image Generation Tests...")
        print("=" * 50)
        
        # Test 2: Basic Image Types
        self.test_basic_image_types()
        
        # Test 3: Different Sizes
        self.test_different_sizes()
        
        # Test 4: Different Styles
        self.test_different_styles()
        
        # Test 5: Different Quality Settings
        self.test_quality_settings()
        
        # Test 6: Complex Scenes
        self.test_complex_scenes()
        
        # Test 7: Technical Parameters
        self.test_technical_parameters()
        
        # Test 8: Edge Cases
        self.test_edge_cases()
        
        # Generate Summary Report
        self.generate_summary_report()
        
        return True
    
    def test_basic_image_types(self):
        """Test basic image types"""
        print("\n📸 Testing Basic Image Types...")
        
        basic_tests = [
            {
                "name": "Portrait",
                "prompt": "A professional headshot portrait of a person, high quality, detailed",
                "width": 512,
                "height": 512
            },
            {
                "name": "Landscape",
                "prompt": "A beautiful mountain landscape with a lake and forest, golden hour lighting",
                "width": 512,
                "height": 512
            },
            {
                "name": "Abstract Art",
                "prompt": "Abstract digital art with vibrant colors and geometric shapes",
                "width": 512,
                "height": 512
            },
            {
                "name": "Architecture",
                "prompt": "Modern futuristic building with glass and steel, architectural photography",
                "width": 512,
                "height": 512
            }
        ]
        
        for test in basic_tests:
            self.generate_image(
                f"Basic - {test['name']}",
                test["prompt"],
                width=test["width"],
                height=test["height"],
                steps=15
            )
    
    def test_different_sizes(self):
        """Test different image sizes"""
        print("\n📏 Testing Different Sizes...")
        
        size_tests = [
            {"name": "Small Square", "width": 256, "height": 256},
            {"name": "Medium Square", "width": 512, "height": 512},
            {"name": "Large Square", "width": 768, "height": 768},
            {"name": "Wide Format", "width": 1024, "height": 512},
            {"name": "Tall Format", "width": 512, "height": 1024},
            {"name": "Ultra Wide", "width": 1024, "height": 256}
        ]
        
        base_prompt = "A serene landscape with mountains and a peaceful lake"
        
        for test in size_tests:
            self.generate_image(
                f"Size - {test['name']}",
                base_prompt,
                width=test["width"],
                height=test["height"],
                steps=10
            )
    
    def test_different_styles(self):
        """Test different artistic styles"""
        print("\n🎭 Testing Different Styles...")
        
        style_tests = [
            {
                "name": "Photorealistic",
                "prompt": "Photorealistic image of a cat sitting on a windowsill, natural lighting"
            },
            {
                "name": "Oil Painting",
                "prompt": "Oil painting style of a sunset over the ocean, impressionist brushstrokes"
            },
            {
                "name": "Digital Art",
                "prompt": "Digital art of a cyberpunk cityscape, neon lights, futuristic"
            },
            {
                "name": "Watercolor",
                "prompt": "Watercolor painting of a garden with flowers, soft and delicate"
            },
            {
                "name": "Anime Style",
                "prompt": "Anime style character design, colorful and detailed"
            },
            {
                "name": "Sketch",
                "prompt": "Pencil sketch of a tree, black and white, detailed linework"
            }
        ]
        
        for test in style_tests:
            self.generate_image(
                f"Style - {test['name']}",
                test["prompt"],
                width=512,
                height=512,
                steps=15
            )
    
    def test_quality_settings(self):
        """Test different quality settings"""
        print("\n⚡ Testing Quality Settings...")
        
        quality_tests = [
            {"name": "Fast", "steps": 5, "quality_mode": "speed"},
            {"name": "Balanced", "steps": 15, "quality_mode": "balanced"},
            {"name": "High Quality", "steps": 30, "quality_mode": "quality"}
        ]
        
        base_prompt = "A detailed portrait of a person, professional photography"
        
        for test in quality_tests:
            self.generate_image(
                f"Quality - {test['name']}",
                base_prompt,
                width=512,
                height=512,
                steps=test["steps"],
                quality_mode=test["quality_mode"]
            )
    
    def test_complex_scenes(self):
        """Test complex scene generation"""
        print("\n🏞️ Testing Complex Scenes...")
        
        complex_tests = [
            {
                "name": "Fantasy Scene",
                "prompt": "A magical forest with glowing mushrooms, fairy lights, and a mystical castle in the background, fantasy art style"
            },
            {
                "name": "Sci-Fi Scene",
                "prompt": "A futuristic space station with advanced technology, holographic displays, and astronauts in space suits"
            },
            {
                "name": "Historical Scene",
                "prompt": "A medieval marketplace with merchants, knights, and peasants, historical accuracy, detailed"
            },
            {
                "name": "Underwater Scene",
                "prompt": "An underwater coral reef with tropical fish, sea turtles, and colorful marine life, underwater photography"
            }
        ]
        
        for test in complex_tests:
            self.generate_image(
                f"Complex - {test['name']}",
                test["prompt"],
                width=512,
                height=512,
                steps=20
            )
    
    def test_technical_parameters(self):
        """Test different technical parameters"""
        print("\n🔧 Testing Technical Parameters...")
        
        base_prompt = "A beautiful landscape with mountains and a lake"
        
        # Test different guidance scales
        guidance_tests = [
            {"name": "Low Guidance", "guidance_scale": 3.0},
            {"name": "Medium Guidance", "guidance_scale": 7.5},
            {"name": "High Guidance", "guidance_scale": 15.0}
        ]
        
        for test in guidance_tests:
            self.generate_image(
                f"Guidance - {test['name']}",
                base_prompt,
                width=512,
                height=512,
                steps=15,
                guidance_scale=test["guidance_scale"]
            )
        
        # Test different schedulers
        scheduler_tests = [
            {"name": "Euler A", "scheduler": "euler_a"},
            {"name": "DDIM", "scheduler": "ddim"},
            {"name": "DPM++", "scheduler": "dpm_plus_plus"}
        ]
        
        for test in scheduler_tests:
            self.generate_image(
                f"Scheduler - {test['name']}",
                base_prompt,
                width=512,
                height=512,
                steps=15,
                scheduler=test["scheduler"]
            )
    
    def test_edge_cases(self):
        """Test edge cases and challenging prompts"""
        print("\n🧪 Testing Edge Cases...")
        
        edge_tests = [
            {
                "name": "Very Long Prompt",
                "prompt": "A highly detailed, photorealistic image of a majestic dragon soaring through a stormy sky above a medieval castle, with lightning illuminating the scene, rain falling, dark clouds, dramatic lighting, fantasy art, high quality, 4k resolution, cinematic composition, epic scale, magical atmosphere"
            },
            {
                "name": "Minimal Prompt",
                "prompt": "cat"
            },
            {
                "name": "Negative Prompt Test",
                "prompt": "A beautiful landscape",
                "negative_prompt": "ugly, distorted, blurry, low quality, bad anatomy, deformed, disfigured, poorly drawn, bad proportions, extra limbs, cloned face, gross proportions, malformed limbs, missing arms, missing legs, extra arms, extra legs, mutated hands, fused fingers, too many fingers, long neck, cross-eyed, mutated, bad art, beginner, amateur, distorted face"
            },
            {
                "name": "High Resolution",
                "prompt": "A detailed architectural photograph of a modern building",
                "width": 1024,
                "height": 1024,
                "steps": 25
            }
        ]
        
        for test in edge_tests:
            self.generate_image(
                f"Edge Case - {test['name']}",
                test["prompt"],
                width=test.get("width", 512),
                height=test.get("height", 512),
                steps=test.get("steps", 15),
                negative_prompt=test.get("negative_prompt", "blurry, low quality")
            )
    
    def generate_summary_report(self):
        """Generate a summary report of all tests"""
        print("\n" + "=" * 80)
        print("📊 COMPREHENSIVE TEST SUMMARY REPORT")
        print("=" * 80)
        
        total_tests = len(self.results)
        successful_tests = sum(1 for r in self.results if r["success"])
        failed_tests = total_tests - successful_tests
        
        print(f"📈 Total Tests Run: {total_tests}")
        print(f"✅ Successful: {successful_tests}")
        print(f"❌ Failed: {failed_tests}")
        print(f"📊 Success Rate: {(successful_tests/total_tests)*100:.1f}%")
        
        # Calculate total generation time
        total_generation_time = sum(r["generation_time"] for r in self.results if r["generation_time"])
        print(f"⏱️  Total Generation Time: {total_generation_time:.2f}s")
        print(f"⏱️  Average Generation Time: {total_generation_time/successful_tests:.2f}s" if successful_tests > 0 else "⏱️  Average Generation Time: N/A")
        
        # Show failed tests
        if failed_tests > 0:
            print(f"\n❌ Failed Tests:")
            for result in self.results:
                if not result["success"]:
                    print(f"   - {result['test_name']}: {result['details']}")
        
        # Show performance by category
        print(f"\n📊 Performance by Category:")
        categories = {}
        for result in self.results:
            if result["success"] and result["generation_time"]:
                category = result["test_name"].split(" - ")[0]
                if category not in categories:
                    categories[category] = []
                categories[category].append(result["generation_time"])
        
        for category, times in categories.items():
            avg_time = sum(times) / len(times)
            print(f"   {category}: {avg_time:.2f}s average")
        
        print(f"\n🎉 Test Suite Completed!")
        print(f"⏰ Total Runtime: {(datetime.now() - self.start_time).total_seconds():.2f}s")
        print("=" * 80)

def main():
    """Main function to run the comprehensive test suite"""
    tester = DreamBeesAPITester()
    
    try:
        success = tester.run_comprehensive_tests()
        if success:
            print("\n🎉 All tests completed successfully!")
            return 0
        else:
            print("\n❌ Some tests failed. Check the output above.")
            return 1
    except KeyboardInterrupt:
        print("\n⚠️  Test suite interrupted by user.")
        return 1
    except Exception as e:
        print(f"\n💥 Unexpected error: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
