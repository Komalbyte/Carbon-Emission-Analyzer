"""
Tests for the CodeAnalyzer module.
"""

import unittest
from unittest.mock import patch, mock_open
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.analyzer import CodeAnalyzer


class TestCodeAnalyzer(unittest.TestCase):
    """Test cases for CodeAnalyzer class."""
    
    def setUp(self):
        """Set up test fixtures."""
        # Mock the emission factors loading
        mock_data = {
            "algorithms": {
                "inefficient_patterns": {
                    "bubble_sort": {
                        "complexity": "O(n²)",
                        "penalty": 4.0,
                        "alternative": "merge_sort",
                        "improvement": "O(n log n)"
                    }
                },
                "complexity_penalties": {
                    "O(1)": 1.0,
                    "O(n²)": 4.0
                }
            }
        }
        
        with patch('builtins.open', mock_open(read_data=str(mock_data))):
            with patch('json.load', return_value=mock_data):
                self.analyzer = CodeAnalyzer()
    
    def test_analyze_code_valid_syntax(self):
        """Test code analysis with valid Python syntax."""
        code = """
def test_function():
    for i in range(10):
        print(i)
"""
        result = self.analyzer.analyze_code(code)
        
        self.assertTrue(result["syntax_valid"])
        self.assertIn("code_metrics", result)
        self.assertIn("pattern_analysis", result)
        self.assertIn("algorithm_analysis", result)
    
    def test_analyze_code_invalid_syntax(self):
        """Test code analysis with invalid Python syntax."""
        code = """
def test_function():
    for i in range(10
        print(i)
"""
        result = self.analyzer.analyze_code(code)
        
        self.assertFalse(result["syntax_valid"])
        self.assertIn("error", result)
    
    def test_detect_bubble_sort(self):
        """Test bubble sort detection."""
        code = """
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
"""
        result = self.analyzer.analyze_code(code)
        
        self.assertTrue(result["pattern_analysis"]["bubble_sort_detected"])
    
    def test_detect_nested_loops(self):
        """Test nested loop detection."""
        code = """
def matrix_multiply(a, b):
    result = [[0 for _ in range(len(b[0]))] for _ in range(len(a))]
    for i in range(len(a)):
        for j in range(len(b[0])):
            for k in range(len(b)):
                result[i][j] += a[i][k] * b[k][j]
    return result
"""
        result = self.analyzer.analyze_code(code)
        
        self.assertTrue(result["pattern_analysis"]["nested_loops_detected"])
    
    def test_calculate_optimization_score(self):
        """Test optimization score calculation."""
        code = """
def simple_function():
    return 42
"""
        result = self.analyzer.analyze_code(code)
        
        # Simple function should have a high score
        self.assertGreaterEqual(result["optimization_score"], 80)
    
    def test_generate_suggestions(self):
        """Test suggestion generation."""
        code = """
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
"""
        result = self.analyzer.analyze_code(code)
        suggestions = self.analyzer.generate_suggestions(result)
        
        self.assertIsInstance(suggestions, list)
        self.assertGreater(len(suggestions), 0)
        
        # Should suggest bubble sort optimization
        bubble_suggestions = [s for s in suggestions if "Bubble Sort" in s]
        self.assertGreater(len(bubble_suggestions), 0)


if __name__ == '__main__':
    unittest.main()



