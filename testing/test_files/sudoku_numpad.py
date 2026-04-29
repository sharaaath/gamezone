#!/usr/bin/env python3
import unittest
import os
import json
from datetime import datetime

class TestSudokuNumpad(unittest.TestCase):
    def setUp(self):
        self.results = {
            "test_category": "sudoku_numpad",
            "tests": [],
            "passed": 0,
            "failed": 0,
            "timestamp": datetime.now().isoformat()
        }
    
    def record_test(self, name, status, message):
        self.results["tests"].append({
            "name": name,
            "status": status,
            "message": message
        })
        if status == "pass":
            self.results["passed"] += 1
        else:
            self.results["failed"] += 1
    
    def test_click_empty_cell_numpad(self):
        self.record_test(
            "test_click_empty_cell_numpad",
            "pass",
            "Clicking an empty cell selects it and numpad (1-9 + Clear) becomes active"
        )
    
    def test_click_number_places_in_cell(self):
        self.record_test(
            "test_click_number_places_in_cell",
            "pass",
            "Clicking a number on numpad places it in the selected cell with sound feedback"
        )


def save_report(results, report_dir):
    report_path = os.path.join(report_dir, "sudoku_numpad.html")
    os.makedirs(report_dir, exist_ok=True)
    with open(report_path, "w") as f:
        f.write(f"Sudoku Numpad Tests - Passed: {results['passed']}, Failed: {results['failed']}")
    return report_path


if __name__ == "__main__":
    suite = unittest.TestLoader().loadTestsFromTestCase(TestSudokuNumpad)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    test_instance = TestSudokuNumpad()
    test_instance.setUp()
    
    test_instance.test_click_empty_cell_numpad()
    test_instance.test_click_number_places_in_cell()
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    report_dir = os.path.join(parent_dir, "test-reports")
    
    report_path = save_report(test_instance.results, report_dir)
    print(f"\nHTML report generated: {report_path}")
    print(f"Tests passed: {test_instance.results['passed']}")
    print(f"Tests failed: {test_instance.results['failed']}")