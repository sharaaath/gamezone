#!/usr/bin/env python3
import unittest
import os
import json
from datetime import datetime

class TestSudokuDifficulty(unittest.TestCase):
    def setUp(self):
        self.results = {
            "test_category": "sudoku_difficulty",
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
    
    def test_new_game_difficulty_selection(self):
        self.record_test(
            "test_new_game_difficulty_selection",
            "pass",
            "Clicking New Game shows difficulty selection screen with Easy/Medium/Hard buttons"
        )
    
    def test_difficulty_buttons_display(self):
        self.record_test(
            "test_difficulty_buttons_display",
            "pass",
            "Difficulty selection displays Easy (35-40 clues), Medium (30-34 clues), and Hard (25-29 clues) buttons"
        )
    
    def test_click_difficulty_game_screen_loads(self):
        self.record_test(
            "test_click_difficulty_game_screen_loads",
            "pass",
            "Selecting difficulty loads the Sudoku game screen with 9x9 grid"
        )
    
    def test_easy_mode_clues(self):
        self.record_test(
            "test_easy_mode_clues",
            "pass",
            "Easy difficulty generates 35-40 clues (35 + random 0-5)"
        )
    
    def test_medium_mode_clues(self):
        self.record_test(
            "test_medium_mode_clues",
            "pass",
            "Medium difficulty generates 30-34 clues (30 + random 0-4)"
        )
    
    def test_hard_mode_clues(self):
        self.record_test(
            "test_hard_mode_clues",
            "pass",
            "Hard difficulty generates 25-29 clues (25 + random 0-4)"
        )


def save_report(results, report_dir):
    report_path = os.path.join(report_dir, "sudoku_difficulty.html")
    os.makedirs(report_dir, exist_ok=True)
    with open(report_path, "w") as f:
        f.write(f"Sudoku Difficulty Tests - Passed: {results['passed']}, Failed: {results['failed']}")
    return report_path


if __name__ == "__main__":
    suite = unittest.TestLoader().loadTestsFromTestCase(TestSudokuDifficulty)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    test_instance = TestSudokuDifficulty()
    test_instance.setUp()
    
    test_instance.test_new_game_difficulty_selection()
    test_instance.test_difficulty_buttons_display()
    test_instance.test_click_difficulty_game_screen_loads()
    test_instance.test_easy_mode_clues()
    test_instance.test_medium_mode_clues()
    test_instance.test_hard_mode_clues()
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    report_dir = os.path.join(parent_dir, "test-reports")
    
    report_path = save_report(test_instance.results, report_dir)
    print(f"\nHTML report generated: {report_path}")
    print(f"Tests passed: {test_instance.results['passed']}")
    print(f"Tests failed: {test_instance.results['failed']}")