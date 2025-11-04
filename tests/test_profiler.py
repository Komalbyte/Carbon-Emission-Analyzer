"""
Tests for performance profiler module.
"""

import unittest
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.profiler import PerformanceProfiler


class TestPerformanceProfiler(unittest.TestCase):
    """Test cases for PerformanceProfiler class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.profiler = PerformanceProfiler()
    
    def test_profiler_initialization(self):
        """Test that profiler initializes correctly."""
        self.assertIsNotNone(self.profiler.process)
        self.assertIsNone(self.profiler.start_time)
        self.assertIsNone(self.profiler.start_cpu_percent)
        self.assertIsNone(self.profiler.start_memory_info)
    
    def test_start_stop_profiling(self):
        """Test start and stop profiling functionality."""
        self.profiler.start_profiling()
        
        self.assertIsNotNone(self.profiler.start_time)
        self.assertIsNotNone(self.profiler.start_cpu_percent)
        self.assertIsNotNone(self.profiler.start_memory_info)
        
        results = self.profiler.stop_profiling()
        
        self.assertIn("execution_time", results)
        self.assertIn("cpu_usage_percent", results)
        self.assertIn("memory_usage_bytes", results)
        self.assertIn("memory_usage_mb", results)
    
    def test_get_system_info(self):
        """Test system information retrieval."""
        system_info = self.profiler.get_system_info()
        
        self.assertIn("cpu", system_info)
        self.assertIn("memory", system_info)
        self.assertIn("platform", system_info)
    
    def test_calculate_performance_score(self):
        """Test performance score calculation."""
        # Test with empty results
        empty_score = self.profiler.calculate_performance_score({})
        self.assertEqual(empty_score["score"], 0)
        
        # Test with valid profiling results
        profiling_results = {
            "profiling": {
                "execution_time": 0.5,
                "cpu_usage_percent": 30.0,
                "memory_usage_mb": 50.0
            }
        }
        
        score = self.profiler.calculate_performance_score(profiling_results)
        self.assertIn("score", score)
        self.assertIn("metrics", score)
        self.assertGreater(score["score"], 0)


if __name__ == '__main__':
    unittest.main()



