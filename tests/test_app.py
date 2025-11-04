"""
Tests for main Streamlit application.
"""

import unittest
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import (
    get_example_code, perform_code_analysis
)


class TestApp(unittest.TestCase):
    """Test cases for main application."""
    
    def test_get_example_code(self):
        """Test getting example code."""
        # Test bubble sort example
        bubble_sort_code = get_example_code("Bubble Sort")
        self.assertIn("def bubble_sort", bubble_sort_code)
        self.assertIn("for i in range", bubble_sort_code)
        self.assertIn("for j in range", bubble_sort_code)
        
        # Test nested loops example
        nested_loops_code = get_example_code("Nested Loops")
        self.assertIn("def matrix_multiply", nested_loops_code)
        self.assertIn("for i in range", nested_loops_code)
        self.assertIn("for j in range", nested_loops_code)
        
        # Test recursive fibonacci example
        fibonacci_code = get_example_code("Recursive Fibonacci")
        self.assertIn("def fibonacci", fibonacci_code)
        self.assertIn("return fibonacci", fibonacci_code)
        
        # Test custom code (should return empty string)
        custom_code = get_example_code("Custom Code")
        self.assertEqual(custom_code, "")
    
    def test_perform_code_analysis(self):
        """Test code analysis functionality."""
        # Simple code for testing
        test_code = """
def simple_function():
    return 42
"""
        
        # Test with profiling enabled
        results = perform_code_analysis(
            test_code, "global", "laptop", True, True
        )
        
        self.assertIn("syntax_valid", results)
        self.assertIn("optimization_score", results)
        self.assertIn("estimated_emissions_multiplier", results)
        self.assertIn("code_metrics", results)
        self.assertIn("pattern_analysis", results)
        self.assertIn("algorithm_analysis", results)
        
        # Test with profiling disabled
        results_no_profiling = perform_code_analysis(
            test_code, "global", "laptop", False, True
        )
        
        self.assertIn("syntax_valid", results_no_profiling)
        self.assertIn("optimization_score", results_no_profiling)
        self.assertNotIn("profiling_results", results_no_profiling)
        
        # Test with optimization disabled
        results_no_optimization = perform_code_analysis(
            test_code, "global", "laptop", True, False
        )
        
        self.assertIn("syntax_valid", results_no_optimization)
        self.assertIn("profiling_results", results_no_optimization)
        self.assertNotIn("optimization_analysis", results_no_optimization)


if __name__ == '__main__':
    unittest.main()



