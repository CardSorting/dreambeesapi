#!/usr/bin/env python3
"""
Focused Variety Test for DreamBees API
Tests key variations without overwhelming the system
"""

import requests
import json
import time
import sys
from datetime import datetime

class FocusedVarietyTester:
    def __init__(self, base_url="https://api.dreambeesart.com/api/v1"):
        self.base_url = base_url
        self.results = []
        
    def log_result(self, test_name, success, details, generation_time=None):
        """Log test results"""
        result = {
            "test_name": test_name,
            "success": success,
            "details": details,
            "generation_time": generation_time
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
            "num_inference_steps": kwargs.get("steps", 15),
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
                timeout=kwargs.get("timeout", 90)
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
    
    def run_focused_tests(self):
        """Run focused variety tests"""
        print("🚀 DreamBees API - Focused Variety Test")
        print("=" * 60)
        
        # Test 1: Health Check
        if not self.test_health():
            print("❌ Health check failed. Aborting tests.")
            return False
        
        print("\n🎨 Running Focused Variety Tests...")
        print("=" * 40)
        
        # Test 2: Different Image Types (4 tests)
        print("\n📸 Testing Different Image Types...")
        image_types = [
            {
                "name": "Portrait",
                "prompt": "Professional headshot portrait, high quality, detailed",
                "width": 512,
                "height": 512
            },
            {
                "name": "Landscape",
                "prompt": "Beautiful mountain landscape with lake, golden hour lighting",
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
                "prompt": "Modern futuristic building, architectural photography",
                "width": 512,
                "height": 512
            }
        ]
        
        for test in image_types:
            self.generate_image(
                f"Type - {test['name']}",
                test["prompt"],
                width=test["width"],
                height=test["height"],
                steps=12
            )
        
        # Test 3: Different Sizes (3 tests)
        print("\n📏 Testing Different Sizes...")
        size_tests = [
            {"name": "Small", "width": 256, "height": 256},
            {"name": "Medium", "width": 512, "height": 512},
            {"name": "Wide", "width": 1024, "height": 512}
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
        
        # Test 4: Different Styles (4 tests)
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
                "name": "Anime Style",
                "prompt": "Anime style character design, colorful and detailed"
            }
        ]
        
        for test in style_tests:
            self.generate_image(
                f"Style - {test['name']}",
                test["prompt"],
                width=512,
                height=512,
                steps=12
            )
        
        # Test 5: Quality Settings (3 tests)
        print("\n⚡ Testing Quality Settings...")
        quality_tests = [
            {"name": "Fast", "steps": 5, "quality_mode": "speed"},
            {"name": "Balanced", "steps": 15, "quality_mode": "balanced"},
            {"name": "High Quality", "steps": 25, "quality_mode": "quality"}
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
        
        # Test 6: Technical Parameters (2 tests)
        print("\n🔧 Testing Technical Parameters...")
        base_prompt = "A beautiful landscape with mountains and a lake"
        
        # Test different guidance scales
        guidance_tests = [
            {"name": "Low Guidance", "guidance_scale": 3.0},
            {"name": "High Guidance", "guidance_scale": 15.0}
        ]
        
        for test in guidance_tests:
            self.generate_image(
                f"Guidance - {test['name']}",
                base_prompt,
                width=512,
                height=512,
                steps=12,
                guidance_scale=test["guidance_scale"]
            )
        
        # Generate Summary Report
        self.generate_summary_report()
        
        return True
    
    def generate_summary_report(self):
        """Generate a summary report of all tests"""
        print("\n" + "=" * 60)
        print("📊 FOCUSED VARIETY TEST SUMMARY")
        print("=" * 60)
        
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
        
        print(f"\n🎉 Focused Variety Test Completed!")
        print("=" * 60)

def main():
    """Main function to run the focused variety test"""
    tester = FocusedVarietyTester()
    
    try:
        success = tester.run_focused_tests()
        if success:
            print("\n🎉 All focused tests completed successfully!")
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
