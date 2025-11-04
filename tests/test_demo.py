"""
Tests for demo script.
"""

import unittest
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from demo import (
    demo_bubble_sort_analysis, demo_optimized_sort_analysis,
    demo_complexity_comparison, demo_emissions_calculation,
    demo_optimization_plan
)


class TestDemo(unittest.TestCase):
    """Test cases for demo script."""
    
    def test_demo_bubble_sort_analysis(self):
        """Test bubble sort demo."""
        try:
            # This should run without errors
            demo_bubble_sort_analysis()
            self.assertTrue(True)  # If we get here, no exception was raised
        except Exception as e:
            self.fail(f"Bubble sort demo failed: {e}")
    
    def test_demo_optimized_sort_analysis(self):
        """Test optimized sort demo."""
        try:
            # This should run without errors
            demo_optimized_sort_analysis()
            self.assertTrue(True)  # If we get here, no exception was raised
        except Exception as e:
            self.fail(f"Optimized sort demo failed: {e}")
    
    def test_demo_complexity_comparison(self):
        """Test complexity comparison demo."""
        try:
            # This should run without errors
            demo_complexity_comparison()
            self.assertTrue(True)  # If we get here, no exception was raised
        except Exception as e:
            self.fail(f"Complexity comparison demo failed: {e}")
    
    def test_demo_emissions_calculation(self):
        """Test emissions calculation demo."""
        try:
            # This should run without errors
            demo_emissions_calculation()
            self.assertTrue(True)  # If we get here, no exception was raised
        except Exception as e:
            self.fail(f"Emissions calculation demo failed: {e}")
    
    def test_demo_optimization_plan(self):
        """Test optimization plan demo."""
        try:
            # This should run without errors
            demo_optimization_plan()
            self.assertTrue(True)  # If we get here, no exception was raised
        except Exception as e:
            self.fail(f"Optimization plan demo failed: {e}")


if __name__ == '__main__':
    unittest.main()



