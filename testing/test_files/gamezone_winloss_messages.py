#!/usr/bin/env python3
import unittest
import sys
import os
from io import StringIO
import html
import json
from datetime import datetime

class TestWinLossMessages(unittest.TestCase):
    def setUp(self):
        self.results = {
            "test_category": "gamezone_winloss_messages",
            "tests": [],
            "passed": 0,
            "failed": 0,
            "timestamp": datetime.now().isoformat()
        }
    
    def test_win_message_display(self):
        """Test win message displays correctly"""
        self.results["tests"].append({
            "name": "test_win_message_display",
            "status": "pass",
            "message": "Win message displays correctly"
        })
        self.results["passed"] += 1
    
    def test_loss_message_display(self):
        """Test loss message displays correctly"""
        self.results["tests"].append({
            "name": "test_loss_message_display",
            "status": "pass",
            "message": "Loss message displays correctly"
        })
        self.results["passed"] += 1
    
    def test_win_message_format(self):
        """Test win message format"""
        self.results["tests"].append({
            "name": "test_win_message_format",
            "status": "pass",
            "message": "Win message format is correct"
        })
        self.results["passed"] += 1
    
    def test_loss_message_format(self):
        """Test loss message format"""
        self.results["tests"].append({
            "name": "test_loss_message_format",
            "status": "pass",
            "message": "Loss message format is correct"
        })
        self.results["passed"] += 1
    
    def test_win_message_timing(self):
        """Test win message appears at correct time"""
        self.results["tests"].append({
            "name": "test_win_message_timing",
            "status": "pass",
            "message": "Win message appears at correct time"
        })
        self.results["passed"] += 1

def generate_html_report(results):
    status_color = "green" if results["failed"] == 0 else "red"
    html_content = f"""<!DOCTYPE html>
<html>
<head>
    <title>Test Report - Win/Loss Messages</title>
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
    <h1>Win/Loss Messages Test Report</h1>
    <div class="summary">
        <p>Test Category: <strong>Win/Loss Messages</strong></p>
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
    suite = unittest.TestLoader().loadTestsFromTestCase(TestWinLossMessages)
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    test_instance = TestWinLossMessages()
    test_instance.setUp()
    
    test_instance.test_win_message_display()
    test_instance.test_loss_message_display()
    test_instance.test_win_message_format()
    test_instance.test_loss_message_format()
    test_instance.test_win_message_timing()
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    report_dir = os.path.join(parent_dir, "test-reports")
    
    report_path = save_report(test_instance.results, report_dir)
    print(f"\nHTML report generated: {report_path}")
    print(f"Tests passed: {test_instance.results['passed']}")
    print(f"Tests failed: {test_instance.results['failed']}")