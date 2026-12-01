"""Checks for the food-combo one-liner entry.

Each test runs main.py in a subprocess with MAKEFUN_OUTPUT_DIR aimed
at a scratch folder, then inspects the entry.txt file it produces.
"""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
OPENING = "Cold sliced peaches"
CLOSING = "wake you up."
CHAR_TOTAL = 164


def run_entry(target):
    """Execute main.py once against target; return its output path."""
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(target))
    subprocess.run([sys.executable, "-P", "-s", "main.py"], cwd=HERE,
                   env=env, check=True, capture_output=True, text=True)
    return Path(target) / "entry.txt"


class EntryFileTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.dir = Path(self._tmp.name)

    def test_file_is_created(self):
        self.assertTrue(run_entry(self.dir).is_file())

    def test_content_has_no_line_breaks(self):
        text = run_entry(self.dir).read_text(encoding="utf-8")
        self.assertNotIn("\n", text)
        self.assertNotIn("\r", text)

    def test_exact_character_total(self):
        text = run_entry(self.dir).read_text(encoding="utf-8")
        self.assertEqual(len(text), CHAR_TOTAL)

    def test_length_within_contest_band(self):
        text = run_entry(self.dir).read_text(encoding="utf-8")
        self.assertTrue(1 <= len(text) <= 199)

    def test_first_and_last_words(self):
        text = run_entry(self.dir).read_text(encoding="utf-8")
        self.assertTrue(text.startswith(OPENING))
        self.assertTrue(text.endswith(CLOSING))

    def test_two_runs_match_byte_for_byte(self):
        one = run_entry(self.dir / "first").read_bytes()
        two = run_entry(self.dir / "second").read_bytes()
        self.assertEqual(one, two)

    def test_fresh_nested_directory_is_handled(self):
        deep = self.dir / "alpha" / "beta" / "gamma"
        produced = run_entry(deep)
        self.assertTrue(produced.is_file())
        self.assertEqual(len(produced.read_text(encoding="utf-8")),
                         CHAR_TOTAL)


if __name__ == "__main__":
    unittest.main()
