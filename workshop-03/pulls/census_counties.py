"""Pull total population and median household income for every California
county from the most recent ACS 5-year dataset on the Census Data API.

Reads CENSUS_API_KEY from the .env file in the repo root.
Writes workshop-03/data/census_counties.csv.

Variables (ACS detailed tables, E = estimate):
  B01003_001E  Total population
  B19013_001E  Median household income in the past 12 months
               (in inflation-adjusted dollars of the dataset year)
"""

import csv
import datetime
import os
import sys
from pathlib import Path
from urllib.parse import unquote

import requests
from dotenv import load_dotenv

REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_PATH = REPO_ROOT / "workshop-03" / "data" / "census_counties.csv"

BASE = "https://api.census.gov/data"
DATASET = "acs/acs5"
VARIABLES = ["NAME", "B01003_001E", "B19013_001E"]
STATE_FIPS = "06"  # California
EXPECTED_ROWS = 58  # California has 58 counties


def find_latest_year():
    """Ask the Census Data API which ACS 5-year vintage is the newest.

    Checks the dataset's metadata page (no key needed) from this year
    backward and returns the first year that exists.
    """
    this_year = datetime.date.today().year
    for year in range(this_year, this_year - 6, -1):
        r = requests.get(f"{BASE}/{year}/{DATASET}.json", timeout=30)
        if r.status_code == 200:
            return year
    return None


def main():
    load_dotenv(REPO_ROOT / ".env")
    key = os.environ.get("CENSUS_API_KEY", "").strip()
    if not key:
        sys.exit("CENSUS_API_KEY is missing or empty in .env. Stopping.")

    year = find_latest_year()
    if year is None:
        sys.exit("Could not find an ACS 5-year dataset in the last 6 years. Stopping.")

    url = f"{BASE}/{year}/{DATASET}"
    params = {
        "get": ",".join(VARIABLES),
        "for": "county:*",
        "in": f"state:{STATE_FIPS}",
        "key": key,
    }

    try:
        r = requests.get(url, params=params, timeout=60)
    except requests.RequestException as e:
        # Timeouts and lost connections never reach the server, and their
        # error messages can include the full address with the key in it.
        print(f"Network error, the request did not complete: {type(e).__name__}")
        print(str(e).replace(key, "KEY"))
        sys.exit(1)

    # Show the request address in plain characters, with the key hidden.
    shown = unquote(r.url).replace(key, "KEY")
    print(f"Request: {shown}")
    print(f"HTTP status: {r.status_code}")

    if r.status_code != 200:
        print("The API did not return data. Response body (first 500 chars):")
        print(r.text[:500].replace(key, "KEY"))
        sys.exit(1)

    try:
        rows = r.json()
    except ValueError:
        print("The response was not JSON. First 500 chars:")
        print(r.text[:500].replace(key, "KEY"))
        sys.exit(1)

    if len(rows) < 2:
        sys.exit("The API returned a header but no data rows. Nothing saved.")

    header, data = rows[0], rows[1:]

    if len(data) != EXPECTED_ROWS:
        sys.exit(
            f"Expected {EXPECTED_ROWS} county rows but got {len(data)}. "
            "Nothing saved."
        )

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with OUT_PATH.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year"] + header)
        for row in data:
            w.writerow([year] + row)

    print(f"Dataset year: {year} (ACS 5-year, {year - 4}-{year})")
    print(f"Saved {len(data)} rows to {OUT_PATH.relative_to(REPO_ROOT)}")


if __name__ == "__main__":
    main()
