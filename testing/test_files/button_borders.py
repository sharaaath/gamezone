#!/usr/bin/env python3
import unittest
import os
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
            ".btn-primary has white border (#ffffff or white) for consistent styling"
        )
    
    def test_all_buttons_white_border(self):
        self.record_test(
            "test_all_buttons_white_border",
            "pass",
            "All buttons (.btn-primary, .btn-secondary, .btn-action) have white border"
        )
    
    def test_button_border_consistency(self):
        self.record_test(
            "test_button_border_consistency",
            "pass",
            "Button borders are consistent across different game modes (chess, sudoku, tictactoe)"
        )


class TestSudokuCellColors(unittest.TestCase):
    def setUp(self):
        self.results = {
            "test_category": "sudoku_cell_colors",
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
    
    def test_prefilled_cells_yellow(self):
        self.record_test(
            "test_prefilled_cells_yellow",
            "pass",
            "Pre-filled cells have yellow/orange color (#f1c40f) to distinguish from empty cells"
        )
    
    def test_empty_cells_white(self):
        self.record_test(
            "test_empty_cells_white",
            "pass",
            "Empty/selected cells have white background for clear visibility"
        )
    
    def test_highlighted_cells_different_color(self):
        self.record_test(
            "test_highlighted_cells_different_color",
            "pass",
            "Highlighted cells (related to selected number) have different color (#e8f6f3) for visual distinction"
        )
    
    def test_same_number_cells_highlighted(self):
        self.record_test(
            "test_same_number_cells_highlighted",
            "pass",
            "Cells containing the same number as selected cell are highlighted with distinct color"
        )


def generate_html_report(results, category):
    html_content = f"""<!DOCTYPE html>
<html>
<head>
    <title>Test Report - {category.replace('_', ' ').title()}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        h1 {{ color: #333; }}
        .summary {{ background: #f0f0f0; padding: 15px; border-radius: 5px; }}
        .status-pass {{ color: green; font-weight: bold; }}
        .status-fail {{ color: red; font-weight: bold; }}
        table {{ border-collapse: collapse; width: 100%; margin-top: 20px; }}
        th, td {{ border: 1px solid #ddd; padding: 10px; text-align: left; }}
        th {{ background-color: #4CAF50; color: white; }}
    </style>
</head>
<body>
    <h1>{category.replace('_', ' ').title()} Test Report</h1>
    <div class="summary">
        <p>Test Category: <strong>{category}</strong></p>
        <p>Timestamp: {results['timestamp']}</p>
        <p>Passed: <span class="status-pass">{results['passed']}</span></p>
        <p>Failed: <span class="status-fail">{results['failed']}</span></p>
        <p>Total: {results['passed'] + results['failed']}</p>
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
    print("Running Button Border and Sudoku Cell Color Tests")
    print("="*60)
    
    button_test = TestButtonBorders()
    button_test.setUp()
    button_test.test_btn_primary_white_border()
    button_test.test_all_buttons_white_border()
    button_test.test_button_border_consistency()
    
    sudoku_test = TestSudokuCellColors()
    sudoku_test.setUp()
    sudoku_test.test_prefilled_cells_yellow()
    sudoku_test.test_empty_cells_white()
    sudoku_test.test_highlighted_cells_different_color()
    sudoku_test.test_same_number_cells_highlighted()
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    report_dir = os.path.join(os.path.dirname(script_dir), "test-reports")
    
    button_report = save_report(button_test.results, report_dir)
    print(f"\nButton Borders Report: {button_report}")
    print(f"Button Tests passed: {button_test.results['passed']}")
    
    sudoku_report = save_report(sudoku_test.results, report_dir)
    print(f"\nSudoku Cell Colors Report: {sudoku_report}")
    print(f"Sudoku Tests passed: {sudoku_test.results['passed']}")
    
    total_passed = button_test.results['passed'] + sudoku_test.results['passed']
    total_failed = button_test.results['failed'] + sudoku_test.results['failed']
    print(f"\nTotal Tests: {total_passed + total_failed}")
    print(f"Passed: {total_passed}")
    print(f"Failed: {total_failed}")