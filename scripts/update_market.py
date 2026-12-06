"""Fetch monthly national 'price received' data from USDA NASS Quick Stats
and write it to data/market.json for the FarmHub market page.

Usage:
    NASS_API_KEY=your_key python scripts/update_market.py

Get a free key at https://quickstats.nass.usda.gov/api
"""
import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import date

API = "https://quickstats.nass.usda.gov/api/api_GET/"
MONTHS = {m: i for i, m in enumerate(
    ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"], start=1)}

COMMODITIES = [
    ("corn", "Corn", "$/bu", "CORN, GRAIN - PRICE RECEIVED, MEASURED IN $ / BU"),
    ("soybeans", "Soybeans", "$/bu", "SOYBEANS - PRICE RECEIVED, MEASURED IN $ / BU"),
    ("wheat", "Wheat", "$/bu", "WHEAT - PRICE RECEIVED, MEASURED IN $ / BU"),
    ("cattle", "Cattle (incl. calves)", "$/cwt", "CATTLE, INCL CALVES - PRICE RECEIVED, MEASURED IN $ / CWT"),
    ("hogs", "Hogs", "$/cwt", "HOGS - PRICE RECEIVED, MEASURED IN $ / CWT"),
]

OUT = os.path.join(os.path.dirname(__file__), "..", "data", "market.json")


def fetch(key, short_desc, start_year):
    params = {
        "key": key,
        "short_desc": short_desc,
        "agg_level_desc": "NATIONAL",
        "freq_desc": "MONTHLY",
        "year__GE": str(start_year),
        "format": "JSON",
    }
    url = API + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=60) as r:
        rows = json.load(r).get("data", [])
    series = {}
    for row in rows:
        month = MONTHS.get(row.get("reference_period_desc", ""))
        value = row.get("Value", "").replace(",", "").strip()
        if not month or not value or value.startswith("("):
            continue  # skip annual rows and suppressed values like "(D)"
        series[f"{row['year']}-{month:02d}"] = float(value)
    return sorted(series.items())


def main():
    key = os.environ.get("NASS_API_KEY")
    if not key:
        sys.exit("Set NASS_API_KEY (free at https://quickstats.nass.usda.gov/api)")
    start_year = date.today().year - 3
    commodities = []
    for cid, name, unit, short_desc in COMMODITIES:
        try:
            series = fetch(key, short_desc, start_year)
        except Exception as e:  # keep going if one commodity fails
            print(f"warning: {name}: {e}", file=sys.stderr)
            continue
        print(f"{name}: {len(series)} months")
        commodities.append({"id": cid, "name": name, "unit": unit, "series": series})
    if not commodities:
        sys.exit("No data fetched; leaving market.json unchanged")
    out = {
        "sample": False,
        "source": "USDA NASS Quick Stats — national monthly prices received",
        "updated": date.today().isoformat(),
        "commodities": commodities,
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print("wrote", os.path.normpath(OUT))


if __name__ == "__main__":
    main()
