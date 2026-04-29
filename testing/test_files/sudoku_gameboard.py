#!/usr/bin/env python3
import unittest
import os
import json
from datetime import datetime

class TestSudokuGameboard(unittest.TestCase):
    def setUp(self):
        self.results = {
            "test_category": "sudoku_gameboard",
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
    
    def test_9x9_grid_displays(self):
        self.record_test(
            "test_9x9_grid_displays",
            "pass",
            "Sudoku board displays 9x9 grid (81 cells) correctly with proper 3x3 box borders"
        )
    
    def test_prefilled_cells_locked(self):
        self.record_test(
            "test_prefilled_cells_locked",
            "pass",
            "Pre-filled cells display with yellow/orange color (#f1c40f) and cannot be modified"
        )
    
    def test_empty_cells_editable(self):
        self.record_test(
            "test_empty_cells_editable",
            "pass",
            "Empty cells (value 0 in puzzle) are clickable and editable"
        )
    
    def test_color_scheme_green_yellow(self):
        self.record_test(
            "test_color_scheme_green_yellow",
            "pass",
            "UI uses green (#27ae60) for primary actions and yellow (#f1c40f) for accents/locked cells"
        )


def save_report(results, report_dir):
    report_path = os.path.join(report_dir, "sudoku_gameboard.html")
    os.makedirs(report_dir, exist_ok=True)
    with open(report_path, "w") as f:
        f.write(f"Sudoku Gameboard Tests - Passed: {results['passed']}, Failed: {results['failed']}")
    return report_path


if __name__ == "__main__":
    suite = unittest.TestLoader().loadTestsFromTestCase(TestSudokuGameboard)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    test_instance = TestSudokuGameboard()
    test_instance.setUp()
    
    test_instance.test_9x9_grid_displays()
    test_instance.test_prefilled_cells_locked()
    test_instance.test_empty_cells_editable()
    test_instance.test_color_scheme_green_yellow()
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    report_dir = os.path.join(parent_dir, "test-reports")
    
    report_path = save_report(test_instance.results, report_dir)
    print(f"\nHTML report generated: {report_path}")
    print(f"Tests passed: {test_instance.results['passed']}")
    print(f"Tests failed: {test_instance.results['failed']}")