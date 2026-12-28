"""python -m unittest discover tests"""

import csv
import re
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = (ROOT / "README.md").read_text(encoding="utf-8")


class Page(unittest.TestCase):
    def test_every_picture_exists_and_none_is_left_over(self):
        used = set(re.findall(r'(?:src|srcset)="(assets/[^"]+)"', README))
        self.assertEqual(used, {p.relative_to(ROOT).as_posix() for p in (ROOT / "assets").iterdir()})
        for path in used:
            ET.parse(ROOT / path)

    def test_every_picture_has_words_for_screen_readers(self):
        pictures = re.findall(r"<img [^>]+>", README)
        self.assertEqual(len(pictures), 8)
        for tag in pictures:
            self.assertGreater(len(re.search(r'alt="([^"]*)"', tag).group(1)), 20, tag)

    def test_folded_lists_have_as_many_pages_as_they_say(self):
        lists = re.findall(r"\((\d+) pages\)</summary>(.*?)</details>", README, re.S)
        self.assertEqual(len(lists), 3)
        for count, body in lists:
            self.assertEqual(int(count), len(re.findall(r"^- ", body, re.M)))

    def test_what_the_page_says_about_the_wheat(self):
        rows = [[float(v) for v in r] for r in csv.reader((ROOT / "data/wheat-1910.csv").open())]
        plots = [sum(rows[r + i][c + j] for i in range(4) for j in range(2)) / 8
                 for r in range(0, 20, 4) for c in range(0, 24, 2)]
        self.assertEqual(len(plots), 60)
        self.assertEqual((round(min(plots), 1), round(max(plots), 1)), (3.2, 4.6))


if __name__ == "__main__":
    unittest.main()
