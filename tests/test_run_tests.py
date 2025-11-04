"""
Tests for test runner script.
"""

import unittest
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from run_tests import run_tests, run_demo


class TestRunTests(unittest.TestCase):
    """Test cases for test runner script."""
    
    def test_run_tests_function_exists(self):
        """Test that run_tests function exists."""
        self.assertTrue(callable(run_tests))
    
    def test_run_demo_function_exists(self):
        """Test that run_demo function exists."""
        self.assertTrue(callable(run_demo))


if __name__ == '__main__':
    unittest.main()



