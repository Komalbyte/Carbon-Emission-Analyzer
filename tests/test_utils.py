"""
Tests for utility modules.
"""

import unittest
import sys
import os

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from utils.report_generator import ReportGenerator


class TestReportGenerator(unittest.TestCase):
    """Test cases for ReportGenerator class."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.report_generator = ReportGenerator()
        self.sample_analysis = {
            "optimization_score": 75,
            "estimated_emissions_multiplier": 1.5,
            "code_metrics": {
                "function_count": 3,
                "loop_count": 2
            },
            "pattern_analysis": {
                "bubble_sort_detected": True,
                "nested_loops_detected": False
            }
        }
    
    def test_csv_report_generation(self):
        """Test CSV report generation."""
        try:
            output_path = self.report_generator.generate_csv_report(
                self.sample_analysis, "test_report.csv"
            )
            self.assertTrue(os.path.exists(output_path))
            
            # Clean up
            os.remove(output_path)
            
        except Exception as e:
            self.fail(f"CSV report generation failed: {e}")
    
    def test_json_report_generation(self):
        """Test JSON report generation."""
        try:
            output_path = self.report_generator.generate_json_report(
                self.sample_analysis, "test_report.json"
            )
            self.assertTrue(os.path.exists(output_path))
            
            # Clean up
            os.remove(output_path)
            
        except Exception as e:
            self.fail(f"JSON report generation failed: {e}")


if __name__ == '__main__':
    unittest.main()



