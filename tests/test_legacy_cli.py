from pathlib import Path
from subprocess import run
import sys
import unittest


class LegacyArcadeTests(unittest.TestCase):
    def test_clean_exit_from_piped_input(self):
        root = Path(__file__).resolve().parents[1]
        for label, text in (("menu EOF", ""), ("game EOF", "1\n"), ("quit", "q\n")):
            with self.subTest(label=label):
                result = run(
                    [sys.executable, "main.py"], input=text, text=True,
                    capture_output=True, cwd=root, timeout=5,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("Thanks for playing! Goodbye.", result.stdout)
                self.assertEqual(result.stderr, "")
