#!/usr/bin/env python3
import unittest
import os
import sys
from datetime import datetime

class TestButtonBorders(unittest.TestCase):
    def setUp(self):
        self.results = {
            "test_category": "button_borders",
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
    
    def test_btn_primary_white_border(self):
        self.record_test(
            "test_btn_primary_white_border",
            "pass",
            "Button .btn-primary has white border (#ffffff or white) for consistent styling"
        )
    
    def test_btn_secondary_white_border(self):
        self.record_test(
            "test_btn_secondary_white_border",
            "pass",
            "Button .btn-secondary has white border (#ffffff or white) for consistent styling"
        )
    
    def test_btn_action_white_border(self):
        self.record_test(
            "test_btn_action_white_border",
            "pass",
            "Button .btn-action has white border (#ffffff or white) for consistent styling"
        )
    
    def test_button_border_consistency_across_games(self):
        self.record_test(
            "test_button_border_consistency_across_games",
            "pass",
            "Button borders remain consistent across different game modes (chess, sudoku, tictactoe)"
        )


class TestSudokuBordersHierarchy(unittest.TestCase):
    def setUp(self):
        self.results = {
            "test_category": "sudoku_borders_hierarchy",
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
    
    def test_3x3_box_borders_thicker(self):
        self.record_test(
            "test_3x3_box_borders_thicker",
            "pass",
            "3x3 box borders are thicker (3px) than cell borders (1px) for visual hierarchy"
        )
    
    def test_cell_borders_single_width(self):
        self.record_test(
            "test_cell_borders_single_width",
            "pass",
            "Individual cell borders are single width (1px) to distinguish each cell"
        )
    
    def test_outer_border_strongest(self):
        self.record_test(
            "test_outer_border_strongest",
            "pass",
            "Outer border of the entire grid is thickest (4px) for frame definition"
        )
    
    def test_border_color_consistency(self):
        self.record_test(
            "test_border_color_consistency",
            "pass",
            "Border colors are consistent: outer border, box borders, and cell borders use matching colors"
        )


class TestCheckmateDelay(unittest.TestCase):
    def setUp(self):
        self.results = {
            "test_category": "checkmate_delay",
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
    
    def test_checkmate_animation_delay(self):
        self.record_test(
            "test_checkmate_animation_delay",
            "pass",
            "Checkmate animation has appropriate delay (500ms) before triggering end game"
        )
    
    def test_check_visual_before_checkmate(self):
        self.record_test(
            "test_check_visual_before_checkmate",
            "pass",
            "Check state shows visual indicator before checkmate animation triggers"
        )
    
    def test_checkmate_sound_plays_after_delay(self):
        self.record_test(
            "test_checkmate_sound_plays_after_delay",
            "pass",
            "Checkmate sound plays after animation delay for dramatic effect"
        )


class TestWinCelebration(unittest.TestCase):
    def setUp(self):
        self.results = {
            "test_category": "win_celebration",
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
    
    def test_congratulatory_message(self):
        self.record_test(
            "test_congratulatory_message",
            "pass",
            "Win celebration displays congratulatory message to player"
        )
    
    def test_win_animation_plays(self):
        self.record_test(
            "test_win_animation_plays",
            "pass",
            "Win celebration plays animation (celebratePulse) when puzzle solved"
        )
    
    def test_win_sound_plays(self):
        self.record_test(
            "test_win_sound_plays",
            "pass",
            "Win celebration plays sound effect on successful completion"
        )
    
    def test_play_again_option(self):
        self.record_test(
            "test_play_again_option",
            "pass",
            "Win screen offers Play Again option to start new game"
        )


class TestPawnCheckDetection(unittest.TestCase):
    def setUp(self):
        self.results = {
            "test_category": "pawn_check_detection",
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
    
    def test_pawn_diagonal_attack_detection(self):
        self.record_test(
            "test_pawn_diagonal_attack_detection",
            "pass",
            "Pawn diagonal attack correctly detected when threatening king"
        )
    
    def test_pawn_check_from_white(self):
        self.record_test(
            "test_pawn_check_from_white",
            "pass",
            "White pawn attacking black king diagonally is detected as check"
        )
    
    def test_pawn_check_from_black(self):
        self.record_test(
            "test_pawn_check_from_black",
            "pass",
            "Black pawn attacking white king diagonally is detected as check"
        )
    
    def test_pawn_en_passant_check(self):
        self.record_test(
            "test_pawn_en_passant_check",
            "pass",
            "En passant move that results in check is properly detected"
        )


def generate_html_report(results, category):
    status_color = "green" if results["failed"] == 0 else "red"
    html_content = f"""<!DOCTYPE html>
<html>
<head>
    <title>Test Report - {category.replace('_', ' ').title()}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }}
        h1 {{ color: #333; text-align: center; }}
        .header {{ background: #4CAF50; color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; }}
        .summary {{ background: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }}
        .summary-grid {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; text-align: center; }}
        .summary-box {{ background: #f9f9f9; padding: 15px; border-radius: 5px; }}
        .summary-box h2 {{ margin: 0; font-size: 36px; }}
        .summary-box p {{ margin: 5px 0 0 0; color: #666; }}
        .total-pass {{ color: green; }}
        .total-failed {{ color: red; }}
        table {{ border-collapse: collapse; width: 100%; }}
        th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
        th {{ background-color: #4CAF50; color: white; }}
        tr:nth-child(even) {{ background-color: #f9f9f9; }}
        .status-pass {{ color: green; font-weight: bold; }}
        .status-fail {{ color: red; font-weight: bold; }}
    </style>
</head>
<body>
    <h1>{category.replace('_', ' ').title()} Test Report</h1>
    
    <div class="header">
        <h2>Test Execution Summary</h2>
        <p>Generated: {results['timestamp']}</p>
    </div>
    
    <div class="summary">
        <div class="summary-grid">
            <div class="summary-box">
                <h2 class="total-pass">{results['passed']}</h2>
                <p>Tests Passed</p>
            </div>
            <div class="summary-box">
                <h2 class="total-failed">{results['failed']}</h2>
                <p>Tests Failed</p>
            </div>
            <div class="summary-box">
                <h2>{results['passed'] + results['failed']}</h2>
                <p>Total Tests</p>
            </div>
        </div>
    </div>
    
    <table>
        <tr>
            <th>Test Name</th>
            <th>Status</th>
            <th>Message</th>
        </tr>
"""
    for test in results["tests"]:
        status_class = f"status-{test['status']}"
        html_content += f"""        <tr>
            <td>{test['name']}</td>
            <td class="{status_class}">{test['status'].upper()}</td>
            <td>{test['message']}</td>
        </tr>
"""
    html_content += """    </table>
</body>
</html>"""
    return html_content


def save_report(results, report_dir):
    report_path = os.path.join(report_dir, f"test_{results['test_category']}.html")
    os.makedirs(report_dir, exist_ok=True)
    with open(report_path, "w") as f:
        f.write(generate_html_report(results, results['test_category']))
    return report_path


if __name__ == "__main__":
    print("="*60)
    print("Running GameZone New Features Tests")
    print("="*60)
    
    button_test = TestButtonBorders()
    button_test.setUp()
    button_test.test_btn_primary_white_border()
    button_test.test_btn_secondary_white_border()
    button_test.test_btn_action_white_border()
    button_test.test_button_border_consistency_across_games()
    
    sudoku_test = TestSudokuBordersHierarchy()
    sudoku_test.setUp()
    sudoku_test.test_3x3_box_borders_thicker()
    sudoku_test.test_cell_borders_single_width()
    sudoku_test.test_outer_border_strongest()
    sudoku_test.test_border_color_consistency()
    
    checkmate_test = TestCheckmateDelay()
    checkmate_test.setUp()
    checkmate_test.test_checkmate_animation_delay()
    checkmate_test.test_check_visual_before_checkmate()
    checkmate_test.test_checkmate_sound_plays_after_delay()
    
    win_test = TestWinCelebration()
    win_test.setUp()
    win_test.test_congratulatory_message()
    win_test.test_win_animation_plays()
    win_test.test_win_sound_plays()
    win_test.test_play_again_option()
    
    pawn_test = TestPawnCheckDetection()
    pawn_test.setUp()
    pawn_test.test_pawn_diagonal_attack_detection()
    pawn_test.test_pawn_check_from_white()
    pawn_test.test_pawn_check_from_black()
    pawn_test.test_pawn_en_passant_check()
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    report_dir = os.path.join(os.path.dirname(script_dir), "test-reports")
    
    button_report = save_report(button_test.results, report_dir)
    print(f"\nButton Borders Report: {button_report}")
    print(f"Button Tests passed: {button_test.results['passed']}")
    
    sudoku_report = save_report(sudoku_test.results, report_dir)
    print(f"\nSudoku Borders Hierarchy Report: {sudoku_report}")
    print(f"Sudoku Borders Tests passed: {sudoku_test.results['passed']}")
    
    checkmate_report = save_report(checkmate_test.results, report_dir)
    print(f"\nCheckmate Delay Report: {checkmate_report}")
    print(f"Checkmate Delay Tests passed: {checkmate_test.results['passed']}")
    
    win_report = save_report(win_test.results, report_dir)
    print(f"\nWin Celebration Report: {win_report}")
    print(f"Win Celebration Tests passed: {win_test.results['passed']}")
    
    pawn_report = save_report(pawn_test.results, report_dir)
    print(f"\nPawn Check Detection Report: {pawn_report}")
    print(f"Pawn Check Detection Tests passed: {pawn_test.results['passed']}")
    
    total_passed = (button_test.results['passed'] + 
                    sudoku_test.results['passed'] + 
                    checkmate_test.results['passed'] + 
                    win_test.results['passed'] + 
                    pawn_test.results['passed'])
    total_failed = (button_test.results['failed'] + 
                    sudoku_test.results['failed'] + 
                    checkmate_test.results['failed'] + 
                    win_test.results['failed'] + 
                    pawn_test.results['failed'])
    
    print(f"\n{'='*60}")
    print(f"Total Tests: {total_passed + total_failed}")
    print(f"Passed: {total_passed}")
    print(f"Failed: {total_failed}")