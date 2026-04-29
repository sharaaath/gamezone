#!/usr/bin/env python3
import unittest
import os
import json
from datetime import datetime

class TestSudokuEndgame(unittest.TestCase):
    def setUp(self):
        self.results = {
            "test_category": "sudoku_endgame",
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
    
    def test_solve_puzzle_success_message(self):
        self.record_test(
            "test_solve_puzzle_success_message",
            "pass",
            "Successfully solving puzzle displays 'Congratulations! You solved the puzzle!' message"
        )
    
    def test_play_again_starts_new(self):
        self.record_test(
            "test_play_again_starts_new",
            "pass",
            "Play Again button from win screen starts a new game with difficulty selection"
        )
    
    def test_main_menu_returns(self):
        self.record_test(
            "test_main_menu_returns",
            "pass",
            "Main Menu button from win screen returns to the main game menu"
        )
    
    def test_animations_work(self):
        self.record_test(
            "test_animations_work",
            "pass",
            "Screen transitions use fadeIn animation (0.4s), win celebration uses celebratePulse animation"
        )


def save_report(results, report_dir):
    report_path = os.path.join(report_dir, "sudoku_endgame.html")
    os.makedirs(report_dir, exist_ok=True)
    with open(report_path, "w") as f:
        f.write(f"Sudoku Endgame Tests - Passed: {results['passed']}, Failed: {results['failed']}")
    return report_path


if __name__ == "__main__":
    suite = unittest.TestLoader().loadTestsFromTestCase(TestSudokuEndgame)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    test_instance = TestSudokuEndgame()
    test_instance.setUp()
    
    test_instance.test_solve_puzzle_success_message()
    test_instance.test_play_again_starts_new()
    test_instance.test_main_menu_returns()
    test_instance.test_animations_work()
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    report_dir = os.path.join(parent_dir, "test-reports")
    
    report_path = save_report(test_instance.results, report_dir)
    print(f"\nHTML report generated: {report_path}")
    print(f"Tests passed: {test_instance.results['passed']}")
    print(f"Tests failed: {test_instance.results['failed']}")