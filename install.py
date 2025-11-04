#!/usr/bin/env python3
"""
Installation script for Carbon Emission Analyzer
This script helps set up the environment and install dependencies.
"""

import subprocess
import sys
import os
from pathlib import Path


def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required.")
        print(f"Current version: {sys.version}")
        return False
    
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True


def install_dependencies():
    """Install required dependencies."""
    print("\n📦 Installing dependencies...")
    
    try:
        # Install from requirements.txt
        subprocess.check_call([
            sys.executable, "-m", "pip", "install", "-r", "requirements.txt"
        ])
        print("✅ Dependencies installed successfully!")
        return True
    
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False
    except FileNotFoundError:
        print("❌ requirements.txt not found. Make sure you're in the project directory.")
        return False


def create_directories():
    """Create necessary directories if they don't exist."""
    print("\n📁 Creating directories...")
    
    directories = ["data", "core", "utils", "tests"]
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}")


def run_tests():
    """Run the test suite to verify installation."""
    print("\n🧪 Running tests...")
    
    try:
        # Run tests
        result = subprocess.run([
            sys.executable, "-m", "pytest", "tests/", "-v"
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ All tests passed!")
            return True
        else:
            print("⚠️ Some tests failed. This might indicate installation issues.")
            print("Test output:")
            print(result.stdout)
            print("Test errors:")
            print(result.stderr)
            return False
    
    except Exception as e:
        print(f"❌ Failed to run tests: {e}")
        return False


def run_demo():
    """Run the demo script to showcase functionality."""
    print("\n🚀 Running demo...")
    
    try:
        # Run demo
        result = subprocess.run([
            sys.executable, "demo.py"
        ], capture_output=True, text=True)
        
        if result.returncode == 0:
            print("✅ Demo completed successfully!")
            return True
        else:
            print("⚠️ Demo failed. This might indicate runtime issues.")
            print("Demo output:")
            print(result.stdout)
            print("Demo errors:")
            print(result.stderr)
            return False
    
    except Exception as e:
        print(f"❌ Failed to run demo: {e}")
        return False


def show_usage_instructions():
    """Show how to use the Carbon Emission Analyzer."""
    print("\n📚 Usage Instructions:")
    print("=" * 50)
    print("1. Web Application:")
    print("   streamlit run app.py")
    print("   Then open http://localhost:8501 in your browser")
    print()
    print("2. Command Line Demo:")
    print("   python demo.py")
    print()
    print("3. Run Tests:")
    print("   python -m pytest tests/")
    print()
    print("4. Generate Reports:")
    print("   Use the web application to generate PDF/CSV reports")
    print()
    print("🌱 Happy coding and reducing carbon emissions!")


def main():
    """Main installation function."""
    print("🌱 Carbon Emission Analyzer for Code - Installation")
    print("=" * 55)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create directories
    create_directories()
    
    # Install dependencies
    if not install_dependencies():
        print("\n❌ Installation failed. Please check the error messages above.")
        sys.exit(1)
    
    # Run tests
    tests_passed = run_tests()
    
    # Run demo
    demo_success = run_demo()
    
    # Summary
    print("\n📊 Installation Summary:")
    print("=" * 30)
    print(f"✅ Dependencies: Installed")
    print(f"✅ Directories: Created")
    print(f"🧪 Tests: {'Passed' if tests_passed else 'Failed'}")
    print(f"🚀 Demo: {'Success' if demo_success else 'Failed'}")
    
    if tests_passed and demo_success:
        print("\n🎉 Installation completed successfully!")
        show_usage_instructions()
    else:
        print("\n⚠️ Installation completed with warnings.")
        print("The application may work, but some features might not function properly.")
        show_usage_instructions()


if __name__ == "__main__":
    main()



