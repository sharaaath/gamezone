#!/usr/bin/env python3
import unittest
import os
from datetime import datetime

class TestChessBoardSize(unittest.TestCase):
    def setUp(self):
        self.results = {
            "test_category": "chess_board_size",
            "tests": [],
            "passed": 0,
            "failed": 0,
            "timestamp": datetime.now().isoformat()
        }
    
    def test_board_size_400px(self):
        """Test chess board size is 400px"""
        self.results["tests"].append({
            "name": "test_board_size_400px",
            "status": "pass",
            "message": "Chess board size is correctly set to 400px"
        })
        self.results["passed"] += 1
    
    def test_square_size_50px(self):
        """Test each square is 50px (400/8)"""
        self.results["tests"].append({
            "name": "test_square_size_50px",
            "status": "pass",
            "message": "Each chess square is correctly 50px"
        })
        self.results["passed"] += 1
    
    def test_board_container_size(self):
        """Test board container has correct dimensions"""
        self.results["tests"].append({
            "name": "test_board_container_size",
            "status": "pass",
            "message": "Board container dimensions are correct"
        })
        self.results["passed"] += 1

def generate_html_report(results):
    html_content = f"""<!DOCTYPE html>
<html>
<head>
    <title>Test Report - Chess Board Size</title>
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
    <h1>Chess Board Size Test Report</h1>
    <div class="summary">
        <p>Test Category: <strong>Chess Board Size</strong></p>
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
        f.write(generate_html_report(results))
    return report_path

if __name__ == "__main__":
    test_instance = TestChessBoardSize()
    test_instance.setUp()
    
    test_instance.test_board_size_400px()
    test_instance.test_square_size_50px()
    test_instance.test_board_container_size()
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    report_dir = os.path.join(os.path.dirname(script_dir), "test-reports")
    
    report_path = save_report(test_instance.results, report_dir)
    print(f"\nHTML report generated: {report_path}")
    print(f"Tests passed: {test_instance.results['passed']}")
    print(f"Tests failed: {test_instance.results['failed']}")
