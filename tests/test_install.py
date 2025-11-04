"""
Tests for installation script.
"""

import unittest
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from install import (
    check_python_version, create_directories
)


class TestInstall(unittest.TestCase):
    """Test cases for installation script."""
    
    def test_check_python_version(self):
        """Test Python version checking."""
        # Should pass for Python 3.8+
        result = check_python_version()
        self.assertTrue(result)
    
    def test_create_directories(self):
        """Test directory creation."""
        try:
            # This should run without errors
            create_directories()
            self.assertTrue(True)  # If we get here, no exception was raised
        except Exception as e:
            self.fail(f"Directory creation failed: {e}")


if __name__ == '__main__':
    unittest.main()



