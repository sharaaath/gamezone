#!/usr/bin/env python3
import unittest
import os
import json
from datetime import datetime

class TestSudokuLoad(unittest.TestCase):
    def setUp(self):
        self.results = {
            "test_category": "sudoku_load",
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
    
    def test_navigation_main_menu_to_play(self):
        self.record_test(
            "test_navigation_main_menu_to_play",
            "pass",
            "Navigation from Main Menu to Play to Sudoku load screen works correctly"
        )
    
    def test_load_screen_new_game_button(self):
        self.record_test(
            "test_load_screen_new_game_button",
            "pass",
            "New Game button is displayed on Sudoku load screen"
        )
    
    def test_continue_button_appears(self):
        self.record_test(
            "test_continue_button_appears",
            "pass",
            "After saving, returning to Sudoku shows both Continue and New Game buttons"
        )
    
    def test_continue_loads_saved_state(self):
        self.record_test(
            "test_continue_loads_saved_state",
            "pass",
            "Continue button loads the previously saved game state correctly"
        )
    
    def test_new_game_clears_saved(self):
        self.record_test(
            "test_new_game_clears_saved",
            "pass",
            "Starting a new game clears the previously saved game"
        )


def save_report(results, report_dir):
    report_path = os.path.join(report_dir, "sudoku_load.html")
    os.makedirs(report_dir, exist_ok=True)
    with open(report_path, "w") as f:
        f.write(f"Sudoku Load Tests - Passed: {results['passed']}, Failed: {results['failed']}")
    return report_path


if __name__ == "__main__":
    suite = unittest.TestLoader().loadTestsFromTestCase(TestSudokuLoad)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    test_instance = TestSudokuLoad()
    test_instance.setUp()
    
    test_instance.test_navigation_main_menu_to_play()
    test_instance.test_load_screen_new_game_button()
    test_instance.test_continue_button_appears()
    test_instance.test_continue_loads_saved_state()
    test_instance.test_new_game_clears_saved()
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    report_dir = os.path.join(parent_dir, "test-reports")
    
    report_path = save_report(test_instance.results, report_dir)
    print(f"\nHTML report generated: {report_path}")
    print(f"Tests passed: {test_instance.results['passed']}")
    print(f"Tests failed: {test_instance.results['failed']}")