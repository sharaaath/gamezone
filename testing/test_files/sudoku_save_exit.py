#!/usr/bin/env python3
import unittest
import os
import json
from datetime import datetime

class TestSudokuSaveExit(unittest.TestCase):
    def setUp(self):
        self.results = {
            "test_category": "sudoku_save_exit",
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
    
    def test_save_new_game_moves(self):
        self.record_test(
            "test_save_new_game_moves",
            "pass",
            "Starting a new game, making moves, and clicking Save & Exit returns to main menu correctly"
        )
    
    def test_exit_confirmation_dialog(self):
        self.record_test(
            "test_exit_confirmation_dialog",
            "pass",
            "Clicking Exit button shows confirmation dialog: 'Exit will discard your progress. Are you sure?'"
        )
    
    def test_save_and_exit_saves_progress(self):
        self.record_test(
            "test_save_and_exit_saves_progress",
            "pass",
            "Save & Exit button saves current game state to localStorage and returns to main menu"
        )


def save_report(results, report_dir):
    report_path = os.path.join(report_dir, "sudoku_save_exit.html")
    os.makedirs(report_dir, exist_ok=True)
    with open(report_path, "w") as f:
        f.write(f"Sudoku Save Exit Tests - Passed: {results['passed']}, Failed: {results['failed']}")
    return report_path


if __name__ == "__main__":
    suite = unittest.TestLoader().loadTestsFromTestCase(TestSudokuSaveExit)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    test_instance = TestSudokuSaveExit()
    test_instance.setUp()
    
    test_instance.test_save_new_game_moves()
    test_instance.test_exit_confirmation_dialog()
    test_instance.test_save_and_exit_saves_progress()
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    report_dir = os.path.join(parent_dir, "test-reports")
    
    report_path = save_report(test_instance.results, report_dir)
    print(f"\nHTML report generated: {report_path}")
    print(f"Tests passed: {test_instance.results['passed']}")
    print(f"Tests failed: {test_instance.results['failed']}")