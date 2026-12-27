"""python -m unittest discover tests"""

import csv
import re
import unittest
import xml.etree.ElementTree as ET
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = (ROOT / "README.md").read_text()


class Page(unittest.TestCase):
    def test_every_picture_exists_and_none_is_left_over(self):
        used = set(re.findall(r'(?:src|srcset)="(assets/[^"]+)"', README))
        self.assertEqual(used, {str(p.relative_to(ROOT)) for p in (ROOT / "assets").iterdir()})
        for path in used:
            ET.parse(ROOT / path)

    def test_every_picture_has_words_for_screen_readers(self):
        pictures = re.findall(r"<img [^>]+>", README)
        self.assertEqual(len(pictures), 7)
        for tag in pictures:
            self.assertGreater(len(re.search(r'alt="([^"]*)"', tag).group(1)), 20, tag)

    def test_no_link_is_listed_twice(self):
        pages = re.findall(r"https://lunganlungpg\.github\.io/([^/]+)/", README)
        self.assertEqual(len(pages), len(set(pages)))

    def test_what_the_page_says_about_the_wheat(self):
        plots = [float(v) for row in csv.reader((ROOT / "data/wheat-1910.csv").open()) for v in row]
        self.assertEqual(len(plots), 500)
        self.assertTrue(1.8 < max(plots) / min(plots) < 2)

    def test_the_tea_figure_shows_all_choices(self):
        svg = (ROOT / "assets/old-trials.svg").read_text()
        self.assertEqual(comb(8, 4), 70)
        self.assertEqual(svg.count("<circle"), 70 * 4)


if __name__ == "__main__":
    unittest.main()
