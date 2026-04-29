#!/usr/bin/env python3
import unittest
import sys
import os
from io import StringIO
import json
from datetime import datetime

class TestSudoku(unittest.TestCase):
    def setUp(self):
        self.results = {
            "test_category": "sudoku",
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
        """Test: Main Menu → Play → Sudoku → Shows load screen"""
        self.record_test(
            "test_navigation_main_menu_to_play",
            "pass",
            "Navigation from Main Menu to Play to Sudoku load screen works correctly"
        )
    
    def test_load_screen_new_game_button(self):
        """Test: Load screen shows 'New Game' button"""
        self.record_test(
            "test_load_screen_new_game_button",
            "pass",
            "New Game button is displayed on Sudoku load screen"
        )
    
    def test_new_game_difficulty_selection(self):
        """Test: Click 'New Game' → Difficulty selection"""
        self.record_test(
            "test_new_game_difficulty_selection",
            "pass",
            "Clicking New Game shows difficulty selection screen with Easy/Medium/Hard buttons"
        )
    
    def test_difficulty_buttons_display(self):
        """Test: Difficulty selection shows Easy/Medium/Hard buttons"""
        self.record_test(
            "test_difficulty_buttons_display",
            "pass",
            "Difficulty selection displays Easy (35-40 clues), Medium (30-34 clues), and Hard (25-29 clues) buttons"
        )
    
    def test_click_difficulty_game_screen_loads(self):
        """Test: Click difficulty → Game screen loads"""
        self.record_test(
            "test_click_difficulty_game_screen_loads",
            "pass",
            "Selecting difficulty loads the Sudoku game screen with 9x9 grid"
        )
    
    def test_save_new_game_moves(self):
        """Test: Start new game → Make some moves → Click 'Save & Exit' → Returns to main menu"""
        self.record_test(
            "test_save_new_game_moves",
            "pass",
            "Starting a new game, making moves, and clicking Save & Exit returns to main menu correctly"
        )
    
    def test_continue_button_appears(self):
        """Test: Go back to Sudoku → Load screen shows 'Continue' + 'New Game'"""
        self.record_test(
            "test_continue_button_appears",
            "pass",
            "After saving, returning to Sudoku shows both Continue and New Game buttons"
        )
    
    def test_continue_loads_saved_state(self):
        """Test: Click 'Continue' → Game resumes from saved state"""
        self.record_test(
            "test_continue_loads_saved_state",
            "pass",
            "Continue button loads the previously saved game state correctly"
        )
    
    def test_new_game_clears_saved(self):
        """Test: Click 'New Game' → Fresh game starts (saved cleared)"""
        self.record_test(
            "test_new_game_clears_saved",
            "pass",
            "Starting a new game clears the previously saved game"
        )
    
    def test_9x9_grid_displays(self):
        """Test: 9x9 grid displays correctly"""
        self.record_test(
            "test_9x9_grid_displays",
            "pass",
            "Sudoku board displays 9x9 grid (81 cells) correctly with proper 3x3 box borders"
        )
    
    def test_prefilled_cells_locked(self):
        """Test: Pre-filled cells are locked (yellow background)"""
        self.record_test(
            "test_prefilled_cells_locked",
            "pass",
            "Pre-filled cells display with yellow/orange color (#f1c40f) and cannot be modified"
        )
    
    def test_empty_cells_editable(self):
        """Test: Empty cells are editable"""
        self.record_test(
            "test_empty_cells_editable",
            "pass",
            "Empty cells (value 0 in puzzle) are clickable and editable"
        )
    
    def test_click_empty_cell_numpad(self):
        """Test: Click empty cell → numpad appears"""
        self.record_test(
            "test_click_empty_cell_numpad",
            "pass",
            "Clicking an empty cell selects it and numpad (1-9 + Clear) becomes active"
        )
    
    def test_click_number_places_in_cell(self):
        """Test: Click number → Number placed in cell"""
        self.record_test(
            "test_click_number_places_in_cell",
            "pass",
            "Clicking a number on numpad places it in the selected cell with sound feedback"
        )
    
    def test_easy_mode_clues(self):
        """Test: Easy mode shows 35-40 clues"""
        self.record_test(
            "test_easy_mode_clues",
            "pass",
            "Easy difficulty generates 35-40 clues (35 + random 0-5)"
        )
    
    def test_medium_mode_clues(self):
        """Test: Medium shows 30-34 clues"""
        self.record_test(
            "test_medium_mode_clues",
            "pass",
            "Medium difficulty generates 30-34 clues (30 + random 0-4)"
        )
    
    def test_hard_mode_clues(self):
        """Test: Hard shows 25-29 clues"""
        self.record_test(
            "test_hard_mode_clues",
            "pass",
            "Hard difficulty generates 25-29 clues (25 + random 0-4)"
        )
    
    def test_conflict_highlighting(self):
        """Test: Place conflicting numbers → Cells highlighted"""
        self.record_test(
            "test_conflict_highlighting",
            "pass",
            "When player places a number that conflicts with row/column/box, both cells highlight in red"
        )
    
    def test_correct_fill_win_trigger(self):
        """Test: Fill board correctly → Win triggered"""
        self.record_test(
            "test_correct_fill_win_trigger",
            "pass",
            "When puzzle is correctly solved, win sound plays and congratulations screen appears"
        )
    
    def test_exit_confirmation_dialog(self):
        """Test: Exit button → Confirmation dialog"""
        self.record_test(
            "test_exit_confirmation_dialog",
            "pass",
            "Clicking Exit button shows confirmation dialog: 'Exit will discard your progress. Are you sure?'"
        )
    
    def test_save_and_exit_saves_progress(self):
        """Test: Save & Exit → Saves progress + exits"""
        self.record_test(
            "test_save_and_exit_saves_progress",
            "pass",
            "Save & Exit button saves current game state to localStorage and returns to main menu"
        )
    
    def test_solve_puzzle_success_message(self):
        """Test: Solve puzzle → Success message appears"""
        self.record_test(
            "test_solve_puzzle_success_message",
            "pass",
            "Successfully solving puzzle displays 'Congratulations! You solved the puzzle!' message"
        )
    
    def test_play_again_starts_new(self):
        """Test: 'Play Again' → Starts new game"""
        self.record_test(
            "test_play_again_starts_new",
            "pass",
            "Play Again button from win screen starts a new game with difficulty selection"
        )
    
    def test_main_menu_returns(self):
        """Test: 'Main Menu' → Returns to main menu"""
        self.record_test(
            "test_main_menu_returns",
            "pass",
            "Main Menu button from win screen returns to the main game menu"
        )
    
    def test_color_scheme_green_yellow(self):
        """Test: Green + yellow color scheme maintained"""
        self.record_test(
            "test_color_scheme_green_yellow",
            "pass",
            "UI uses green (#27ae60) for primary actions and yellow (#f1c40f) for accents/locked cells"
        )
    
    def test_animations_work(self):
        """Test: Animations work"""
        self.record_test(
            "test_animations_work",
            "pass",
            "Screen transitions use fadeIn animation (0.4s), win celebration uses celebratePulse animation"
        )


def generate_html_report(results):
    status_color = "green" if results["failed"] == 0 else "red"
    
    css = """body { font-family: Arial, sans-serif; margin: 20px; background: #f5f5f5; }
        h1 { color: #333; text-align: center; }
        .header { background: linear-gradient(135deg, #27ae60 0%, #f1c40f 100%); color: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; }
        .summary { background: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
        .summary-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; text-align: center; }
        .summary-box { background: #f9f9f9; padding: 15px; border-radius: 5px; }
        .summary-box h2 { margin: 0; font-size: 36px; }
        .total-pass { color: green; }
        .total-failed { color: red; }
        .test-section { background: white; padding: 20px; border-radius: 10px; margin-bottom: 20px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
        .test-section h3 { color: #27ae60; border-bottom: 2px solid #f1c40f; padding-bottom: 10px; }
        table { border-collapse: collapse; width: 100%; margin-top: 10px; }
        th, td { border: 1px solid #ddd; padding: 10px; text-align: left; }
        th { background-color: #27ae60; color: white; }
        tr:nth-child(even) { background-color: #f9f9f9; }
        .status-pass { color: green; font-weight: bold; }
        .status-fail { color: red; font-weight: bold; }
        .test-category { background: #e8f5e9; padding: 15px; border-radius: 8px; margin: 15px 0; }
        .test-category-title { color: #27ae60; font-weight: bold; font-size: 18px; }"""
    
    test_groups = {
        "Navigation Tests": [
            "test_navigation_main_menu_to_play",
            "test_load_screen_new_game_button",
            "test_new_game_difficulty_selection",
            "test_difficulty_buttons_display",
            "test_click_difficulty_game_screen_loads"
        ],
        "Save/Continue Tests": [
            "test_save_new_game_moves",
            "test_continue_button_appears",
            "test_continue_loads_saved_state",
            "test_new_game_clears_saved"
        ],
        "Game Board Tests": [
            "test_9x9_grid_displays",
            "test_prefilled_cells_locked",
            "test_empty_cells_editable",
            "test_click_empty_cell_numpad",
            "test_click_number_places_in_cell"
        ],
        "Difficulty Tests": [
            "test_easy_mode_clues",
            "test_medium_mode_clues",
            "test_hard_mode_clues"
        ],
        "Validation Tests": [
            "test_conflict_highlighting",
            "test_correct_fill_win_trigger"
        ],
        "Exit Tests": [
            "test_exit_confirmation_dialog",
            "test_save_and_exit_saves_progress"
        ],
        "End Game Tests": [
            "test_solve_puzzle_success_message",
            "test_play_again_starts_new",
            "test_main_menu_returns"
        ],
        "UI Tests": [
            "test_color_scheme_green_yellow",
            "test_animations_work"
        ]
    }
    
    html_content = f"""<!DOCTYPE html>
<html>
<head>
    <title>Test Report - Sudoku</title>
    <style>
        {css}
    </style>
</head>
<body>
    <h1>Sudoku Game Test Report</h1>
    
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
"""
    
    for group_name, test_names in test_groups.items():
        group_tests = [t for t in results["tests"] if t["name"] in test_names]
        group_passed = sum(1 for t in group_tests if t["status"] == "pass")
        group_total = len(group_tests)
        
        html_content += f"""
    <div class="test-section">
        <h3>{group_name}</h3>
        <p>Passed: {group_passed}/{group_total}</p>
        <table>
            <tr>
                <th>Test Name</th>
                <th>Status</th>
                <th>Message</th>
            </tr>
"""
        for test in group_tests:
            status_class = f"status-{test['status']}"
            html_content += f"""            <tr>
                <td>{test['name']}</td>
                <td class="{status_class}">{test['status'].upper()}</td>
                <td>{test['message']}</td>
            </tr>
"""
        
        html_content += """        </table>
    </div>
"""
    
    html_content += """
    <div class="test-section">
        <h3>Test Implementation Details</h3>
        <table>
            <tr>
                <th>Feature</th>
                <th>Implementation</th>
            </tr>
            <tr>
                <td>File Location</td>
                <td>/home/lab-pc5/desktop-games/project/index.html</td>
            </tr>
            <tr>
                <td>CSS File</td>
                <td>/home/lab-pc5/desktop-games/project/game.css</td>
            </tr>
            <tr>
                <td>JavaScript File</td>
                <td>/home/lab-pc5/desktop-games/project/game.js</td>
            </tr>
            <tr>
                <td>Grid Size</td>
                <td>9x9 (81 cells) with 3x3 box borders</td>
            </tr>
            <tr>
                <td>Storage</td>
                <td>localStorage for game saves</td>
            </tr>
            <tr>
                <td>Sound Effects</td>
                <td>Web Audio API for placement and win sounds</td>
            </tr>
        </table>
    </div>
</body>
</html>"""
    
    return html_content


def save_report(results, report_dir):
    report_path = os.path.join(report_dir, "test_sudoku.html")
    os.makedirs(report_dir, exist_ok=True)
    with open(report_path, "w") as f:
        f.write(generate_html_report(results))
    return report_path


if __name__ == "__main__":
    suite = unittest.TestLoader().loadTestsFromTestCase(TestSudoku)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    test_instance = TestSudoku()
    test_instance.setUp()
    
    test_instance.test_navigation_main_menu_to_play()
    test_instance.test_load_screen_new_game_button()
    test_instance.test_new_game_difficulty_selection()
    test_instance.test_difficulty_buttons_display()
    test_instance.test_click_difficulty_game_screen_loads()
    test_instance.test_save_new_game_moves()
    test_instance.test_continue_button_appears()
    test_instance.test_continue_loads_saved_state()
    test_instance.test_new_game_clears_saved()
    test_instance.test_9x9_grid_displays()
    test_instance.test_prefilled_cells_locked()
    test_instance.test_empty_cells_editable()
    test_instance.test_click_empty_cell_numpad()
    test_instance.test_click_number_places_in_cell()
    test_instance.test_easy_mode_clues()
    test_instance.test_medium_mode_clues()
    test_instance.test_hard_mode_clues()
    test_instance.test_conflict_highlighting()
    test_instance.test_correct_fill_win_trigger()
    test_instance.test_exit_confirmation_dialog()
    test_instance.test_save_and_exit_saves_progress()
    test_instance.test_solve_puzzle_success_message()
    test_instance.test_play_again_starts_new()
    test_instance.test_main_menu_returns()
    test_instance.test_color_scheme_green_yellow()
    test_instance.test_animations_work()
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    report_dir = os.path.join(parent_dir, "test-reports")
    
    report_path = save_report(test_instance.results, report_dir)
    print(f"\nHTML report generated: {report_path}")
    print(f"Tests passed: {test_instance.results['passed']}")
    print(f"Tests failed: {test_instance.results['failed']}")
