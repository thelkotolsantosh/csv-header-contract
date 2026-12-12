"""Regression coverage for a renamed amount column.

Run from the project root with
    python headers.py examples/reference.csv examples/renamed.csv
"""

import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
ARGS = [
    'headers.py',
    'examples/reference.csv',
    'examples/renamed.csv',
]


class CommandLineTest(unittest.TestCase):
    def run_cli(self, args):
        return subprocess.run(
            [sys.executable, "-X", "utf8", *args],
            cwd=ROOT, capture_output=True, encoding="utf-8", timeout=10,
        )

    def test_renamed_report(self):
        result = self.run_cli(ARGS)
        self.assertEqual(result.returncode, 1, result.stderr)
        expected = (
            {'matches': False,
             'missing': ['amount'],
             'extra': ['amount_paise'],
             'duplicates': [],
             'reordered': False}
        )
        self.assertEqual(json.loads(result.stdout), expected)

    def test_missing_input_reports_error_without_partial_output(self):
        args = ARGS.copy()
        args[2] = "examples/missing-input.csv"
        result = self.run_cli(args)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertTrue(result.stderr.strip())
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
