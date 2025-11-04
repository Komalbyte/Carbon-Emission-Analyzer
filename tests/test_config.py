"""
Tests for configuration module.
"""

import unittest
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import (
    get_config, update_config, get_hardware_specs, get_memory_specs,
    get_complexity_penalty, get_inefficient_pattern, get_environmental_equivalent,
    get_performance_threshold, get_optimization_score_threshold,
    is_file_supported, is_file_size_valid
)


class TestConfig(unittest.TestCase):
    """Test cases for configuration module."""
    
    def test_get_config(self):
        """Test getting default configuration."""
        config = get_config()
        
        self.assertIn("analysis", config)
        self.assertIn("emissions", config)
        self.assertIn("profiling", config)
        self.assertIn("execution", config)
        self.assertIn("reports", config)
        self.assertIn("ui", config)
    
    def test_update_config(self):
        """Test updating configuration."""
        original_config = get_config()
        
        new_config = {
            "analysis": {
                "timeout_seconds": 60
            }
        }
        
        updated_config = update_config(new_config)
        
        self.assertEqual(updated_config["analysis"]["timeout_seconds"], 60)
        self.assertEqual(original_config["analysis"]["timeout_seconds"], 30)
    
    def test_get_hardware_specs(self):
        """Test getting hardware specifications."""
        laptop_specs = get_hardware_specs("laptop")
        self.assertIn("idle_watts", laptop_specs)
        self.assertIn("load_watts", laptop_specs)
        self.assertIn("efficiency_factor", laptop_specs)
        
        # Test default fallback
        unknown_specs = get_hardware_specs("unknown")
        self.assertEqual(unknown_specs, laptop_specs)
    
    def test_get_memory_specs(self):
        """Test getting memory specifications."""
        ddr4_specs = get_memory_specs("ddr4")
        self.assertIn("watts_per_gb", ddr4_specs)
        self.assertIn("efficiency_factor", ddr4_specs)
        
        # Test default fallback
        unknown_specs = get_memory_specs("unknown")
        self.assertEqual(unknown_specs, ddr4_specs)
    
    def test_get_complexity_penalty(self):
        """Test getting complexity penalties."""
        penalty = get_complexity_penalty("O(n²)")
        self.assertEqual(penalty, 4.0)
        
        # Test default fallback
        unknown_penalty = get_complexity_penalty("O(unknown)")
        self.assertEqual(unknown_penalty, 1.0)
    
    def test_get_inefficient_pattern(self):
        """Test getting inefficient pattern information."""
        pattern = get_inefficient_pattern("bubble_sort")
        self.assertIn("complexity", pattern)
        self.assertIn("penalty", pattern)
        self.assertIn("alternative", pattern)
        self.assertIn("improvement", pattern)
        
        # Test unknown pattern
        unknown_pattern = get_inefficient_pattern("unknown")
        self.assertEqual(unknown_pattern, {})
    
    def test_get_environmental_equivalent(self):
        """Test getting environmental equivalent factors."""
        factor = get_environmental_equivalent("car_km")
        self.assertEqual(factor, 2.3)
        
        # Test unknown type
        unknown_factor = get_environmental_equivalent("unknown")
        self.assertEqual(unknown_factor, 1.0)
    
    def test_get_performance_threshold(self):
        """Test getting performance thresholds."""
        threshold = get_performance_threshold("execution_time", "excellent")
        self.assertEqual(threshold, 0.1)
        
        # Test unknown metric
        unknown_threshold = get_performance_threshold("unknown", "excellent")
        self.assertEqual(unknown_threshold, 0)
    
    def test_get_optimization_score_threshold(self):
        """Test getting optimization score thresholds."""
        threshold = get_optimization_score_threshold("excellent")
        self.assertEqual(threshold, 80)
        
        # Test unknown level
        unknown_threshold = get_optimization_score_threshold("unknown")
        self.assertEqual(unknown_threshold, 0)
    
    def test_is_file_supported(self):
        """Test file support checking."""
        self.assertTrue(is_file_supported("script.py"))
        self.assertTrue(is_file_supported("main.py"))
        self.assertFalse(is_file_supported("script.js"))
        self.assertFalse(is_file_supported("script.txt"))
    
    def test_is_file_size_valid(self):
        """Test file size validation."""
        self.assertTrue(is_file_size_valid(1024))  # 1 KB
        self.assertTrue(is_file_size_valid(10 * 1024 * 1024))  # 10 MB
        self.assertFalse(is_file_size_valid(11 * 1024 * 1024))  # 11 MB


if __name__ == '__main__':
    unittest.main()



