"""Writes the plots and the list of pages into README.md.

The order within each field is drawn by lot, with the week as the seed: the same week
always gives the same order, and in the long run every page stands everywhere equally often.

    python tools/shuffle.py              this week
    python tools/shuffle.py 2027-W05     any other week
"""

import datetime
import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = "https://lunganlungpg.github.io/{}/"
CODE = "https://github.com/lunganlungpg/{}"


def this_week(day=None):
    year, week, _ = (day or datetime.datetime.now(datetime.timezone.utc).date()).isocalendar()
    return f"{year}-W{week:02d}"


def order(plots, title, week):
    drawn = list(plots)
    random.Random(f"{week} {title}").shuffle(drawn)
    return drawn


def tiles(field, week):
    # Without a space between them, so that six stand in a row and two on a phone
    links = "".join(
        f'<a href="{PAGE.format(p["slug"])}"><img src="assets/plots/{p["slug"]}.svg" width="138" align="top" '
        f'alt="{" ".join(p["label"])}" title="{p["does"]}"></a>'
        for p in order(field["plots"], field["title"], week))
    return f'<p align="center">\n{links}\n</p>'


def listing(fields):
    rows = ["| Page | What you can do | Code |", "| :-- | :-- | :-- |"]
    for f in fields:
        rows += [f'| [{" ".join(p["label"])}]({PAGE.format(p["slug"])}) | {p["does"]} | '
                 f'[{p["slug"].rstrip("-")}]({CODE.format(p["slug"])}) |' for p in f["plots"]]
    return "\n".join(rows)


def between(text, name, new):
    a, b = f"<!-- {name} -->", f"<!-- end of {name} -->"
    if text.count(a) != 1 or text.count(b) != 1:
        raise SystemExit(f"README.md needs exactly one pair of marks for '{name}'")
    return re.sub(re.escape(a) + ".*?" + re.escape(b), lambda _: f"{a}\n{new}\n{b}", text, flags=re.S)


def write(text, fields, week):
    for f in fields:
        text = between(text, f["title"], tiles(f, week))
    return between(text, "list", listing(fields))


if __name__ == "__main__":
    week = sys.argv[1] if len(sys.argv) > 1 else this_week()
    readme = ROOT / "README.md"
    readme.write_text(write(readme.read_text(), json.loads((ROOT / "fields.json").read_text())["fields"], week))
    print("Order drawn for week", week)
