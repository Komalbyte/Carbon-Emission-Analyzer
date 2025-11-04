"""
Tests for data files and configurations.
"""

import unittest
import sys
import os
import json

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestDataFiles(unittest.TestCase):
    """Test cases for data files and configurations."""
    
    def test_emission_factors_file_exists(self):
        """Test that emission factors file exists."""
        data_file = os.path.join("data", "emission_factors.json")
        self.assertTrue(os.path.exists(data_file), f"Data file {data_file} not found")
    
    def test_emission_factors_file_valid_json(self):
        """Test that emission factors file contains valid JSON."""
        data_file = os.path.join("data", "emission_factors.json")
        
        try:
            with open(data_file, 'r') as f:
                data = json.load(f)
            
            # Check required keys
            self.assertIn("regions", data)
            self.assertIn("hardware", data)
            self.assertIn("algorithms", data)
            
            # Check regions
            regions = data["regions"]
            self.assertIn("global", regions)
            self.assertIn("us", regions)
            self.assertIn("europe", regions)
            
            # Check hardware
            hardware = data["hardware"]
            self.assertIn("cpu", hardware)
            self.assertIn("memory", hardware)
            
            # Check algorithms
            algorithms = data["algorithms"]
            self.assertIn("complexity_penalties", algorithms)
            self.assertIn("inefficient_patterns", algorithms)
            
        except json.JSONDecodeError as e:
            self.fail(f"Invalid JSON in {data_file}: {e}")
        except Exception as e:
            self.fail(f"Error reading {data_file}: {e}")
    
    def test_config_file_exists(self):
        """Test that config file exists."""
        config_file = "config.py"
        self.assertTrue(os.path.exists(config_file), f"Config file {config_file} not found")
    
    def test_config_file_importable(self):
        """Test that config file can be imported."""
        try:
            from config import get_config, get_hardware_specs
        except ImportError as e:
            self.fail(f"Failed to import config: {e}")
    
    def test_config_functions_work(self):
        """Test that config functions work correctly."""
        try:
            from config import get_config, get_hardware_specs
            
            config = get_config()
            self.assertIsInstance(config, dict)
            
            hardware_specs = get_hardware_specs("laptop")
            self.assertIsInstance(hardware_specs, dict)
            
        except Exception as e:
            self.fail(f"Config functions failed: {e}")


if __name__ == '__main__':
    unittest.main()



