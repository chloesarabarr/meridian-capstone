"""Turn the saved Firecrawl scrape of the Wikipedia page
"List of largest companies in the United States by revenue"
into a CSV of its first table (the largest public companies).

Input:  workshop-03/data/largest_companies_scrape.json
        (the firecrawl_scrape result, copied unchanged)
Output: workshop-03/data/largest_companies.csv

Values are kept as the page shows them. Only Markdown markup is removed:
  [text](url "title")  ->  text
  ![alt](url)          ->  alt   (the up/down arrow in Revenue growth
                                  becomes "Increase" or "Decrease")
  <br> in headers      ->  a space
"""

import csv
import json
import re
import sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
SRC = DATA / "largest_companies_scrape.json"
OUT = DATA / "largest_companies.csv"

IMAGE = re.compile(r"!\[([^\]]*)\]\([^)]*\)")
# Link text, then (url "optional title"); URLs can contain parentheses,
# e.g. Amazon_(company), so allow one level of them.
LINK = re.compile(r"\[([^\]]*)\]\((?:[^()]|\([^()]*\))*\)")


def clean(cell):
    cell = IMAGE.sub(r"\1", cell)
    cell = LINK.sub(r"\1", cell)
    cell = cell.replace("<br>", " ")
    return re.sub(r"\s+", " ", cell).strip()


def split_row(line):
    return [clean(c) for c in line.strip().strip("|").split("|")]


def main():
    lines = json.loads(SRC.read_text())["markdown"].splitlines()

    # The first Markdown table on the page.
    start = next((i for i, l in enumerate(lines) if l.startswith("|")), None)
    if start is None:
        sys.exit("No table found in the scrape. Nothing saved.")
    end = start
    while end < len(lines) and lines[end].startswith("|"):
        end += 1
    table = lines[start:end]

    header = split_row(table[0])
    rows = [split_row(l) for l in table[2:]]  # table[1] is the --- line

    bad = [r for r in rows if len(r) != len(header)]
    if bad:
        sys.exit(f"{len(bad)} rows do not have {len(header)} cells. Nothing saved.")
    if not rows:
        sys.exit("The table has a header but no rows. Nothing saved.")

    with OUT.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)

    print(f"Columns: {header}")
    print(f"Saved {len(rows)} rows to {OUT.relative_to(DATA.parents[1])}")


if __name__ == "__main__":
    main()
