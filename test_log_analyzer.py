import tempfile
import unittest
from pathlib import Path
from log_analyzer import analyze_log, format_report


class LogTests(unittest.TestCase):
    def test_counts(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "sample.log"
            path.write_text("INFO hello\nWARN slow\nERROR timeout\nERROR timeout\nFATAL crash\nunknown\n")
            total, counts, errors = analyze_log(path)
            self.assertEqual(total, 6)
            self.assertEqual(counts["INFO"], 1)
            self.assertEqual(counts["WARNING"], 1)
            self.assertEqual(counts["ERROR"], 2)
            self.assertEqual(counts["CRITICAL"], 1)
            self.assertEqual(counts["UNKNOWN"], 1)
            self.assertEqual(errors["timeout"], 2)
            self.assertIn("2x timeout", format_report(total, counts, errors))

    def test_empty_file(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "empty.log"
            path.write_text("")
            total, counts, errors = analyze_log(path)
            self.assertEqual(total, 0)
            self.assertFalse(counts)
            self.assertFalse(errors)


if __name__ == "__main__":
    unittest.main()
