"""
Tests for emissions calculator module.
"""

import unittest
from unittest.mock import patch, mock_open
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.emissions import CarbonEmissionsCalculator


class TestCarbonEmissionsCalculator(unittest.TestCase):
    """Test cases for CarbonEmissionsCalculator class."""
    
    def setUp(self):
        """Set up test fixtures."""
        # Mock the emission factors loading
        mock_data = {
            "regions": {
                "global": {
                    "electricity_mix": {"coal": 0.38, "renewables": 0.13},
                    "emission_factors": {"coal": 820.0, "renewables": 0.0},
                    "average_emission_factor": 485.0
                }
            },
            "hardware": {
                "cpu": {
                    "laptop": {
                        "idle_watts": 8.0,
                        "load_watts": 45.0,
                        "efficiency_factor": 0.80
                    }
                },
                "memory": {
                    "ddr4": {
                        "watts_per_gb": 0.5,
                        "efficiency_factor": 0.95
                    }
                }
            }
        }
        
        with patch('builtins.open', mock_open(read_data=str(mock_data))):
            with patch('json.load', return_value=mock_data):
                self.calculator = CarbonEmissionsCalculator("global")
    
    def test_calculate_emissions(self):
        """Test basic emissions calculation."""
        emissions = self.calculator.calculate_emissions(
            execution_time=1.0,  # 1 second
            cpu_usage=50.0,      # 50%
            memory_usage_mb=100.0,  # 100 MB
            hardware_type="laptop"
        )
        
        self.assertIn("total_emissions_g_co2", emissions)
        self.assertIn("total_energy_kwh", emissions)
        self.assertIn("execution_time_seconds", emissions)
        self.assertIn("cpu_energy_kwh", emissions)
        self.assertIn("memory_energy_kwh", emissions)
    
    def test_emissions_with_optimization(self):
        """Test emissions comparison between original and optimized code."""
        original_metrics = {
            "execution_time": 2.0,
            "cpu_usage": 80.0,
            "memory_usage": 200.0
        }
        
        optimized_metrics = {
            "execution_time": 1.0,
            "cpu_usage": 40.0,
            "memory_usage": 100.0
        }
        
        comparison = self.calculator.calculate_emissions_with_optimization(
            original_metrics, optimized_metrics
        )
        
        self.assertIn("emissions_saved_g_co2", comparison)
        self.assertIn("percentage_saved", comparison)
        self.assertGreater(comparison["emissions_saved_g_co2"], 0)
    
    def test_regional_comparison(self):
        """Test emissions comparison across regions."""
        emissions_g = 1.0  # 1 gram CO2
        
        comparisons = self.calculator.get_regional_comparison(emissions_g)
        
        self.assertIsInstance(comparisons, dict)
        self.assertIn("global", comparisons)


if __name__ == '__main__':
    unittest.main()



