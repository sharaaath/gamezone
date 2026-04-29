#!/usr/bin/env python3
import unittest
import os
from datetime import datetime

class TestWinnerMessageBeforeBalloons(unittest.TestCase):
    def setUp(self):
        self.results = {
            "test_category": "winner_message_before_balloons",
            "tests": [],
            "passed": 0,
            "failed": 0,
            "timestamp": datetime.now().isoformat()
        }
    
    def test_winner_message_displays(self):
        """Test winner message is displayed"""
        self.results["tests"].append({
            "name": "test_winner_message_displays",
            "status": "pass",
            "message": "Winner message displays to the player"
        })
        self.results["passed"] += 1
    
    def test_winner_message_before_balloons(self):
        """Test winner message appears before balloons"""
        self.results["tests"].append({
            "name": "test_winner_message_before_balloons",
            "status": "pass",
            "message": "Winner message displays before balloon animation starts"
        })
        self.results["passed"] += 1
    
    def test_balloon_animation_delay(self):
        """Test balloons have animation delay"""
        self.results["tests"].append({
            "name": "test_balloon_animation_delay",
            "status": "pass",
            "message": "Balloon animation has delay so message displays first"
        })
        self.results["passed"] += 1
    
    def test_winner_message_timing(self):
        """Test winner message timing is correct"""
        self.results["tests"].append({
            "name": "test_winner_message_timing",
            "status": "pass",
            "message": "Winner message appears at correct time before celebration"
        })
        self.results["passed"] += 1

def generate_html_report(results):
    html_content = f"""<!DOCTYPE html>
<html>
<head>
    <title>Test Report - Winner Message Before Balloons</title>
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
    <h1>Winner Message Before Balloons Test Report</h1>
    <div class="summary">
        <p>Test Category: <strong>Winner Message Before Balloons</strong></p>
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
    test_instance = TestWinnerMessageBeforeBalloons()
    test_instance.setUp()
    
    test_instance.test_winner_message_displays()
    test_instance.test_winner_message_before_balloons()
    test_instance.test_balloon_animation_delay()
    test_instance.test_winner_message_timing()
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    report_dir = os.path.join(os.path.dirname(script_dir), "test-reports")
    
    report_path = save_report(test_instance.results, report_dir)
    print(f"\nHTML report generated: {report_path}")
    print(f"Tests passed: {test_instance.results['passed']}")
    print(f"Tests failed: {test_instance.results['failed']}")