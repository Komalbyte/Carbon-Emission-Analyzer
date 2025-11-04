"""
Tests for code optimizer module.
"""

import unittest
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.optimizer import CodeOptimizer


class TestCodeOptimizer(unittest.TestCase):
    """Test cases for CodeOptimizer class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.optimizer = CodeOptimizer()
    
    def test_optimization_patterns_initialization(self):
        """Test that optimization patterns are properly initialized."""
        self.assertIn("bubble_sort", self.optimizer.optimization_patterns)
        self.assertIn("nested_loops", self.optimizer.optimization_patterns)
        self.assertIn("recursive_fibonacci", self.optimizer.optimization_patterns)
    
    def test_code_examples_initialization(self):
        """Test that code examples are properly initialized."""
        self.assertIn("bubble_sort", self.optimizer.code_examples)
        self.assertIn("nested_loops", self.optimizer.code_examples)
        self.assertIn("recursive_fibonacci", self.optimizer.code_examples)
    
    def test_analyze_optimization_potential(self):
        """Test optimization potential analysis."""
        analysis_results = {
            "pattern_analysis": {
                "bubble_sort_detected": True,
                "nested_loops_detected": False,
                "recursive_fibonacci_detected": False
            },
            "algorithm_analysis": {},
            "optimization_score": 60
        }
        
        optimization_analysis = self.optimizer.analyze_optimization_potential(analysis_results)
        
        self.assertIn("overall_potential", optimization_analysis)
        self.assertIn("estimated_emissions_reduction", optimization_analysis)
        self.assertIn("priority_areas", optimization_analysis)
        self.assertIn("quick_wins", optimization_analysis)
    
    def test_generate_optimization_plan(self):
        """Test optimization plan generation."""
        analysis_results = {
            "pattern_analysis": {
                "bubble_sort_detected": True,
                "nested_loops_detected": False
            },
            "algorithm_analysis": {},
            "optimization_score": 60
        }
        
        plan = self.optimizer.generate_optimization_plan(analysis_results)
        
        self.assertIn("summary", plan)
        self.assertIn("phases", plan)
        self.assertIn("timeline", plan)
        self.assertIn("resources_needed", plan)
        self.assertIn("success_metrics", plan)
    
    def test_assess_implementation_difficulty(self):
        """Test implementation difficulty assessment."""
        difficulty = self.optimizer._assess_implementation_difficulty("bubble_sort")
        self.assertEqual(difficulty, "Easy")
        
        difficulty = self.optimizer._assess_implementation_difficulty("nested_loops")
        self.assertEqual(difficulty, "Medium")
    
    def test_estimate_time_savings(self):
        """Test time savings estimation."""
        savings = self.optimizer._estimate_time_savings("bubble_sort")
        self.assertIn("10-100x faster", savings)
        
        savings = self.optimizer._estimate_time_savings("nested_loops")
        self.assertIn("3-10x faster", savings)


if __name__ == '__main__':
    unittest.main()
