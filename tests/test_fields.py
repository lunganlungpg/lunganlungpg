"""python -m unittest discover tests"""

import datetime
import json
import re
import sys
import unittest
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import shuffle  # noqa: E402

FIELDS = json.loads((ROOT / "fields.json").read_text())["fields"]
README = (ROOT / "README.md").read_text()
SLUGS = [p["slug"] for f in FIELDS for p in f["plots"]]


class Fields(unittest.TestCase):
    def test_every_page_has_one_plot_and_one_drawing(self):
        self.assertEqual(len(SLUGS), len(set(SLUGS)))
        self.assertEqual(sorted(SLUGS), sorted(p.stem for p in (ROOT / "assets/plots").glob("*.svg")))
        for svg in (ROOT / "assets").rglob("*.svg"):
            ET.parse(svg)

    def test_fields_fill_whole_rows_on_a_desktop_and_on_a_phone(self):
        for f in FIELDS:
            self.assertEqual(len(f["plots"]) % 6, 0, f["title"])

    def test_readme_shows_every_plot_once_with_words_for_screen_readers(self):
        shown = re.findall(r'<a href="https://lunganlungpg\.github\.io/([^/]+)/"><img src="assets/plots/([^"]+)\.svg"[^>]*? alt="([^"]+)"', README)
        self.assertEqual(sorted(a for a, _, _ in shown), sorted(SLUGS))
        self.assertTrue(all(a == b for a, b, _ in shown))
        self.assertEqual(README.count("36 pages"), 1 if len(SLUGS) == 36 else 0)

    def test_files_named_in_the_readme_exist(self):
        for path in re.findall(r'(?:src|srcset)="(assets/[^"]+)"', README):
            self.assertTrue((ROOT / path).is_file(), path)

    def test_same_week_same_order_and_next_week_another(self):
        a = shuffle.write(README, FIELDS, "2027-W05")
        self.assertEqual(a, shuffle.write(a, FIELDS, "2027-W05"))
        self.assertNotEqual(a, shuffle.write(a, FIELDS, "2027-W06"))

    def test_week_changes_on_monday_and_at_new_year(self):
        d = datetime.date
        self.assertEqual(shuffle.this_week(d(2026, 12, 27)), "2026-W52")
        self.assertEqual(shuffle.this_week(d(2026, 12, 28)), "2026-W53")
        self.assertEqual(shuffle.this_week(d(2027, 1, 3)), "2026-W53")
        self.assertEqual(shuffle.this_week(d(2027, 1, 4)), "2027-W01")

    def test_no_page_is_favoured(self):
        plots, weeks = FIELDS[0]["plots"], 6000
        first = Counter(shuffle.order(plots, "Play and learn", f"week {i}")[0]["slug"] for i in range(weeks))
        expected = weeks / len(plots)
        chi2 = sum((first[p["slug"]] - expected) ** 2 / expected for p in plots)
        self.assertLess(chi2, 31.3)  # 11 degrees of freedom, p = 0.001

    def test_a_missing_mark_stops_the_run(self):
        with self.assertRaises(SystemExit):
            shuffle.write(README.replace("<!-- list -->", ""), FIELDS, "2027-W05")


if __name__ == "__main__":
    unittest.main()
