"""
Tests for requirements.txt dependencies.
"""

import unittest
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestRequirements(unittest.TestCase):
    """Test cases for requirements.txt dependencies."""
    
    def test_required_packages_importable(self):
        """Test that all required packages can be imported."""
        required_packages = [
            "streamlit",
            "codecarbon",
            "psutil",
            "memory_profiler",
            "matplotlib",
            "plotly",
            "pandas",
            "numpy",
            "ast2",
            "pylint",
            "black",
            "pytest",
            "reportlab",
            "openpyxl"
        ]
        
        for package in required_packages:
            try:
                __import__(package)
            except ImportError as e:
                self.fail(f"Failed to import {package}: {e}")
    
    def test_core_modules_importable(self):
        """Test that core modules can be imported."""
        try:
            from core.analyzer import CodeAnalyzer
            from core.profiler import PerformanceProfiler
            from core.emissions import CarbonEmissionsCalculator
            from core.optimizer import CodeOptimizer
        except ImportError as e:
            self.fail(f"Failed to import core modules: {e}")
    
    def test_utils_modules_importable(self):
        """Test that utility modules can be imported."""
        try:
            from utils.code_runner import SafeCodeRunner
            from utils.report_generator import ReportGenerator
        except ImportError as e:
            self.fail(f"Failed to import utility modules: {e}")


if __name__ == '__main__':
    unittest.main()



