"""Reproduces chart_1.csv from EIA API v2 (https://api.eia.gov/v2/electricity/electric-power-operational-data/data/), as Thesis Builder reads it (no ERW code).
Written by runs/c905/ready.py on 2026-12-14. Needs EIA_API_KEY in the environment.
"""
import csv
import json
import os
import sys
import urllib.parse
import urllib.request

params = {"frequency": "annual", "data[0]": "generation", "facets[location][]": "US", "facets[sectorid][]": "99", "facets[fueltypeid][]": "GEO", "sort[0][column]": "period", "sort[0][direction]": "asc", "length": "5000"}
params["api_key"] = os.environ["EIA_API_KEY"]
url = "https://api.eia.gov/v2/electricity/electric-power-operational-data/data/?" + urllib.parse.urlencode(params)
rows = json.loads(urllib.request.urlopen(url, timeout=60).read())["response"]["data"]
field = "generation"
w = csv.writer(sys.stdout, lineterminator="\n")
w.writerow(["period", "value"])
for r in rows:
    w.writerow([r['period'], r[field]])
