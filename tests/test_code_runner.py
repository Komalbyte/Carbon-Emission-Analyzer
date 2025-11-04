"""
Tests for safe code runner module.
"""

import unittest
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.code_runner import SafeCodeRunner


class TestSafeCodeRunner(unittest.TestCase):
    """Test cases for SafeCodeRunner class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.runner = SafeCodeRunner(timeout=5, max_memory_mb=100)
    
    def test_runner_initialization(self):
        """Test that runner initializes correctly."""
        self.assertEqual(self.runner.timeout, 5)
        self.assertEqual(self.runner.max_memory_mb, 100)
        self.assertIsInstance(self.runner.forbidden_modules, set)
    
    def test_code_validation_safe(self):
        """Test validation of safe code."""
        safe_code = "print('Hello, World!')"
        validation = self.runner._validate_code(safe_code)
        
        self.assertTrue(validation["is_safe"])
        self.assertEqual(validation["reason"], "Code passed validation")
    
    def test_code_validation_forbidden_import(self):
        """Test validation of code with forbidden imports."""
        unsafe_code = "import os\nprint('Hello')"
        validation = self.runner._validate_code(unsafe_code)
        
        self.assertFalse(validation["is_safe"])
        self.assertIn("Forbidden module import", validation["reason"])
    
    def test_code_validation_dangerous_operation(self):
        """Test validation of code with dangerous operations."""
        unsafe_code = "eval('print(42)')"
        validation = self.runner._validate_code(unsafe_code)
        
        self.assertFalse(validation["is_safe"])
        self.assertIn("Potentially dangerous operation", validation["reason"])
    
    def test_code_validation_infinite_loop(self):
        """Test validation of code with potential infinite loops."""
        unsafe_code = "while True:\n    pass"
        validation = self.runner._validate_code(unsafe_code)
        
        self.assertFalse(validation["is_safe"])
        self.assertIn("Potential infinite loop", validation["reason"])
    
    def test_code_validation_excessive_functions(self):
        """Test validation of code with too many function definitions."""
        unsafe_code = "\n".join([f"def func{i}(): pass" for i in range(15)])
        validation = self.runner._validate_code(unsafe_code)
        
        self.assertFalse(validation["is_safe"])
        self.assertIn("Too many function definitions", validation["reason"])


if __name__ == '__main__':
    unittest.main()



