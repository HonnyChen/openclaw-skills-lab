import csv
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "skills"
SHEET = ROOT / "travel-itinerary-spreadsheet-format"
CARD = ROOT / "travel-itinerary-infocards"


class TravelVariants(unittest.TestCase):
    def test_paths(self):
        rows = list(csv.reader((SHEET / "examples/branches.csv").read_text().splitlines()))
        self.assertTrue(all(len(row) == 12 for row in rows))
        self.assertEqual([row[1].split()[0] for row in rows[1:]],
                         ["A", "A", "B", "B", "共通"])
        formulas = re.findall(r"=SUM\(K(\d+):K(\d+),K(\d+)\)",
                              (SHEET / "SKILL.md").read_text())
        totals = []
        for start, end, shared in formulas:
            indices = [*range(int(start), int(end) + 1), int(shared)]
            totals.append(sum(int(rows[i - 1][10]) for i in indices))
        self.assertEqual(totals, [35, 40])

    def test_modes(self):
        standard, minimal, detailed = (CARD / "examples/layouts.md").read_text().split("\n## ")[1:]
        for mode in (standard, minimal, detailed):
            self.assertEqual(mode.count("18:00"), 1)
            self.assertIn("17:45", mode)
        for mode in (standard, detailed):
            for key in ("A 09:00", "B 09:30", "25 min", "15 min", "picnic"):
                self.assertIn(key, mode)
        self.assertLess(len(minimal), len(standard))
        self.assertLess(len(standard), len(detailed))

    def test_safety_and_render_contract(self):
        spec = (CARD / "SKILL.md").read_text()
        for rule in ("only on explicit request", "Exclude prices", "booking codes",
                     "scrollHeight", "scrollWidth", "decode()", "page count",
                     "without authorization"):
            self.assertIn(rule, spec)
