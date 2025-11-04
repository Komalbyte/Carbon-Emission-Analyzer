#!/usr/bin/env python3
"""
Test runner for Carbon Emission Analyzer
"""

import subprocess
import sys
import os

def run_tests():
    """Run the test suite."""
    print("🧪 Running Carbon Emission Analyzer Tests")
    print("=" * 50)
    
    try:
        result = subprocess.run([
            sys.executable, "-m", "pytest", "tests/", "-v"
        ], capture_output=True, text=True)
        
        if result.stdout:
            print(result.stdout)
        
        if result.stderr:
            print("Errors:", result.stderr)
        
        if result.returncode == 0:
            print("✅ All tests passed!")
            return True
        else:
            print("❌ Some tests failed.")
            return False
    
    except Exception as e:
        print(f"❌ Error running tests: {e}")
        return False

def run_demo():
    """Run the demo script."""
    print("🚀 Running Demo")
    print("=" * 50)
    
    try:
        result = subprocess.run([
            sys.executable, "demo.py"
        ], capture_output=True, text=True)
        
        if result.stdout:
            print(result.stdout)
        
        if result.stderr:
            print("Errors:", result.stderr)
        
        return result.returncode == 0
    
    except Exception as e:
        print(f"❌ Error running demo: {e}")
        return False

if __name__ == "__main__":
    print("🌱 Carbon Emission Analyzer - Test Suite")
    print("=" * 60)
    
    tests_success = run_tests()
    demo_success = run_demo()
    
    print("\n📊 Summary:")
    print(f"Tests: {'✅ Passed' if tests_success else '❌ Failed'}")
    print(f"Demo: {'✅ Success' if demo_success else '❌ Failed'}")
    
    if tests_success and demo_success:
        print("\n🎉 All tests and demo completed successfully!")
    else:
        print("\n⚠️ Some tests or demo failed.")
    
    sys.exit(0 if (tests_success and demo_success) else 1)
