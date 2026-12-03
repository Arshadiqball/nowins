import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import livecard

class LiveCardTests(unittest.TestCase):
    def test_card_lists_wins_losses_and_date(self):
        text = livecard.card("local", ["summary"], ["code"], "2026-12-02")
        self.assertIn("# local", text)
        self.assertIn("Evidence date: 2026-12-02", text)
        self.assertIn("- summary", text)
        self.assertIn("- code", text)

    def test_bad_date_rejected(self):
        with self.assertRaises(ValueError):
            livecard.card("local", ["summary"], [], "yesterday")

    def test_no_evidence_rejected(self):
        with self.assertRaises(ValueError):
            livecard.card("local", [], [], "2026-12-02")

    def test_losses_only(self):
        text = livecard.card("local", [], ["code"], "2026-12-02")
        self.assertIn("Won:\n- none", text)

if __name__ == "__main__":
    unittest.main()
