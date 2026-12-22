#!/usr/bin/env python3
"""The real series behind a Thesis Builder trend (session 169). INTERNAL.

Energy Research Warehouse (ERW), Thesis Builder. The owner's ruling of 8 October 2026: "five trends, each a title, a
one-sentence "Fact:" with its number, one interactive chart of a real series (the warehouse first; otherwise FRED,
Census, BLS or EIA), and a source line. Every number traces to a source. Nothing is invented. A trend with no real
series says so and is not drawn."

This module holds the series a trend may be drawn with and pulls the one chosen. It decides nothing about which: the
run's classification call (warehouse/thesis/run.py, on the small model) picks one id per trend from catalog() or
"none". A series is drawn as its publisher gives it: every value as published, at its own frequency, never filled,
smoothed, averaged across a gap or rescaled. A pull that fails is recorded with its error and the trend says so.

THE CATALOG, IN ORDER
  1. The warehouse's own tables (warehouse_catalog): every entity and variable of a public series table of the
     coverage file whose interval is monthly, weekly or annual and that holds at least MIN_POINTS values, read from
     the tables on the machine (--in-dir). Nothing is requested for these.
  2. Outside, the publishers the owner named, through their APIs only:
       EIA     api.eia.gov, API v2, with EIA_API_KEY from the root .env (the key is never written anywhere)
       BLS     NOT REQUESTED: api.bls.gov's robots.txt reads "User-agent: *" and "Disallow: /" (read 9 October 2026),
               and www.bls.gov refused the request for its robots.txt and terms (HTTP 403). Recorded and left (LEFT).
       Census  NOT REQUESTED: a key is required. On 10 October 2026 (session 175) api.census.gov answered a request
               for its robots.txt with "Request Rejected" (HTML, HTTP 200) and a keyless County Business Patterns
               request with HTTP 302 to https://api.census.gov/data/missing_key.html; the .env holds no Census key
               (a free one is given at https://api.census.gov/data/key_signup.html). Recorded and left (LEFT); _cbp()
               stays for the day a key is held.
       FRED    through its public CSV endpoint, https://fred.stlouisfed.org/graph/fredgraph.csv?id=<series> (session
               175, the owner's approval of 9 October 2026), not its API (which needs a key). Read 10 October 2026:
               fred.stlouisfed.org/robots.txt allows every agent every path but six (graph-landing.php, image.php,
               fredgraph.png, searchresults, the widget, seriesBeta; Crawl-delay 1), so fredgraph.csv is allowed; the
               FRED Services Terms of Use (fred.stlouisfed.org/legal/) permit "non-commercial, educational, and
               personal uses", to "Conduct research", to "View, download, and print FRED content" and to "Create
               individual visualizations of FRED data", and forbid scripts or bots used "in any manner that is
               excessive, disruptive, or adversely impacts the stability, performance, or availability of the FRED
               Services" (the summary's "Don't do any data mining, scraping or extraction of FRED data" is that
               clause, which the full terms qualify). A run asks for at most five small CSVs, one a second, and cites
               each as FRED's "Cite" tab does. The CSV carries no title: the title is the catalog's, written from
               FRED's own listing, and the CSV's header must name the series asked for or the pull is refused.
     The outside catalog is a fixed list (OUTSIDE below), each entry checked by hand against its publisher's own
     description when it was added; the title shown is the one the publisher's answer gives wherever the answer gives
     one, and a pull whose answer names another series than the one asked for is refused.

THE PULL
  * One plain GET a request, the only header the User-Agent below (the owner's contact string, nothing else).
  * Each host's robots.txt is read before its first request of a day (it counts as a request); a host whose file
    cannot be read, or that disallows the path for all agents, is not requested.
  * The ceiling: Count (a file the runs of a session share) holds every request; a request that would pass the
    ceiling is not made. MAX_REQUESTS_RUN holds one run inside its own ceiling on production.
"""

import datetime as dt
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import urllib.robotparser

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
UA = "ERW research project, github.com/SamuelEnrique/erw"
TIMEOUT = 30
MAX_REQUESTS_RUN = 20           # one run: 3 robots files and at most 5 series, Census at most 4 requests each
MIN_POINTS = 8
# chain 975 (uranium's readers asked for Russia's share of enrichment by name): a yearly count its publisher has given by this
# name for fewer years, which answers the niche's own question as no longer series does; its chart shows every year there is
SHORT_YEARLY = {("eia_uranium_supply_annual", "enrichment_from_russia"): 6}


def least_points(table, variable):
    return SHORT_YEARLY.get((table, variable), MIN_POINTS)
MAX_POINTS = 240                # a long series is drawn from its latest MAX_POINTS values; the cut is stated
MAX_YEARS = 30                  # an annual series is drawn from its latest MAX_YEARS values (session 169's run 2 drew 89 years from 1936)
HOST_GAP = 1.0


class Ceiling(RuntimeError):
    pass


class Count:
    """The requests of a session, by host, kept in a file the runs share; the ceiling is checked before a request."""

    def __init__(self, path=None, ceiling=MAX_REQUESTS_RUN):
        self.path, self.ceiling = path, ceiling
        self.n = {"requests": 0, "by_host": {}, "log": []}
        if path and os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                self.n.update(json.load(f))

    def take(self, url):
        if self.n["requests"] + 1 > self.ceiling:
            raise Ceiling(f"the ceiling of {self.ceiling} requests is reached; {url.split('?')[0]} not requested")
        host = urllib.parse.urlsplit(url).hostname or ""
        self.n["requests"] += 1
        self.n["by_host"][host] = self.n["by_host"].get(host, 0) + 1
        self.n["log"].append({"at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "url": redact(url)})
        if self.path:
            os.makedirs(os.path.dirname(self.path) or ".", exist_ok=True)
            with open(self.path + ".tmp", "w", encoding="utf-8") as f:
                json.dump(self.n, f, indent=1)
            os.replace(self.path + ".tmp", self.path)



def wildcard_allows(lines, agent, path):
    """Session 3940 (licenses request 27): the robots rules read as the usual convention reads them, "*" any run of
    characters and a final "$" the end of the path (urllib.robotparser reads both literally, so the Texas Comptroller's
    "Disallow: /*/" looked like it allowed /taxes/). The group for the agent's own name if there is one, else "*"; the
    longest matching rule wins, Allow on a tie. A copy of scripts/license_confirm.py's, as connectors keep their own."""
    groups, cur, last_was_agent = [], None, False
    for ln in lines:
        ln = ln.split("#", 1)[0]
        if ":" not in ln:
            continue
        k, v = ln.split(":", 1)
        k, v = k.strip().lower(), v.strip()
        if k == "user-agent":
            if not last_was_agent:
                cur = {"agents": [], "rules": []}
                groups.append(cur)
            cur["agents"].append(v.lower())
            last_was_agent = True
        elif k in ("allow", "disallow") and cur is not None:
            cur["rules"].append((k, v))
            last_was_agent = False
        else:
            last_was_agent = False
    a = agent.lower()
    mine = [g for g in groups if any(x != "*" and a.startswith(x) for x in g["agents"])]
    use = mine or [g for g in groups if "*" in g["agents"]]
    best = None
    for g in use:
        for kind, pat in g["rules"]:
            if not pat:
                continue
            rx = "^" + re.escape(pat).replace(r"\*", ".*")
            if rx.endswith(r"\$"):
                rx = rx[:-2] + "$"
            if re.match(rx, path):
                key = (len(pat), kind == "allow")
                if best is None or key > best[0]:
                    best = (key, kind)
    return best is None or best[1] == "allow"


def url_path(url):
    from urllib.parse import urlsplit
    p = urlsplit(url)
    return (p.path or "/") + (("?" + p.query) if p.query else "")

def redact(url):
    """An address as it may be written down: a key in it is replaced."""
    return re.sub(r"(api_key|registrationkey|key)=[^&]+", r"\1=<key>", url, flags=re.I)


_last = {}
_robots = {}


def get(url, count, log=None, raw_dir=None):
    """One counted GET. Returns (status, bytes). Raises Ceiling before a request the ceiling does not allow."""
    host = urllib.parse.urlsplit(url).hostname or ""
    wait = HOST_GAP - (time.time() - _last.get(host, 0))
    if wait > 0:
        time.sleep(wait)
    count.take(url)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    _last[host] = time.time()
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            body, status = resp.read(), resp.status
    except urllib.error.HTTPError as e:
        body, status = e.read() or b"", e.code
    if log:
        log(f"    GET {redact(url)[:160]}: HTTP {status}, {len(body)} bytes")
    if raw_dir:
        import hashlib
        os.makedirs(raw_dir, exist_ok=True)
        with open(os.path.join(raw_dir, hashlib.sha256(body).hexdigest() + ".bin"), "wb") as f:
            f.write(body)
    return status, body


def robots_ok(url, count, log=None):
    """Is the path allowed to every agent by its host's robots.txt? Read once a process; unreadable is a refusal."""
    parts = urllib.parse.urlsplit(url)
    base = f"{parts.scheme}://{parts.netloc}"
    if base not in _robots:
        status, body = get(base + "/robots.txt", count, log)
        if status == 404 or (status in (401, 403) and body.lstrip()[:1] == b"{" and b"API_KEY_MISSING" in body):
            # no file: nothing is disallowed. api.eia.gov has none: every path, /robots.txt too, answers with the API's own
            # JSON error for a request without its key (read 9 October 2026), which is not a robots refusal
            _robots[base] = None
        elif status != 200:
            _robots[base] = False
        else:
            rp = urllib.robotparser.RobotFileParser()
            lines = body.decode("utf-8", "replace").splitlines()
            rp.parse(lines)
            rp.erw_lines = lines   # session 3940: kept for the wildcard reading
            _robots[base] = rp
    rp = _robots[base]
    if rp is False:
        return False
    # session 3940: the stricter of the standard library's reading and the wildcard reading
    return True if rp is None else (rp.can_fetch("*", url) and wildcard_allows(rp.erw_lines, "*", url_path(url)))


# ---------------------------------------------------------------------------------------------
# the outside catalog: each entry is one series of one publisher, its API route and what it is
# ---------------------------------------------------------------------------------------------

EIA_OPS = "https://api.eia.gov/v2/electricity/electric-power-operational-data/data/"
EIA_GAS = "https://api.eia.gov/v2/natural-gas/prod/sum/data/"
EIA_CRUDE = "https://api.eia.gov/v2/petroleum/crd/crpdn/data/"
EIA_RETAIL = "https://api.eia.gov/v2/electricity/retail-sales/data/"
EIA_TOTAL = "https://api.eia.gov/v2/total-energy/data/"


def _eia_msn(msn, title, unit):
    """A series of the Monthly Energy Review (total-energy), annual, by its MSN code; the title shown is EIA's own."""
    return {"id": f"eia:mer:{msn}", "source": "EIA", "title": title, "unit": unit, "freq": "annual", "route": EIA_TOTAL,
            "params": {"frequency": "annual", "data[0]": "value", "facets[msn][]": msn}, "field": "value", "check": {"msn": msn}, "title_from": "description"}


def _eia_gen(fuel, label):
    return {"id": f"eia:generation:{fuel}", "source": "EIA", "title": f"US net generation, {label}, all sectors", "unit": "thousand MWh", "freq": "annual",
            "route": EIA_OPS, "params": {"frequency": "annual", "data[0]": "generation", "facets[location][]": "US", "facets[sectorid][]": "99", "facets[fueltypeid][]": fuel},
            "field": "generation", "check": {"fueltypeid": fuel, "location": "US"}, "title_from": "fuelTypeDescription"}


def _eia_series(route, sid, title, unit):
    return {"id": f"eia:{sid}", "source": "EIA", "title": title, "unit": unit, "freq": "annual", "route": route,
            "params": {"frequency": "annual", "data[0]": "value", "facets[series][]": sid}, "field": "value", "check": {"series": sid}, "title_from": "series-description"}


def _bls(sid, title, unit):
    return {"id": f"bls:{sid}", "source": "BLS", "title": title, "unit": unit, "freq": "monthly", "series": sid}


def _fred(sid, title, unit, freq="monthly"):
    """A FRED series by its id, read from fredgraph.csv. The title is FRED's own, as the catalog records it."""
    return {"id": f"fred:{sid}", "source": "FRED", "title": title, "unit": unit, "freq": freq, "series": sid}


def _cbp(naics, title):
    return {"id": f"census:cbp:{naics}", "source": "Census", "title": f"US establishments, NAICS {naics} ({title})", "unit": "establishments", "freq": "annual", "naics": naics}


OUTSIDE = [
    _eia_gen("GEO", "geothermal"), _eia_gen("SUN", "solar"), _eia_gen("WND", "wind"), _eia_gen("NUC", "nuclear"), _eia_gen("NG", "natural gas"),
    _eia_gen("COL", "coal"), _eia_gen("HYC", "conventional hydroelectric"), _eia_gen("ALL", "all fuels"),
    _eia_series(EIA_GAS, "N9010US2", "US natural gas gross withdrawals", "million cubic feet"),
    _eia_series(EIA_GAS, "N9040US2", "US natural gas vented and flared", "million cubic feet"),
    _eia_series(EIA_GAS, "N9050US2", "US natural gas marketed production", "million cubic feet"),
    _eia_series(EIA_CRUDE, "MCRFPUS2", "US field production of crude oil", "thousand barrels per day"),
    _eia_series("https://api.eia.gov/v2/natural-gas/cons/sum/data/", "N9140US2", "US natural gas total consumption", "million cubic feet"),
    _eia_msn("GETCBUS", "Geothermal energy consumption, US", "trillion Btu"), _eia_msn("SOTCBUS", "Solar energy consumption, US", "trillion Btu"),
    _eia_msn("WYTCBUS", "Wind energy consumption, US", "trillion Btu"), _eia_msn("REPRBUS", "Total renewable energy production, US", "trillion Btu"),
    _eia_msn("TETCBUS", "Total primary energy consumption, US", "trillion Btu"),
    {"id": "eia:retail-price:IND", "source": "EIA", "title": "US average retail price of electricity, industrial", "unit": "cents per kWh", "freq": "annual", "route": EIA_RETAIL,
     "params": {"frequency": "annual", "data[0]": "price", "facets[stateid][]": "US", "facets[sectorid][]": "IND"}, "field": "price", "check": {"stateid": "US", "sectorid": "IND"}, "title_from": None},
    {"id": "eia:retail-sales:COM", "source": "EIA", "title": "US retail sales of electricity, commercial sector", "unit": "million kWh", "freq": "annual", "route": EIA_RETAIL,
     "params": {"frequency": "annual", "data[0]": "sales", "facets[stateid][]": "US", "facets[sectorid][]": "COM"}, "field": "sales", "check": {"stateid": "US", "sectorid": "COM"}, "title_from": None},
]
# Chain 805 (session 12401): FRED is set aside. The warehouse's license verdict on FRED (warehouse/metadata/
# license_verdicts.csv, verdict 12) quotes its terms: without the Bank's prior written consent no one may "Store, cache,
# or archive any portion of the FRED Services or FRED Content" or "incorporate any FRED Content in any database"; a
# run's report keeps its series in the internal table thesis_runs, which is that. The warehouse's own FRED tables were
# retired on the same verdict. The entries stay here, unused, for the day written consent is held.
FRED_SET_ASIDE = [
    # FRED (session 175): monthly series of the Federal Reserve Bank of St. Louis's database, each by its id, the title
    # as FRED lists it (fredgraph.csv carries none)
    _fred("MCOILWTICO", "Crude Oil Prices: West Texas Intermediate (WTI) - Cushing, Oklahoma", "dollars per barrel"),
    _fred("MHHNGSP", "Henry Hub Natural Gas Spot Price", "dollars per million BTU"),
    _fred("GASREGM", "US Regular All Formulations Gas Price", "dollars per gallon"),
    _fred("PNRGINDEXM", "Global Price of Energy Index", "index 2016=100"),
    _fred("IPG211S", "Industrial Production: Mining: Oil and Gas Extraction (NAICS = 211)", "index 2017=100"),
    _fred("CAPUTLG211S", "Capacity Utilization: Mining: Oil and Gas Extraction (NAICS = 211)", "percent of capacity"),
    _fred("IPUTIL", "Industrial Production: Utilities (NAICS = 2211,2)", "index 2017=100"),
    _fred("IPG2211S", "Industrial Production: Utilities: Electric Power Generation, Transmission, and Distribution (NAICS = 2211)", "index 2017=100"),
    _fred("CES1021100001", "All Employees, Oil and Gas Extraction", "thousands of persons"),
    _fred("CES4422000001", "All Employees, Utilities", "thousands of persons"),
    _fred("CES2023700001", "All Employees, Heavy and Civil Engineering Construction", "thousands of persons"),
    _fred("PCU211211", "Producer Price Index by Industry: Oil and Gas Extraction", "index Dec 1985=100"),
    _fred("PCU22112211", "Producer Price Index by Industry: Electric Power Generation, Transmission and Distribution", "index Dec 1990=100"),
    _fred("PCU333611333611", "Producer Price Index by Industry: Turbine and Turbine Generator Set Units Manufacturing", "index Dec 1984=100"),
    _fred("TLPWRCONS", "Total Construction Spending: Power in the United States", "millions of dollars, seasonally adjusted annual rate"),
    _fred("CUSR0000SEHF01", "Consumer Price Index for All Urban Consumers: Electricity in U.S. City Average", "index 1982-1984=100"),
    _fred("CUSR0000SEHF02", "Consumer Price Index for All Urban Consumers: Utility (Piped) Gas Service in U.S. City Average", "index 1982-1984=100"),
    _fred("GS10", "Market Yield on U.S. Treasury Securities at 10-Year Constant Maturity, Quoted on an Investment Basis", "percent"),
]
BY_ID = {e["id"]: e for e in OUTSIDE}
# The publishers named by the owner that a run does not request, and why (session 169). _bls() stays for the day BLS's
# robots.txt allows the API path.
LEFT = {"Census": "a Census API key is required: api.census.gov answers a keyless request with HTTP 302 to its missing_key.html page "
                  "(10 October 2026), and the root .env holds no Census key (a free one is given at api.census.gov/data/key_signup.html)",
        "BLS": "api.bls.gov's robots.txt disallows every path to every agent, and www.bls.gov refused the request for its terms (HTTP 403)"}
FRED_CSV = "https://fred.stlouisfed.org/graph/fredgraph.csv?id="
FRED_TERMS = ("FRED Services Terms of Use, fred.stlouisfed.org/legal/, read 10 October 2026: non-commercial, educational and personal use; "
              "research, downloading and individual visualizations allowed; scripts or bots forbidden only when excessive or disruptive")
# Census's terms: "This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau."
CENSUS_NOTICE = "This product uses the Census Bureau Data API but is not endorsed or certified by the Census Bureau."
CBP_YEARS = (2019, 2020, 2021, 2022)


# ---------------------------------------------------------------------------------------------
# the warehouse's catalog (no request)
# ---------------------------------------------------------------------------------------------

def _read(path):
    import pandas as pd
    with open(path, encoding="utf-8") as f:
        head = []
        for ln in f:
            if not ln.startswith("#"):
                break
            head.append(ln)
    return pd.read_csv(path, skiprows=len(head), dtype=str, keep_default_na=False), "".join(head)


# The ERW's own summaries a run may draw (chain 805), each by the variables that read plainly year by year, with the
# words a chart's title needs. Left out: the cohort tables (a queue's requests by the year they entered, whose "active"
# or "withdrawn" counts are the status now of that year's entrants, not a backlog), the forecasts' revisions and the
# pipeline's snapshot cells: read by their column names alone they were misread (the runs of 4 December 2026).
# chain 825 (run 53088e titled a trend "Approved to energize mw, large load fell in 19 June 2026"): a source table whose
# column names read badly as a chart's title, with the words a reader needs (the place is in the words)
TITLE_WORDS = {
    ("ercot_large_load_status", "approved_to_energize_mw"): "large loads with ERCOT's approval to energize",
    # chain 875 (reader A of datacenter try 6: "5,115 MW on 17 November 2026", the day ERCOT published October's peak):
    # each value is dated by the report that gives it, and the title says so
    ("ercot_large_load_status", "observed_nonsimultaneous_peak_mw"): "ERCOT's approved large loads' own monthly peaks added together, as ERCOT reported them on each date",
    ("ercot_large_load_status", "observed_simultaneous_peak_mw"): "ERCOT's approved large loads at their highest hour together",
    ("ercot_large_load_status", "new_submissions_mw"): "large-load requests newly submitted to ERCOT, MW",
    ("ercot_large_load_status", "new_submissions_count"): "large-load requests newly submitted to ERCOT",
    # run 148211: "Time adjusted capacity, nuclear, all rose in 2025"
    ("eia_capacity_factors_annual", "eia_epa_cf:nuclear:all", "time_adjusted_capacity"): "US nuclear capacity in operation (the year's monthly average)",
    ("iso_curtailment_monthly", "caiso:ISO", "curtailed_solar_mwh"): "CAISO solar output curtailed in the month",
    # chain 975 (both curtailment readers: nothing said why the power is curtailed): the part CAISO puts down to local congestion
    ("iso_curtailment_monthly", "caiso:ISO", "curtailed_solar_local_mwh"): "CAISO solar output curtailed because of local congestion in the month",
    ("iso_curtailment_monthly", "caiso:ISO", "curtailed_wind_mwh"): "CAISO wind output curtailed in the month",
    ("iso_curtailment_monthly", "spp:SPP", "curtailed_solar_mwh"): "SPP solar output curtailed in the month",
    ("iso_curtailment_monthly", "spp:SPP", "curtailed_wind_mwh"): "SPP wind output curtailed in the month",
    ("iso_curtailment_monthly", "caiso:ISO", "share_curtailed_pct"): "share of CAISO's wind and solar output curtailed in the month",
    ("iso_curtailment_monthly", "spp:SPP", "share_curtailed_pct"): "share of SPP's wind and solar output curtailed in the month",
    ("eia_capacity_factors_annual", "eia_epa_cf:nuclear:all", "capacity_factor"): "US nuclear capacity factor",
    # chain 905 (the fit check, warehouse/thesis/fit.py): the series of derived tables offered from 14 December 2026, each
    # titled with what it counts and where, so that a chart's title and a Fact say exactly that
    ("ercot_storage_dam_awards_monthly", "ercot:esr_fleet", "revenue_total_usd_per_mw"): "day-ahead revenue per MW of ERCOT's battery fleet in the month (energy and ancillary services awarded day-ahead)",
    ("ercot_storage_dam_awards_monthly", "ercot:esr_fleet", "revenue_ancillary_usd_per_mw"): "day-ahead ancillary service revenue per MW of ERCOT's battery fleet in the month",
    ("ercot_storage_dam_awards_monthly", "ercot:esr_fleet", "revenue_energy_usd_per_mw"): "day-ahead energy revenue per MW of ERCOT's battery fleet in the month (energy sold less energy bought)",
    ("ercot_storage_dam_awards_monthly", "ercot:esr_fleet", "mw"): "MW of ERCOT's battery fleet in its day-ahead disclosures, the month's average",
    ("ercot_as_prices_monthly", "ercot:RRS", "mcpc_dam_mean"): "ERCOT's day-ahead price of Responsive Reserve capacity, the month's hourly average",
    ("ercot_as_prices_monthly", "ercot:ECRS", "mcpc_dam_mean"): "ERCOT's day-ahead price of ERCOT Contingency Reserve capacity, the month's hourly average",
    ("ercot_as_prices_monthly", "ercot:REGUP", "mcpc_dam_mean"): "ERCOT's day-ahead price of Regulation Up capacity, the month's hourly average",
    ("ercot_as_prices_monthly", "ercot:REGDN", "mcpc_dam_mean"): "ERCOT's day-ahead price of Regulation Down capacity, the month's hourly average",
    ("ercot_as_prices_monthly", "ercot:NSPIN", "mcpc_dam_mean"): "ERCOT's day-ahead price of Non-Spinning Reserve capacity, the month's hourly average",
    ("caiso_curtailment_profile", "caiso:ISO", "battery_charging_mwh"): "energy CAISO's batteries charged in the month",
    ("iso_queue_snapshot_summary", "iso_queue:caiso", "withdrawn_count"): "requests withdrawn from CAISO's interconnection queue in the year, by the queue's own withdrawal date",
    ("iso_queue_snapshot_summary", "iso_queue:caiso", "withdrawn_mw"): "MW of requests withdrawn from CAISO's interconnection queue in the year, by the queue's own withdrawal date",
    ("iso_queue_snapshot_summary", "iso_queue:caiso", "completed_count"): "requests in CAISO's interconnection queue that reached operation in the year",
    ("iso_queue_snapshot_summary", "iso_queue:ercot", "completed_count"): "requests in ERCOT's interconnection queue that reached operation in the year",
    ("iso_queue_snapshot_summary", "iso_queue:ercot", "completed_mw"): "MW of requests in ERCOT's interconnection queue that reached operation in the year",
    ("iso_queue_snapshot_summary", "iso_queue:ercot", "entered_count"): "requests entering ERCOT's interconnection queue in the year",
    ("afdc_station_counts_annual", "afdc_st:US", "ev_ports_dc_fast"): "DC fast charging ports in the United States, public and private, near the end of December",
    ("afdc_station_counts_annual", "afdc_st:US", "ev_ports_level2"): "Level 2 charging ports in the United States, public and private, near the end of December",
    ("afdc_station_counts_annual", "afdc_st:US", "ev_locations"): "electric vehicle charging locations in the United States, public and private, near the end of December",
}
# chain 905 (LNG run a50a44: "one US LNG terminal (series code YCAM-Z00)"): EIA's points of exit for LNG, named as EIA's
# own series names them (the table's header, eia:natural-gas/move/poe2)
# chain 930 (both readers of LNG try 1 of chain 930: the owners of the terminals not named): the owner where a page of
# the niche's store names it (DOE Order 5418 of May 2026: the Plaquemines LNG Terminal, "constructed and operated by its
# affiliate Venture Global Plaquemines LNG, LLC"; Cheniere's release of its SPL Expansion decision: "Cheniere is
# developing an expansion at Corpus Christi")
_LNG_EXIT = {"YSPL": "Sabine Pass, LA (Cheniere's terminal)", "YCRP": "Corpus Christi, TX (Cheniere's terminal)", "YCAM": "Cameron, LA", "YFPT": "Freeport, TX",
             "YCCPL": "Cameron (Calcasieu Pass), LA", "YPLAQ": "Plaquemines, LA (Venture Global's terminal)", "YCPT": "Cove Point, MD",
             "YELBA": "Elba Island, GA", "YGPT": "Golden Pass, TX"}
TITLE_WORDS[("eia_gas_trade_monthly", "eia:N9133US2", "export_volume")] = "US LNG exports in the month, all terminals (EIA)"
for _c, _n in _LNG_EXIT.items():
    TITLE_WORDS[("eia_lng_exports_monthly", f"eia:NGM_EPG0_ENG_{_c}-Z00_MMCF", "export_volume")] = f"LNG exports from {_n} in the month (EIA, point of exit)"
    TITLE_WORDS[("eia_lng_exports_monthly", f"eia:NGM_EPG0_PNG_{_c}-Z00_DMCF", "export_price")] = f"price of LNG exported from {_n} in the month (EIA, point of exit)"
# chain 906 (Part D, the niches that fit made ready for their writer: "rins generated, d3", "registrations ev, United
# States" and "price purchased total, United States" stood in the writer's list): the own series of five niches the fit
# check passes, in the publisher's own words (each row's node: "Cellulosic Biofuel", "Electric (EV)", "Foreign-origin
# uranium", "Total purchased (weighted-average price)", ...; each table's header for the rest)
TITLE_WORDS.update({
    ("home_solar_net_metering_annual", "home_solar:US", "systems"): "homes with solar panels on net metering at the end of the year, United States (EIA)",
    ("home_solar_net_metering_annual", "home_solar:US", "systems_added"): "homes with solar panels on net metering added in the year, net, United States (EIA)",
    ("epa_rfs_rins_monthly", "epa_rfs:d3", "rins_generated"): "cellulosic biofuel (D3) RINs generated in the month, imports included (EPA)",
    ("carb_lcfs_credit_prices", "carb:lcfs_credit", "credit_price_weekly_avg"):
        "California's Low Carbon Fuel Standard credit price, the week's volume-weighted average of credit transfers (CARB)",
    ("afdc_vehicle_registrations_annual", "afdc_reg:US", "registrations_ev"):
        "light-duty electric vehicles (EV, not plug-in hybrids) registered in the United States (DOE AFDC)",
    ("eia_small_scale_solar_monthly", "small_scale_solar:US", "residential_capacity_added"): "home solar capacity added in the month in the United States, net (EIA's estimate)",
    ("eia_retail_electricity_prices", "eia:retail_price:US:RES", "retail_price"): "average price US homes pay for electricity, by month (EIA)",
    ("eia_net_metering_monthly", "home_solar_monthly:US", "third_party_homes_added_steps_out"):
        "homes with solar owned by a company that files as an owner with EIA, added in the month, net (one large correction left out)",
    ("eia_small_scale_solar_monthly", "small_scale_solar:US", "residential_capacity"): "home solar capacity in place in the United States at the end of the month (EIA's estimate)",
    ("caiso_curtailment_causes_monthly", "caiso:ISO", "solar_local_share_pct"): "share of CAISO's curtailed solar output put down to local congestion, by month",
    ("epa_rin_prices_weekly", "epa_rin:d3", "price_weekly_avg"): "average price of a cellulosic (D3) fuel credit, by week (EPA)",
    ("epa_rin_prices_weekly", "epa_rin:d4", "price_weekly_avg"): "average price of a biomass-based diesel (D4) fuel credit, by week (EPA)",
    ("lbnl_interconnection_queue", "lbnl_geothermal:US", "geothermal_requested_mw"): "geothermal capacity that asked for a grid connection in the year, United States (Berkeley Lab)",
    ("onrr_revenue_monthly", "onrr_geothermal_bonus:US", "geothermal_bonus_bids"): "what companies paid the US government in bonus bids for new geothermal leases in the year (Office of Natural Resources Revenue)",
    ("geothermal_additions_annual", "geothermal_additions:US", "added_mw"): "nameplate capacity of the US geothermal generating units that started in the year (EIA)",
    ("crude_price_gap_monthly", "crude_price_gap:brent_wti", "brent_over_wti"): "what a barrel of Brent crude cost above US crude (WTI at Cushing), averaged over the days of the month that have both prices (EIA)",
    ("us_lng_capacity_annual", "lng_capacity:us", "baseload_shipping"): "liquefaction capacity of the US LNG plants that had begun shipping by the end of the year, in normal running (EIA)",
    ("interconnection_phases_annual", "queue:us:all", "request_to_agreement_median_months"): "median months from interconnection request to signed agreement, US power projects by the year they signed (Berkeley Lab)",
    ("interconnection_phases_annual", "queue:us:all", "agreement_to_operation_median_months"): "median months from signed interconnection agreement to operation, US power projects by the year they began operating (Berkeley Lab)",
    ("queue_outcomes_annual", "queue:us:all", "cohort_withdrawn_mw_pct"): "share of the MW entering US queues in each year that had withdrawn by the end of 2025 (Berkeley Lab)",
    ("queue_outcomes_annual", "queue:us:all", "cohort_operating_mw_pct"): "share of the MW entering US queues in each year that had reached operation by the end of 2025 (Berkeley Lab)",
    ("eia_wood_pellets_monthly", "eia_wood_pellets:export:US", "export_quantity"): "wood pellets US manufacturers sold for export in the month (EIA)",
    ("eia_wood_pellets_monthly", "eia_wood_pellets:production:US-TOTAL:WPU", "production"): "utility wood pellets made in the US in the month (EIA)",
    ("eia_wood_pellets_monthly", "eia_wood_pellets:export:US", "export_price"): "price of US wood pellet exports in the month (EIA)",
    ("eia_wood_pellets_monthly", "eia_wood_pellets:sales:US-TOTAL", "domestic_price"): "price of wood pellets sold in the US in the month (EIA)",
    ("eia_wood_pellets_monthly", "eia_wood_pellets:capacity:US-TOTAL", "facilities"): "wood pellet facilities in the US in the month (EIA)",
    # chain 975 (session 31010; both verdicts on biodiesel try 1: EPA's credits count imported fuel under "made in the US"):
    # what US plants made and what was imported, apart, each by EIA's own series
    ("eia_biofuels_supply_monthly", "eia_biofuels_supply:M_EPOORDO_YNP_NUS_MBBL", "biofuels_plant_net_production"): "renewable diesel made at US biofuels plants in the month (EIA)",
    ("eia_biofuels_supply_monthly", "eia_biofuels_supply:M_EPOORDB_YNP_NUS_MBBL", "biofuels_plant_net_production"): "biodiesel made at US biofuels plants in the month (EIA)",
    ("eia_biofuels_supply_monthly", "eia_biofuels_supply:M_EPOORDO_IM0_NUS-Z00_MBBL", "imports"): "US imports of renewable diesel in the month (EIA)",
    ("eia_biofuels_supply_monthly", "eia_biofuels_supply:M_EPOORDB_IM0_NUS-Z00_MBBL", "imports"): "US imports of biodiesel in the month (EIA)",
    ("eia_uranium_marketing_annual", "eia_uranium:us", "purchased_foreign_origin"):
        "foreign-origin uranium bought by US reactor owners and operators in the year (EIA)",
    ("eia_uranium_marketing_annual", "eia_uranium:us", "price_purchased_total"):
        "weighted-average price of the uranium US reactor owners and operators bought in the year (EIA)",
    ("eia_uranium_marketing_annual", "eia_uranium:us", "enrichment_foreign_origin"):
        "foreign-origin enrichment services bought by US reactor owners and operators in the year (EIA)",
    ("eia_uranium_marketing_annual", "eia_uranium:us", "enrichment_price"):
        "average price of the enrichment services US reactor owners and operators bought in the year (EIA)",
    # chain 975 (session 31013): where the uranium and the enrichment come from: what the US makes itself, and Russia by name
    ("eia_uranium_supply_annual", "eia_uranium_supply:us", "us_production"): "uranium concentrate (U3O8) produced in the United States in the year (EIA)",
    ("eia_uranium_supply_annual", "eia_uranium_supply:us", "enrichment_total"): "all enrichment services bought by US reactor owners and operators in the year (EIA)",
    ("eia_uranium_supply_annual", "eia_uranium_supply:us", "enrichment_from_russia"):
        "enrichment services from Russia bought by US reactor owners and operators in the year (EIA)",
    ("eia_capacity_factors_monthly", "eia_epa_cf:geothermal:all", "capacity_factor"): "US geothermal capacity factor in the month (EIA)",
    ("eia_capacity_factors_monthly", "eia_epa_cf:geothermal:all", "time_adjusted_capacity"): "US geothermal capacity in operation in the month (EIA)",
    # chain 930 (C12): drawn when the monthly capacity stands level
    ("eia_capacity_factors_annual", "eia_epa_cf:geothermal:all", "time_adjusted_capacity"): "US geothermal capacity in operation (the year's monthly average, EIA)",
})
# chain 975 (session 31012, the crude oil export niche): US exports of crude oil a month, and where they went. The table of
# destinations holds nine products and about 200 places; the crude oil sent to these seven countries alone is offered (EIA's
# destination codes; EPC0 is crude oil). EIA lists no record for a month without a shipment (China since March 2025): the
# series then has no value for that month, which is not written as a zero
_CRUDE_TO = {"NNL": "the Netherlands", "NKS": "South Korea", "NJA": "Japan", "NIN": "India", "NUK": "the United Kingdom", "NCH": "China", "NCA": "Canada"}
TITLE_WORDS[("eia_petroleum_snd_monthly", "eia_petroleum_snd:MCREXUS2", "exports_per_day")] = "US exports of crude oil, monthly (EIA)"
for _c, _n in _CRUDE_TO.items():
    TITLE_WORDS[("eia_petroleum_exports_by_destination", f"eia_petroleum_exports:NUS-{_c}:EPC0", "exports_per_day")] = f"US crude oil exported to {_n}, monthly (EIA)"
# chain 975 (session 31014, the wood pellet niche): the customs record of wood pellets leaving the US, in all and to the three
# buyers named here (the Census Bureau's country codes). It is not EIA's count of what US manufacturers sold for export, and is
# in tonnes where EIA's is in short tons: the titles say whose each is. A month in which a file lists no record for a country
# has no value, and is not written as a zero
_PELLETS_TO = {"4120": "the United Kingdom", "4210": "the Netherlands", "5880": "Japan"}
TITLE_WORDS[("census_wood_pellet_exports_monthly", "census_wood_pellets:all", "export_quantity")] = "wood pellets exported from the US in the month, customs record (US Census Bureau)"
for _c, _n in _PELLETS_TO.items():
    TITLE_WORDS[("census_wood_pellet_exports_monthly", f"census_wood_pellets:{_c}", "export_quantity")] = f"wood pellets exported from the US to {_n} in the month, customs record (US Census Bureau)"
# chain 825 (both verdicts on nuclear try 2, 6 and 6 of 10: "none of the charts measures the niche ... such as the NRC's
# approved uprates by year"): series computed from an events table of the warehouse, each from its rows as they stand.
# The NRC's list of approved power uprates (nrc_license_actions, read 23 October 2026) holds every approval to date; the
# total approved through each year is drawn to the last ended year, so the years after the latest approval stand level.
EVENT_SERIES = [
    {"id": "erw:nrc_license_actions|nrc_uprates:US|approved_mwt_cumulative", "source": "ERW", "table": "nrc_license_actions",
     "entity": "nrc_uprates:US", "variable": "approved_mwt_cumulative", "unit": "MWt", "freq": "P1Y",
     "title": "megawatts thermal of power uprates the NRC has approved in total, United States",
     # chain 875: the NRC's page prints a total beside its rows that differs from their sum (the table's header gives both);
     # the chart is the rows summed, and its source line says so
     "how": "the uprates of the NRC's list of approvals, summed row by row"},
    {"id": "erw:nrc_license_actions|nrc_uprates:US|approved_count_cumulative", "source": "ERW", "table": "nrc_license_actions",
     "entity": "nrc_uprates:US", "variable": "approved_count_cumulative", "unit": "count", "freq": "P1Y",
     "title": "power uprates the NRC has approved in total, United States",
     # chain 875: the NRC's list numbers its rows (1 to 172 as read on 23 October 2026); a reader of try 8 compared another
     # NRC page's count
     "how": "the numbered rows of the NRC's list of approved power uprates, counted"},
    # chain 905 (the fit check: the niche "projects that leave the interconnection queue" had no series of its own; the
    # cohort counts of the queue summaries are the status now of a year's entrants, not the year's withdrawals): the
    # requests Berkeley Lab's Queued Up file marks withdrawn, by the year of their withdrawal date. The file is through
    # 2025; a withdrawn request with no withdrawal date (about a third in the 2026 edition) is in no year, and the source
    # line says so
    {"id": "erw:lbnl_interconnection_queue|lbnl_withdrawn:US|withdrawn_count", "source": "ERW", "table": "lbnl_interconnection_queue",
     "entity": "lbnl_withdrawn:US", "variable": "withdrawn_count", "unit": "count", "freq": "P1Y",
     "title": "interconnection requests withdrawn in the year, United States (Berkeley Lab's Queued Up file, by withdrawal date)",
     "how": "the requests Berkeley Lab's Queued Up file marks withdrawn, counted by the year of their withdrawal date; a withdrawn request with no withdrawal date is counted in no year"},
    {"id": "erw:lbnl_interconnection_queue|lbnl_withdrawn:US|withdrawn_mw", "source": "ERW", "table": "lbnl_interconnection_queue",
     "entity": "lbnl_withdrawn:US", "variable": "withdrawn_mw", "unit": "MW", "freq": "P1Y",
     "title": "MW of interconnection requests withdrawn in the year, United States (Berkeley Lab's Queued Up file, by withdrawal date)",
     "how": "the capacity of the requests Berkeley Lab's Queued Up file marks withdrawn, summed by the year of their withdrawal date; a withdrawn request with no withdrawal date is counted in no year"},
    # chain 975 (session 31023, both readers of geothermal try 2: "all three trends describe the old conventional fleet"): what developers ask
    # to build, by the year they asked. A held grid's request is left out (one of 2007), and the words say so
    {"id": "erw:lbnl_interconnection_queue|lbnl_geothermal:US|geothermal_requested_mw", "source": "ERW", "table": "lbnl_interconnection_queue",
     "entity": "lbnl_geothermal:US", "variable": "geothermal_requested_mw", "unit": "MW", "freq": "P1Y",
     "title": "geothermal capacity that asked for a grid connection in the year, United States (Berkeley Lab's Queued Up file)",
     "how": "the geothermal capacity of the requests in Berkeley Lab's Queued Up file, summed by the year of the request, whatever became of them since; one developer may file several requests for one field, and most requests of earlier years were withdrawn"},
    # chain 975 (session 31024, both readers of geothermal try 3: "three of the four charts are the old fleet"): what companies pay for new
    # federal geothermal leases, the first step of a new field
    {"id": "erw:onrr_revenue_monthly|onrr_geothermal_bonus:US|geothermal_bonus_bids", "source": "ERW", "table": "onrr_revenue_monthly",
     "entity": "onrr_geothermal_bonus:US", "variable": "geothermal_bonus_bids", "unit": "million USD", "freq": "P1Y",
     "title": "bonus bids paid to the US government for geothermal leases in the year (Office of Natural Resources Revenue)",
     "how": "the bonus payments the Office of Natural Resources Revenue records on federal geothermal leases, summed over the twelve months of the year they were received; a bonus is what the winner of a lease sale pays for the lease itself, apart from its rent and royalties; a year with no bonus recorded is zero"},
]
EVENT_TABLES = {e["table"] for e in EVENT_SERIES}
HELD_REGIONS = {"PJM", "MISO", "NYISO", "ISO-NE", "SPP"}      # no figure of these grids is given out, alone or inside a small sum


def event_points(table, variable, df, now):
    """[(period, value)] of an EVENT_SERIES entry, from its events table's rows."""
    import pandas as pd
    if table == "nrc_license_actions":
        u = df[(df["event_type"] == "power_uprate") & (df["status"] == "approved")].copy()
        u["y"] = pd.to_numeric(u["event_date"].astype(str).str[:4], errors="coerce")
        u["m"] = pd.to_numeric(u["x_uprate_mwt"], errors="coerce")
        u = u.dropna(subset=["y"])
        if u.empty:
            return []
        by = u.groupby("y").agg(n=("m", "size"), mwt=("m", "sum"))
        out, n, mwt = [], 0, 0.0
        for y in range(int(by.index.min()), int(now[:4])):      # to the last ended year
            if y in by.index:
                n, mwt = n + int(by.loc[y, "n"]), mwt + float(by.loc[y, "mwt"])
            out.append((f"{y}-01-01", round(mwt, 1) if variable == "approved_mwt_cumulative" else float(n)))
        return out
    if table == "onrr_revenue_monthly":
        b = df[(df["x_lease_type"] == "Geothermal") & (df["x_land_class"] == "Federal") & (df["x_revenue_type"] == "Bonus")]
        if b.empty:
            return []
        year, usd = b["ts_utc"].astype(str).str[:4].astype(int), pd.to_numeric(b["value"], errors="coerce").fillna(0)
        through = str(df["ts_utc"].astype(str).max())      # a year whose December the file does not hold is not whole
        last = min(int(through[:4]) - (through[5:7] != "12"), int(now[:4]) - 1)
        return [(f"{y}-01-01", round(float(usd[year == y].sum()) / 1e6, 2)) for y in range(int(year.min()), last + 1)]
    if table == "lbnl_interconnection_queue" and variable == "geothermal_requested_mw":
        g = df[~df["region"].isin(HELD_REGIONS)]
        year, last = pd.to_numeric(g["q_year"], errors="coerce"), pd.to_numeric(df["q_year"], errors="coerce").max()
        mw = sum(pd.to_numeric(g[f"mw_{i}"], errors="coerce").fillna(0).where(g[f"type_{i}"] == "Geothermal", 0) for i in (1, 2, 3))
        if not mw.sum():
            return []
        first = max(int(year[mw > 0].min()), 2000)
        return [(f"{y}-01-01", round(float(mw[year == y].sum()), 1)) for y in range(first, min(int(last), int(now[:4]) - 1) + 1)]
    if table == "lbnl_interconnection_queue":
        # chain 905: the withdrawn requests by the year of their withdrawal date, to the file's own last year (its header's
        # "requests through the end of YYYY") and to the last ended year, whichever is earlier
        w = df[(df["q_status"] == "withdrawn") & (df["wd_date"].astype(str).str.match(r"^\d{4}-"))].copy()
        w["y"] = pd.to_numeric(w["wd_date"].astype(str).str[:4], errors="coerce")
        w["m"] = pd.to_numeric(w["capacity_mw"], errors="coerce")
        w = w.dropna(subset=["y"])
        if w.empty:
            return []
        last = int(now[:4]) - 1
        through = pd.to_numeric(df.get("q_year"), errors="coerce").max() if "q_year" in df.columns else None
        if through == through and through is not None:
            last = min(last, int(through))
        by = w.groupby("y").agg(n=("m", "size"), mw=("m", "sum"))
        out = []
        for y in range(max(int(by.index.min()), 2000), last + 1):
            n, mw = (int(by.loc[y, "n"]), float(by.loc[y, "mw"])) if y in by.index else (0, 0.0)
            out.append((f"{y}-01-01", round(mw, 1) if variable == "withdrawn_mw" else float(n)))
        return out
    raise RuntimeError(f"no event series for {table}")


FULL_YEARS_ONLY = {"nuclear_fleet_status"}      # chain 825: yearly rows built from daily data, drawn for ended years only
DERIVED_OK = {
    "interconnection_queue_summary": {"mw_entered": "MW of requests entering the interconnection queue in the year",
                                      "requests_entered": "requests entering the interconnection queue in the year"},
    # chain 825 (session 15201, part A2): the ERW's recomputed median (65.3 months in 2025) disagrees with Berkeley Lab's own
    # published median (60.8 months, tab 38) because the public file holds about half of the projects Berkeley Lab counts:
    # row 58 for window 1. Until it lands, the queue summary's years to operation (the same computation) and the durations'
    # MW are not offered, and the median and sample size are the publisher's own (a corrected copy, THESIS_TABLE_OVER)
    "interconnection_durations_summary": {"median_months": "median months from interconnection request to operation, generation projects (power plants, not loads) that began operating in the year (Berkeley Lab)",
                                          "projects": "projects that began operating in the year in Berkeley Lab's sample"},
    "interconnection_agreements_by_grid": {"mw_signed_in_year": "MW of interconnection agreements signed in the year",
                                           "projects_signed_in_year": "interconnection agreements signed in the year"},
    "grid_peak_vs_capacity": {"peak_demand_mw": "the year's peak hourly demand", "capacity_mw": "generating capacity online at the end of the year"},
    # chain 825 (session 15201): the capacity is the sum of each reactor's highest daily capacity in EIA's nuclear outage
    # data, not EIA's net summer capacity (99,220 MW against 96,852 MW in 2025): the title says which, so that a Fact does
    "nuclear_fleet_status": {"capacity_mw": "nuclear capacity in EIA's daily nuclear outage data (each reactor's highest day)",
                             "reactors": "reactors operating at the year's end"},
    # chain 825 (session 15201, batteries back for niches): the fleet of batteries operating at each month's end, from
    # EIA-860M (docs/methods/storage_buildout.md). The planned columns are a developer's dates, not observations: not offered
    "storage_buildout_monthly": {"battery_operating_mw": "battery storage operating at the month's end (power)",
                                 "battery_operating_mwh": "battery storage operating at the month's end (energy)",
                                 "battery_operating_mw_net_added_12m": "battery storage power added, net, in the twelve months to the month"},
    "carbon_intensity_monthly": None,
    "state_generation_mix_monthly": None,
    "iso_curtailment_monthly": None,
    # chain 905 (the fit check, warehouse/thesis/fit.py, 14 December 2026): derived tables that measure a niche's own
    # question, each with the variables that read plainly month by month or year by year (titles in TITLE_WORDS). ERCOT's
    # battery fleet as its 60-day disclosures give it: what the fleet was awarded
    # day-ahead, per MW of the fleet (docs/methods/ercot_storage_dam_awards.md); the duration classes are not offered (a class's MW
    # moves as resources join it: ENTITY_ONLY)
    "ercot_storage_dam_awards_monthly": {"revenue_total_usd_per_mw": "day-ahead revenue per MW", "revenue_ancillary_usd_per_mw": "day-ahead ancillary revenue per MW",
                                         "revenue_energy_usd_per_mw": "day-ahead energy revenue per MW", "mw": "MW of the fleet"},
    # ERCOT's reserve prices by month: the mean of the day-ahead clearing prices for capacity (the maximum and minimum
    # are one hour each, not offered)
    "ercot_as_prices_monthly": {"mcpc_dam_mean": "day-ahead clearing price for capacity, the month's hourly average"},
    # CAISO's batteries charging, beside its curtailment (the hourly profile columns are not offered)
    "caiso_curtailment_profile": {"battery_charging_mwh": "energy CAISO's batteries charged in the month"},
    # the queues' own yearly counts: withdrawn, reached operation and entered in the year, by the queue's own dates
    # (one snapshot a grid; the snapshot's own rows are not offered: YEARLY_ROWS_ONLY)
    "iso_queue_snapshot_summary": {"withdrawn_count": "requests withdrawn in the year", "withdrawn_mw": "MW withdrawn in the year",
                                   "completed_count": "requests that reached operation in the year", "completed_mw": "MW that reached operation in the year",
                                   "entered_count": "requests entering the queue in the year"},
    # chain 975 (session 31002): what became of the requests, by the year they entered, from Berkeley Lab's file whole
    # (docs/methods/queue_outcomes.md); the withdrawals by date are not offered (C32: two thirds of them are dated)
    "queue_outcomes_annual": {"cohort_withdrawn_mw_pct": "share of the MW that entered the queue in the year and has since withdrawn",
                              "cohort_operating_mw_pct": "share of the MW that entered the queue in the year and has since reached operation"},
    # chain 975 (session 31021): why CAISO's solar output is curtailed (docs/methods/caiso_curtailment_causes_monthly.md)
    "caiso_curtailment_causes_monthly": {"solar_local_share_pct": "local congestion's share of CAISO's curtailed solar output in the month"},
    # chain 975 (session 31019): EPA's own weekly average of the prices of fuel credits (docs/methods/epa_rin_prices_weekly.md)
    "epa_rin_prices_weekly": {"price_weekly_avg": "the average price of the credit in the week"},
    # chain 975 (session 31022): new geothermal units by the year they started (docs/methods/geothermal_additions_annual.md)
    "geothermal_additions_annual": {"added_mw": "capacity of the geothermal units that started in the year"},
    # chain 975 (session 31020): what Brent costs above US crude (docs/methods/crude_price_gap_monthly.md)
    "crude_price_gap_monthly": {"brent_over_wti": "what Brent crude cost above US crude (WTI) in the month"},
    # chain 975 (session 31018): home solar by month, EIA's estimate for every utility (docs/methods/eia_small_scale_solar_monthly.md)
    # chain 975 (session 31015): homes whose panels a company owns, the companies that file with EIA only (docs/methods/eia_net_metering_monthly.md)
    "eia_net_metering_monthly": {"third_party_homes_added_steps_out": "homes with solar owned by a company that files as an owner with EIA, added in the month, net"},
    "eia_small_scale_solar_monthly": {"residential_capacity_added": "home solar capacity added in the month, net", "residential_capacity": "home solar capacity in place at the end of the month"},
    # chain 975 (sessions 31016, 31017): what the US LNG plants can make, from EIA's list of trains; the two parts of the wait to
    # connect, Berkeley Lab's own yearly medians (docs/methods/us_lng_capacity_annual.md, interconnection_phases_annual.md)
    "us_lng_capacity_annual": {"baseload_shipping": "liquefaction capacity of the US LNG plants that had begun shipping by the end of the year"},
    "interconnection_phases_annual": {"request_to_agreement_median_months": "median months from interconnection request to signed agreement, by the year of the agreement",
                                      "agreement_to_operation_median_months": "median months from signed agreement to operation, by the year operation began"},
    # chain 975 (session 31005): homes with solar on net metering, equal to EIA's published total (docs/methods/home_solar_net_metering.md)
    "home_solar_net_metering_annual": {"systems": "homes with solar panels on net metering at the end of the year",
                                       "systems_added": "homes with solar panels on net metering added in the year, net"},
    # chain 975 (session 31010): a source table, named here so that it is offered before the coverage file names it
    # (docs/methods/eia_biofuels_supply.md)
    "eia_biofuels_supply_monthly": {"biofuels_plant_net_production": "fuel made at US biofuels plants in the month", "imports": "US imports in the month"},
    # chain 975 (session 31012): two source tables of more places than the catalog takes whole (warehouse_catalog's 40),
    # offered for the crude oil exports named in ENTITY_ONLY and nothing else
    "eia_petroleum_snd_monthly": {"exports_per_day": "US exports per day in the month"},
    "eia_petroleum_exports_by_destination": {"exports_per_day": "US exports per day in the month"},
    # chain 975 (session 31013): two of the table's series, named here so that it is offered before the coverage file names it
    # (docs/methods/eia_uranium_supply.md). Russia's holds six years (2020 to 2025; SHORT_YEARLY)
    "eia_uranium_supply_annual": {"us_production": "uranium concentrate produced in the United States in the year",
                                  "enrichment_total": "all enrichment services bought by US reactor owners and operators in the year",
                                  "enrichment_from_russia": "enrichment services from Russia bought by US reactor owners and operators in the year"},
    # chain 975 (session 31014): the customs record of wood pellets, the tonnage alone, for the places named in ENTITY_ONLY
    # (docs/methods/census_wood_pellet_exports.md)
    "census_wood_pellet_exports_monthly": {"export_quantity": "wood pellets exported from the US in the month"},
    # chain 975: 372 states and sectors, more than the catalog takes whole; the price US homes pay, which both home solar readers of try 4 missed
    "eia_retail_electricity_prices": {"retail_price": "average price paid for electricity, by month"},
}
# chain 975 (session 31010): a unit's code in a table, and the words a report prints for it (the same figure)
UNIT_WORDS = {"kbbl": "thousand barrels", "kbbl/d": "thousand barrels a day", "t": "tonnes"}
# chain 905: tables whose coverage interval names snapshot rows beside yearly ones; only the yearly rows are offered
YEARLY_ROWS_ONLY = {"iso_queue_snapshot_summary", "us_lng_capacity_annual"}
# Chain 975 (session 31002): a series by the year requests ENTERED a queue is settled only some years later: a request of 2023
# has had two years to withdraw, one of 2010 fifteen, so the last years always seem to fall. The last entry year drawn is the
# one the method note calls settled (docs/methods/queue_outcomes.md, "Recent years are not settled"), and such a series is
# current by its publisher's edition, not by its last year (fit.currency)
SETTLED_TO = {"queue_outcomes_annual": 2018}
# Chain 975 (session 31005, the stage's own trial on home solar): Tracking the Sun's last year is a stub (California 83 systems
# in 2024 after 280,412 in 2023), drawn as a collapse and, by its date, taken for current. Its last whole year is where it is
# read to, and it is as old as that year says
FULL_YEARS_ONLY.add("epa_rfs_fuel_annual")      # EPA's credit year in progress is part of a year
LAST_WHOLE = {"lbnl_tracking_the_sun": 2023}
# chain 905: a derived table offered for some of its entities only
ENTITY_ONLY = {"ercot_storage_dam_awards_monthly": {"ercot:esr_fleet"},
               "eia_retail_electricity_prices": {"eia:retail_price:US:RES"},
               "eia_petroleum_snd_monthly": {"eia_petroleum_snd:MCREXUS2"},      # chain 975 (session 31012): crude oil alone
               "eia_petroleum_exports_by_destination": {f"eia_petroleum_exports:NUS-{c}:EPC0" for c in _CRUDE_TO},
               "census_wood_pellet_exports_monthly": {f"census_wood_pellets:{c}" for c in ("all", *_PELLETS_TO)}}
FULL_YEARS_ONLY.add("iso_queue_snapshot_summary")      # the queues' snapshots of October 2026 hold part of 2026
# chain 905 (storage try 1, run 402deb: "USD 50 per MW in September 2026, down 90%", a month of which the table held two
# days): a table whose monthly sums count the days it held is drawn for whole months only, by its own day counts
WHOLE_MONTHS_ONLY = {"ercot_storage_dam_awards_monthly": ("days_held", "days_in_month")}


# Session 12410 (window 3's hostile read T9): a change computed from one project or a handful ("26.9 months in 1999" was one
# project; "255 MW in 1995" one request). A variable of a summary whose rows count the projects or requests it is computed
# from is not drawn from, or to, a year that counts fewer than MIN_COUNT of them: such years at either end are left out.
COUNT_OF = {("interconnection_durations_summary", "median_months"): "projects",
            ("interconnection_durations_summary", "p25_months"): "projects",
            ("interconnection_durations_summary", "p75_months"): "projects",
            ("interconnection_durations_summary", "mw"): "projects",
            ("interconnection_durations_summary", "median_months_5y"): "projects_5y",
            ("interconnection_queue_summary", "on_median_years_to_operation"): "on_requests_dated",
            ("interconnection_queue_summary", "mw_entered"): "requests_entered",
            ("interconnection_agreements_by_grid", "mw_signed_in_year"): "projects_signed_in_year"}
MIN_COUNT = 5


def thin_ends(pts, counts, log=None, what=""):
    """The points without the leading and trailing years whose count (counts: {period: n}, a period missing counts 0) is
    under MIN_COUNT, each left out logged. A year in between stays: it is drawn, and the change is read end to end."""
    n = lambda p: counts.get(str(p[0])[:10]) or 0      # noqa: E731
    i, j = 0, len(pts)
    while i < j and n(pts[i]) < MIN_COUNT:
        i += 1
    while j > i and n(pts[j - 1]) < MIN_COUNT:
        j -= 1
    gone = list(pts[:i]) + list(pts[j:])
    if gone and log:
        log(f"    {what}: {len(gone)} year(s) counting fewer than {MIN_COUNT} projects or requests not used as a first or last value "
            f"({', '.join(f'{str(p[0])[:4]}: {counts.get(str(p[0])[:10]) or 0:g}' for p in gone)})")
    return list(pts[i:j])


# Session 12410 (window 3's hostile read T10): R2 drew one Berkeley Lab measure twice, as years (the queue summary) and as
# months (the durations summary): 5.44 years is 65.3 months. A trend is not drawn with a series that measures what an
# earlier trend's chart already measures: the same id, the same table, entity and variable, or a pair named here.
SAME_MEASURE = {("interconnection_queue_summary", "on_median_years_to_operation"): "median time from request to operation",
                ("interconnection_durations_summary", "median_months"): "median time from request to operation",
                # chain 825 (run 148211 drew both as two trends): the fleet's capacity, by EIA's monthly survey and by its
                # daily outage file, is one measure; a tuple names the place both keys share
                ("eia_capacity_factors_annual", "time_adjusted_capacity"): ("nuclear fleet capacity", "US", "eia_epa_cf:nuclear:all"),
                ("nuclear_fleet_status", "capacity_mw"): ("nuclear fleet capacity", "US", "nuclear_fleet:US")}


def measure_key(e):
    """What a catalog entry measures, as a key two entries share when they draw the same thing."""
    if e.get("source") == "ERW":
        same = SAME_MEASURE.get((e.get("table"), e.get("variable")))
        parts = str(e.get("entity", "")).split(":")
        if isinstance(same, tuple):      # (measure, place, the one entity it holds for)
            if str(e.get("entity", "")) == same[2]:
                return ("measure", same[0], same[1])
            same = None
        if same and (len(parts) < 3 or parts[2] == "all"):
            return ("measure", same, parts[1] if len(parts) > 1 else parts[0])
        return ("erw", e.get("table"), e.get("entity"), e.get("variable"))
    return ("id", e.get("id"))


def one_chart_a_measure(picks, by_id, log=None, per_table=2):
    """{trend: pick} without a pick whose series measures what a lower trend's pick measures, each refusal logged.
    per_table (chain 930): the charts one table may give, two unless the niche's fit rule says more."""
    out, seen, tables = {}, {}, {}
    for n in sorted(picks):
        e = by_id.get(picks[n]["id"]) or {"id": picks[n]["id"]}
        k = measure_key(e)
        if k in seen:
            if log:
                log(f"  trend {n}: {picks[n]['id']} measures what trend {seen[k][0]}'s chart ({seen[k][1]}) measures; the trend is not drawn")
            continue
        # chain 825 (run 53088e drew three of four trends from ERCOT's one large-load report, two of them its two peaks):
        # at most two charts from one table
        t = e.get("table") if e.get("source") == "ERW" else None
        # chain 845 (both readers of storage try 5: "Texas is named and not measured"; the table's national total and
        # California had taken its two charts, and ERCOT's own series was refused as the third): a place's series takes
        # the chart of the national total of the same variable, which is the sum the places make
        if t and tables.get(t, 0) >= per_table and not str(e.get("entity", "")).startswith("us:"):
            tot = next((m for m in out if (by_id.get(out[m]["id"]) or {}).get("table") == t
                        and str((by_id.get(out[m]["id"]) or {}).get("entity", "")).startswith("us:")
                        and (by_id.get(out[m]["id"]) or {}).get("variable") == e.get("variable")), None)
            if tot is not None:
                if log:
                    log(f"  trend {tot}: {out[tot]['id']} is the national total of what trend {n}'s series ({picks[n]['id']}) measures in one place, "
                        f"and the table {t} has {per_table} charts; the place is drawn and the total is not")
                seen = {k_: v for k_, v in seen.items() if v[0] != tot}
                del out[tot]
                tables[t] -= 1
        if t and tables.get(t, 0) >= per_table:
            if log:
                log(f"  trend {n}: {picks[n]['id']} would be chart {per_table + 1} from the table {t}; the trend is not drawn")
            continue
        if t:
            tables[t] = tables.get(t, 0) + 1
        seen[k] = (n, picks[n]["id"])
        out[n] = picks[n]
    return out


_STORED = None


def stored_titles(folder=None):
    """Chain 975: the titles of the series a new niche's frame named, each read by a second reader against what the series
    counts (lists/store/niches/, new_niche.py): {id: title}. Read once."""
    global _STORED
    if _STORED is None or folder:
        got, base = {}, folder or os.path.join(os.path.dirname(os.path.abspath(__file__)), "lists", "store", "niches")
        for name in sorted(os.listdir(base)) if os.path.isdir(base) else ():
            if name.endswith(".json"):
                with open(os.path.join(base, name), encoding="utf-8") as f:
                    got.update({x["id"]: x["title"] for x in json.load(f).get("own") or [] if x.get("title")})
        if folder:
            return got
        _STORED = got
    return _STORED


def title_of(table, entity, variable):
    """A series' title as a chart shows it: what it measures, then where, without the warehouse's codes."""
    if (table, entity, variable) in TITLE_WORDS:      # chain 905: the words written for one series stand first
        return TITLE_WORDS[(table, entity, variable)]
    if f"erw:{table}|{entity}|{variable}" in stored_titles():
        return stored_titles()[f"erw:{table}|{entity}|{variable}"]
    words = (DERIVED_OK.get(table) or {}).get(variable) if isinstance(DERIVED_OK.get(table), dict) else None
    own = TITLE_WORDS.get((table, entity, variable)) or TITLE_WORDS.get((table, variable)) or next((e["title"] for e in EVENT_SERIES if (e["table"], e["entity"], e["variable"]) == (table, entity, variable)), None)
    if not words and own:
        return own      # the words name the place already
    what = words or variable.replace("_", " ")
    where = str(entity).split(":", 1)[1] if ":" in str(entity) else str(entity)
    where = where.replace(":", ", ").replace("_", " ")
    where = {"us": "United States", "US": "United States", "us, all": "United States, all technologies", "nus": "United States"}.get(where, where)
    # chain 930 (C37, the time to connect packet of chain 930: "... that began operating in the year (Berkeley Lab), ercot"):
    # a grid's code is written as the grid writes its name
    head, _, rest = where.partition(", ")
    head = GRID_NAMES.get(head.lower(), head)
    where = f"{head}, {rest}" if rest else head
    return f"{what}, {where}"


GRID_NAMES = {"ercot": "ERCOT", "caiso": "CAISO", "pjm": "PJM", "miso": "MISO", "nyiso": "NYISO", "nyis": "NYISO",
              "isone": "ISO-NE", "iso-ne": "ISO-NE", "isne": "ISO-NE", "spp": "SPP"}


def part_months(df, table, entity):
    """Chain 905: the months (YYYY-MM-DD of ts_utc) an entity of a WHOLE_MONTHS_ONLY table held in part, by the table's
    own day counts: a month with fewer days held than its days, or with no count, is held in part."""
    held_v, full_v = WHOLE_MONTHS_ONLY[table]
    days = df[df["entity"] == entity]
    held_ = {str(t)[:10]: _num(v) for t, v in zip(days.loc[days["variable"] == held_v, "ts_utc"], days.loc[days["variable"] == held_v, "value"])}
    full_ = {str(t)[:10]: _num(v) for t, v in zip(days.loc[days["variable"] == full_v, "ts_utc"], days.loc[days["variable"] == full_v, "value"])}
    return {str(t)[:10] for t in days["ts_utc"]
            if held_.get(str(t)[:10]) is None or full_.get(str(t)[:10]) is None or held_[str(t)[:10]] < full_[str(t)[:10]]}


def _freq_of(path):
    """The one interval a table's freq column holds, "" for a mixed or a missing one."""
    df, _ = _read(path)
    got = set(df["freq"]) if "freq" in df.columns else set()
    return got.pop() if len(got) == 1 else ""


def warehouse_catalog(table_dir, log=None):
    """[entry] for each entity and variable of the warehouse's public series tables of a monthly, weekly or annual
    interval held on this machine. An entry's id is erw:<table>|<entity>|<variable>."""
    import pandas as pd
    cov_path = os.path.join(ROOT, "warehouse", "metadata", "coverage.csv")
    if not table_dir or not os.path.exists(cov_path):
        return []
    cov = pd.read_csv(cov_path, dtype=str, keep_default_na=False)
    # the source tables, and (chain 805) the ERW's own yearly and monthly summaries of the interconnection queues, the
    # generator pipeline, demand growth, peak against capacity, carbon intensity and the nuclear fleet, each computed by
    # a method note from public tables and read on its own page; their source line names the ERW table
    # chain 905: a table of yearly rows beside its snapshot rows (iso_queue_snapshot_summary, interval ";P1Y") is kept for
    # its yearly rows alone (YEARLY_ROWS_ONLY)
    keep = cov[(cov["license"] == "public") & (cov["interval"].isin(["P1M", "P1Y", "P1W"]) | cov["table"].isin(list(YEARLY_ROWS_ONLY)))
               & (((cov["derived"] == "no") & (pd.to_numeric(cov["n_nodes"], errors="coerce").fillna(999) <= 40)) | cov["table"].isin(list(DERIVED_OK)))]
    # chain 975: a corrected or a new table kept while it waits to land (THESIS_TABLE_OVER, as in pull) is read in place of the
    # warehouse's own; one the coverage file does not name yet is offered only when it is named in DERIVED_OK, here in code
    over = os.environ.get("THESIS_TABLE_OVER", "")
    waiting = [t for t in DERIVED_OK if over and t not in set(cov["table"]) and os.path.exists(os.path.join(over, t + ".csv"))]
    if waiting:
        keep = pd.concat([keep, pd.DataFrame([{"table": t, "interval": _freq_of(os.path.join(over, t + ".csv")), "license": "public"} for t in waiting])], ignore_index=True)
        if log:
            log(f"    warehouse catalog: {', '.join(waiting)} read from {over} (THESIS_TABLE_OVER): not in the coverage file yet")
    out = []
    for _, c in keep.iterrows():
        path = os.path.join(table_dir, c["table"] + ".csv")
        if over and os.path.exists(os.path.join(over, c["table"] + ".csv")):
            path = os.path.join(over, c["table"] + ".csv")
        if not os.path.exists(path):
            continue
        try:
            df, _ = _read(path)
        except Exception as exc:
            if log:
                log(f"    warehouse catalog: {c['table']} could not be read ({type(exc).__name__})")
            continue
        if not {"entity", "variable", "ts_utc", "value"} <= set(df.columns):
            continue
        if c["table"] in YEARLY_ROWS_ONLY and "freq" in df.columns:
            df = df[df["freq"] == "P1Y"]
        if c["table"] in LAST_WHOLE:
            df = df[df["ts_utc"].str[:4].astype(int) <= LAST_WHOLE[c["table"]]]
        if c["table"] in SETTLED_TO:
            df = df[df["ts_utc"].str[:4].astype(int) <= SETTLED_TO[c["table"]]]
        if c["table"] in WHOLE_MONTHS_ONLY:      # chain 905: a month held in part is no value of the catalog's span
            part_ = {(e, t) for e in df["entity"].unique() for t in part_months(df, c["table"], e)}
            df = df[[(e, t[:10]) not in part_ for e, t in zip(df["entity"], df["ts_utc"])]]
        unit = "unit" in df.columns
        g = df.groupby(["entity", "variable"] + (["unit"] if unit else []))
        for key, part in g:
            ent, var = key[0], key[1]
            if len(part) < least_points(c["table"], var):
                continue
            allowed = DERIVED_OK.get(c["table"], None) if c["table"] in DERIVED_OK else None
            if isinstance(allowed, dict) and var not in allowed:
                continue
            if c["table"] in ENTITY_ONLY and ent not in ENTITY_ONLY[c["table"]]:
                continue
            out.append({"id": f"erw:{c['table']}|{ent}|{var}", "source": "ERW", "table": c["table"], "entity": ent, "variable": var,
                        # chain 906: a table kept for its yearly rows alone (interval ";P1Y") gives its series the yearly
                        # interval, so that a run reads them as years ("50 in 1 January 2025" was written of one)
                        "unit": key[2] if unit else "", "freq": "P1Y" if c["table"] in YEARLY_ROWS_ONLY else c["interval"],
                        "title": title_of(c["table"], ent, var),
                        "span": f"{part['ts_utc'].min()[:10]} to {part['ts_utc'].max()[:10]}", "n": int(len(part))})
    for e in EVENT_SERIES:      # chain 825: series computed from an events table, when the table is on this machine
        if os.path.exists(os.path.join(table_dir, e["table"] + ".csv")):
            out.append(dict(e, span="from the table's first event to the last ended year", n=0))
    if log:
        log(f"    warehouse catalog: {len(out)} series in {len(keep)} tables of the coverage file")
    return out


# Chain 805 (session 12401): the runner of thesis.yml holds none of the warehouse's tables, so on it every trend was
# drawn from the EIA alone (the run of 4 December 2026 at 09:23 UTC drew none of its five). The catalog of the
# warehouse's series is therefore kept in this file, written on the data machine by build_catalog_file(); a runner
# reads it, and a series it picks is pulled from the table restored from the archive bucket (pull(), _restore()).
CATALOG_FILE = os.path.join(HERE, "warehouse_catalog.csv.gz")      # gzip: about 300 KB, not 3 MB of text in git
CATALOG_COLUMNS = ["table", "entity", "variable", "unit", "freq", "span", "n"]      # the id is erw:<table>|<entity>|<variable>
NARROW_TO = 150                 # the entries of the catalog one classification call reads (the whole is about 15,000)


def build_catalog_file(table_dir, path=CATALOG_FILE, log=None):
    """Write the warehouse's catalog, read from the tables in table_dir, to the file a runner reads. Returns its rows."""
    import csv
    import gzip
    cat = warehouse_catalog(table_dir, log)
    with gzip.open(path, "wt", encoding="utf-8", newline="") as f:
        f.write("# Energy Research Warehouse (ERW), Thesis Builder: the warehouse's series a trend may be drawn with "
                "(warehouse/thesis/series.py, build_catalog_file). One row a series of a public source table of a monthly, "
                f"weekly or annual interval. Written {dt.datetime.now(dt.timezone.utc):%Y-%m-%dT%H:%M:%SZ} from the tables "
                "on the data machine and docs coverage.csv; the values are read from the table itself when a run draws one.\n")
        w = csv.DictWriter(f, fieldnames=CATALOG_COLUMNS, extrasaction="ignore")
        w.writeheader()
        for e in cat:
            w.writerow(e)
    return cat


def file_catalog(path=CATALOG_FILE):
    """The catalog as the file holds it ([] when there is no file)."""
    import gzip
    import pandas as pd
    if not os.path.exists(path):
        return []
    with gzip.open(path, "rt", encoding="utf-8") as f:
        df = pd.read_csv(f, skiprows=1, dtype=str, keep_default_na=False)      # one comment line, by count (a '#' may be in a name)
    out = []
    for r in df.to_dict("records"):
        out.append({"id": f"erw:{r['table']}|{r['entity']}|{r['variable']}", "source": "ERW", "table": r["table"], "entity": r["entity"], "variable": r["variable"], "unit": r["unit"],
                    "freq": r["freq"], "title": title_of(r["table"], r["entity"], r["variable"]), "span": r["span"], "n": int(r["n"] or 0)})
    return out


# The tables of US publishers, by the first word of the table's name (the coverage file holds no country). A table not
# named here is offered after them when the run's geography is the United States or not given.
US_PREFIXES = {"home", "eia", "eia930", "eia861", "eia860", "eia860m", "eia923", "eia411", "eia861m", "ercot", "caiso", "nyiso", "isone", "spp", "pjm",
               "miso", "ferc", "ferc714", "epa", "egrid", "lbnl", "nrc", "census", "ornl", "doe", "usgs", "usbr", "onrr", "boem", "bsee", "afdc",
               "frb", "wapa", "bpa", "cftc", "msha", "blm", "carb", "cec", "noaa", "nrel", "nlr", "usace", "usaspending", "uswtdb", "uspvdb",
               "usdm", "treasury", "fhwa", "fema", "irs", "hifld", "rggi", "rrc", "texas", "nhc", "ntd", "wfigs", "nrcs", "dbedt"}


def is_us(table):
    return str(table).split("_", 1)[0] in US_PREFIXES


WORD = re.compile(r"[a-z][a-z0-9]{2,}")
STOP = {"the", "and", "for", "with", "from", "that", "this", "into", "over", "are", "its", "per", "all", "not", "new", "use", "used",
        "market", "markets", "growth", "share", "trend", "trends", "rising", "increase", "increasing", "demand", "year", "years", "total"}


def _words(text):
    out = set()
    for w in WORD.findall(str(text).lower().replace("_", " ")):
        if w in STOP:
            continue
        out.add(w[:-1] if len(w) > 4 and w.endswith("s") else w)
    return out


# Words of a niche that no series' name holds, and the words of the series that measure its subject (chain 805: the
# datacenter niche of 4 December 2026 was offered only capacity factors). Added after the stop words are taken out.
SYN = {
    "datacenter": {"peak", "load", "interconnection", "queue", "commercial", "retail"},
    "interconnection": {"queue", "agreement", "durations"},
    "access": {"interconnection", "queue"},
    "geothermal": {"geothermal"},
}


PLACE_WORDS = {"us", "u", "s", "united", "state", "states", "america", "american", "national", "all", "nation", "country", "eia", "erw"}


def shares_subject(title, entry):
    """Does the series name the trend's subject? At least one word of the trend's title (less the stop and place words)
    in the series' title, table, entity or variable. Chain 805: a trend "Projects and wells in development" was drawn
    with geothermal capacity in operation (the second geothermal run of 4 December 2026); such a pair is not drawn."""
    want = _words(title) - PLACE_WORDS
    have = _words(f"{entry.get('title', '')} {entry.get('table', '')} {entry.get('entity', '')} {entry.get('variable', '')}") - PLACE_WORDS
    return bool(want & have)


def narrow(cat, text, n=NARROW_TO, us_first=True, primary=""):
    """The n entries of the catalog that share the most words with the primary text (the niche: each of its words counts
    ten) and with the text (the notes or the trends), the outside entries always kept. us_first: a US publisher's table,
    or a US-wide entity, ranks first. A long catalog cannot be read by one small call; nothing is picked here, only
    fewer lines are offered."""
    want, first = _words(text), _words(primary)
    for w in list(first):
        first |= SYN.get(w, set())
    outside =[e for e in cat if e.get("source") != "ERW"]
    scored = []
    for e in cat:
        if e.get("source") != "ERW":
            continue
        have = _words(f"{e.get('table', '')} {e.get('entity', '')} {e.get('variable', '')} {e.get('title', '')}")
        hit = 10 * len(first & have) + len(want & have)
        if not hit:
            continue
        us = 0
        if us_first:
            us = (2 if is_us(e.get("table")) else 0) + (1 if re.search(r"(^|[^a-z])(us|usa|nus|us-total|lower 48|us48|national)([^a-z]|$)", str(e.get("entity", "")).lower()) else 0)
        scored.append((us > 0, hit, us, e.get("n", 0), e, len(first & have)))
    # session 14500: the niche's own words first, then a US table, then the other words. A US table with one loose word
    # no longer ranks above a grid's table that names the niche's subject (California's curtailment, in a table whose
    # name does not say US, never reached a transmission niche's list of eighty).
    scored.sort(key=lambda x: (-min(x[5], 3), -int(x[0]), -x[1], -x[2], -x[3], x[4]["id"]))
    return [s[4] for s in scored[:max(0, n - len(outside))]] + outside


def catalog(table_dir, log=None):
    here = warehouse_catalog(table_dir, log)
    # With no table on the machine (the runner), the file's catalog is offered only when THESIS_CATALOG_FILE=1: a table
    # is then rebuilt from the archive bucket, which took 12 minutes for a table of 374 rows on 4 December 2026, so five
    # picks could pass the job's 40 minutes. Off, the runner offers the outside series alone, as before chain 805.
    if not here and os.environ.get("THESIS_CATALOG_FILE") == "1":
        here = file_catalog()
        if log:
            log(f"    warehouse catalog: no table on this machine; {len(here)} series from {os.path.relpath(CATALOG_FILE, ROOT)}")
    elif not here and log:
        log("    warehouse catalog: no table on this machine; the outside series alone are offered")
    return here + [dict(e) for e in OUTSIDE]


def _restore(table, table_dir, log=None):
    """A table the runner does not hold, rebuilt from the archive bucket into table_dir (warehouse/archive/restore.py,
    --from-bucket, the service key the runner holds). Raises when it cannot be rebuilt."""
    import subprocess
    os.makedirs(table_dir, exist_ok=True)
    out = os.path.join(table_dir, table + ".csv")
    p = subprocess.run([sys.executable, os.path.join(ROOT, "warehouse", "archive", "restore.py"), table, "--from-bucket", "--out", out],
                       capture_output=True, text=True, timeout=600)
    if p.returncode != 0 or not os.path.exists(out):
        raise RuntimeError(f"the table {table} could not be rebuilt from the archive: {(p.stderr or p.stdout).strip()[-200:]}")
    if log:
        log(f"    {table}: rebuilt from the archive bucket for this run")
    return out


def lines(cat):
    """The catalog as the classification call reads it: one line an entry."""
    out = []
    for e in cat:
        span = f"; {e['span']}" if e.get("span") else ""
        out.append(f"{e['id']} | {e['source']} | {e['title']} | {e['unit'] or 'unit not stated'} | {e['freq']}{span}")
    return "\n".join(out)


# ---------------------------------------------------------------------------------------------
# the pull of one series
# ---------------------------------------------------------------------------------------------

def _num(v):
    try:
        x = float(str(v).replace(",", ""))
    except (TypeError, ValueError):
        return None
    return x if x == x and abs(x) != float("inf") else None


# Chain 930 (C25, RNG try 2 of chain 930: "16,423,338 cellulosic biofuel (D3) RINs generated in September 2026, 85.6%
# fewer than ... September 2025", from EPA's file of 14 October 2026, against 135,891,289 in August; D4, D5 and D6 held
# their run that month). A table whose header says its latest figures are partial or change when reports are corrected
# may end on a month still being reported: its last month is not drawn when it is below a third of the median of the
# three months before it. Every other table, and any last value within that bound, is drawn as it is.
STILL_REPORTED_WORDS = re.compile(r"\b(?:latest (?:year|month)s? (?:is|are) partial|figures change|still being reported|preliminary)\b", re.I)
STILL_REPORTED_SHARE = 1 / 3


def still_reported(entry, pts, head, log=None):
    """The points without a last month still being reported (see STILL_REPORTED_WORDS); pts unchanged otherwise."""
    if (len(pts) < 4 or str(entry.get("freq", "")).upper() not in ("P1M", "MONTHLY") or not STILL_REPORTED_WORDS.search(head or "")
            or any(v is None for _, v in pts[-4:])):
        return pts
    before = sorted(v for _, v in pts[-4:-1])[1]
    if before > 0 and pts[-1][1] < before * STILL_REPORTED_SHARE:
        if log:
            log(f"    {entry['id']}: {str(pts[-1][0])[:7]} is {pts[-1][1]:,.0f}, below a third of the three months before it "
                f"(median {before:,.0f}), and the table says its latest figures are partial or change; not drawn")
        return pts[:-1]
    return pts


def table_now(table):
    """A whole table as a run reads it: the copy that waits to land (THESIS_TABLE_OVER), else the warehouse's own."""
    over = os.environ.get("THESIS_TABLE_OVER", "")
    for folder in ([over] if over else []) + [os.path.join(ROOT, "warehouse", "output"), os.path.join(ROOT, "runs", "thesis_tables")]:
        if os.path.exists(os.path.join(folder, table + ".csv")):
            return _read(os.path.join(folder, table + ".csv"))[0]
    raise FileNotFoundError(f"{table}: no copy at hand")


def pull(entry, count, table_dir=None, log=None, raw_dir=None):
    """{id, source, title, unit, freq, url, retrieved, points: [[period, value]], cut, note}. Raises on a failure."""
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    src = entry["source"]
    counts = None
    if src == "ERW":
        path = os.path.join(table_dir, entry["table"] + ".csv")
        # chain 825 (session 15201): a corrected copy of a table, kept while its fix waits to land (THESIS_TABLE_OVER names
        # the folder; the run's log and the state name the copy read), is read in place of the warehouse's own
        over = os.environ.get("THESIS_TABLE_OVER", "")
        if over and os.path.exists(os.path.join(over, entry["table"] + ".csv")):
            path = os.path.join(over, entry["table"] + ".csv")
            if log:
                log(f"    {entry['table']}: read from the corrected copy {path} (THESIS_TABLE_OVER), not the warehouse's own")
        if not os.path.exists(path):
            path = _restore(entry["table"], os.path.join(ROOT, "runs", "thesis_tables"), log)      # never into warehouse/output
        df, head = _read(path)
        if entry["table"] in EVENT_TABLES:      # chain 825: a series computed from an events table's rows
            import pandas as pd
            ev = event_points(entry["table"], entry["variable"], df, now)
            df = pd.DataFrame({"entity": entry["entity"], "variable": entry["variable"], "unit": entry.get("unit", ""),
                               "ts_utc": [p for p, _ in ev], "value": [v for _, v in ev]})
        part = df[(df["entity"] == entry["entity"]) & (df["variable"] == entry["variable"])]
        if entry["table"] in YEARLY_ROWS_ONLY and "freq" in part.columns:      # chain 905: the yearly rows alone
            part = part[part["freq"] == "P1Y"]
        if entry["table"] in LAST_WHOLE:
            part = part[part["ts_utc"].str[:4].astype(int) <= LAST_WHOLE[entry["table"]]]
        if entry["table"] in SETTLED_TO:
            late = sorted({t[:4] for t in part["ts_utc"] if int(t[:4]) > SETTLED_TO[entry["table"]]})
            if log and late:
                log(f"    {entry['id']}: {', '.join(late)} not drawn: requests that entered so late are not settled")
            part = part[part["ts_utc"].str[:4].astype(int) <= SETTLED_TO[entry["table"]]]
        if entry["table"] in WHOLE_MONTHS_ONLY:      # chain 905: months the table held in part are not drawn
            part_ = part_months(df, entry["table"], entry["entity"])
            if log and set(part["ts_utc"].str[:10]) & part_:
                log(f"    {entry['id']}: {', '.join(t[:7] for t in sorted(set(part['ts_utc'].str[:10]) & part_))} held in part (days held below the month's days); not drawn")
            part = part[~part["ts_utc"].str[:10].isin(part_)]
        # session 12410 (window 3's hostile read T2): a publisher's projection (eia411's x_projected, made in 2016) is
        # not an observation, and is not drawn as one
        if "x_projected" in part.columns:
            part = part[part["x_projected"].astype(str).str.lower() != "projected"]
        if entry.get("unit") and "unit" in df.columns:
            if entry["unit"] == "percent" and not (part["unit"] == "percent").any():      # a saved run's series, shown in percent from the table's ratio
                entry = dict(entry, unit="ratio")
            code = next((c for c, w in UNIT_WORDS.items() if w == entry["unit"]), None)      # a saved run's series, its unit in words
            if code and not (part["unit"] == entry["unit"]).any():
                entry = dict(entry, unit=code)
            part = part[part["unit"] == entry["unit"]]
        pts = sorted((r["ts_utc"][:10], _num(r["value"])) for _, r in part.iterrows())
        if entry["table"] in FULL_YEARS_ONLY and pts and pts[-1][0][:4] == now[:4]:
            # chain 825 (both verdicts on run 1a6cba: "94 reactors operating at the year's end in 2026", on 10 December):
            # a yearly figure built from daily data is drawn only for a year that has ended
            if log:
                log(f"    {entry['id']}: the year {now[:4]} has not ended; its value is not drawn")
            pts = [p for p in pts if p[0][:4] != now[:4]]
        cv = COUNT_OF.get((entry["table"], entry["variable"]))      # session 12410 (T9): the counts the values rest on
        if cv:
            cnt = df[(df["entity"] == entry["entity"]) & (df["variable"] == cv)]
            counts = {r["ts_utc"][:10]: (_num(r["value"]) or 0) for _, r in cnt.iterrows()}
        retrieved = (re.search(r"[Rr]etrieved[^0-9]*(\d{4}-\d{2}-\d{2})", head) or [None, ""])[1]
        if not retrieved:      # chain 825: "Retrieved: 20261023T205539Z (UTC)"
            m = re.search(r"[Rr]etrieved[^0-9]*(\d{4})(\d{2})(\d{2})T", head)
            retrieved = f"{m.group(1)}-{m.group(2)}-{m.group(3)}" if m else ""
        # chain 905 (reader a of storage try 2: October 2026's reserve prices, from a table retrieved on 20 October, set
        # against a whole October 2025): a month that had not ended when its table was retrieved is not drawn
        if (str(entry.get("freq", "")).upper() in ("P1M", "MONTHLY") and pts and retrieved
                and str(pts[-1][0])[:7] == retrieved[:7] and entry["table"] not in WHOLE_MONTHS_ONLY):
            if log:
                log(f"    {entry['id']}: {str(pts[-1][0])[:7]} had not ended when the table was retrieved ({retrieved}); not drawn")
            pts = pts[:-1]
        pts = still_reported(entry, pts, head, log)
        url, note = f"erw:{entry['table']}", f"ERW table {entry['table']}"
    elif src == "EIA":
        key = os.environ.get("EIA_API_KEY") or _env_key("EIA_API_KEY")
        if not key:
            raise RuntimeError("EIA_API_KEY is not set")
        params = dict(entry["params"], **{"sort[0][column]": "period", "sort[0][direction]": "asc", "length": "5000"})
        url = entry["route"] + "?" + urllib.parse.urlencode(params)
        if not robots_ok(url, count, log):
            raise RuntimeError("robots.txt of api.eia.gov does not allow it")
        status, body = get(url + "&api_key=" + urllib.parse.quote(key), count, log, raw_dir)
        if status != 200:
            raise RuntimeError(f"EIA answered HTTP {status}: {body[:200]!r}")
        rows = json.loads(body)["response"]["data"]
        for r in rows:
            for k, v in entry["check"].items():
                if str(r.get(k)) != v:
                    raise RuntimeError(f"EIA's answer names {k}={r.get(k)!r}, not the {v!r} asked for")
        if entry.get("title_from") and rows and rows[0].get(entry["title_from"]):
            entry = dict(entry, title=rows[0][entry["title_from"]] + (f" ({entry['title']})" if entry["title_from"] == "fuelTypeDescription" else ""))
        units = {r.get(entry["field"] + "-units") or r.get("unit") for r in rows if r.get(entry["field"] + "-units") or r.get("unit")}
        if len(units) == 1:
            entry = dict(entry, unit=units.pop())
        pts = [(str(r["period"]), _num(r.get(entry["field"]))) for r in rows]
        retrieved, note = now, "EIA API v2"
    elif src == "BLS":
        url = f"https://api.bls.gov/publicAPI/v1/timeseries/data/{entry['series']}"
        if not robots_ok(url, count, log):
            raise RuntimeError("robots.txt of api.bls.gov does not allow it")
        status, body = get(url, count, log, raw_dir)
        j = json.loads(body) if status == 200 else {}
        if j.get("status") != "REQUEST_SUCCEEDED":
            raise RuntimeError(f"BLS answered HTTP {status}, {j.get('status')}: {' '.join(j.get('message') or [])[:200]}")
        s = j["Results"]["series"][0]
        if s.get("seriesID") != entry["series"]:
            raise RuntimeError(f"BLS's answer is series {s.get('seriesID')}, not {entry['series']}")
        pts = sorted((f"{d['year']}-{d['period'][1:]}", _num(d["value"])) for d in s["data"] if re.fullmatch(r"M(0[1-9]|1[0-2])", d["period"]))
        retrieved, note = now, "BLS public data API v1"
    elif src == "FRED":
        url = FRED_CSV + urllib.parse.quote(entry["series"])
        if not robots_ok(url, count, log):
            raise RuntimeError("robots.txt of fred.stlouisfed.org does not allow it")
        status, body = get(url, count, log, raw_dir)
        if status != 200:
            raise RuntimeError(f"FRED answered HTTP {status}: {body[:200]!r}")
        pts = parse_fredgraph(body, entry["series"])
        retrieved, note = now, "FRED, Federal Reserve Bank of St. Louis (fredgraph.csv)"
    elif src == "Census":
        pts, url = [], ""
        for year in CBP_YEARS:
            u = f"https://api.census.gov/data/{year}/cbp?" + urllib.parse.urlencode({"get": "ESTAB,NAICS2017_LABEL", "for": "us:*", "NAICS2017": entry["naics"]})
            if not robots_ok(u, count, log):
                raise RuntimeError("robots.txt of api.census.gov does not allow it")
            status, body = get(u, count, log, raw_dir)
            if status != 200:
                if log:
                    log(f"    Census CBP {year}: HTTP {status}; the year is left out")
                continue
            t = json.loads(body)
            row = dict(zip(t[0], t[1]))
            pts.append((str(year), _num(row.get("ESTAB"))))
            entry = dict(entry, title=f"US establishments, NAICS {entry['naics']} ({row.get('NAICS2017_LABEL', '').strip()})")
            url = u
        retrieved, note = now, "Census County Business Patterns API"
    else:
        raise RuntimeError(f"no puller for {src}")
    pts = [[p, v] for p, v in pts if v is not None]
    if len(pts) < 3:
        raise RuntimeError(f"{len(pts)} values: too few to draw")
    keep = MAX_YEARS if entry.get("freq") in ("annual", "P1Y") else MAX_POINTS
    cut = len(pts) > keep
    # chain 975 (both crude readers: April 2026's 6,438, the highest week since the count began in 1991, told as "the highest
    # of any week from May 2022", where the drawn span opens): what the whole of a cut series holds
    record = {"from": str(pts[0][0]), "high": max(pts, key=lambda p: p[1]), "low": min(pts, key=lambda p: p[1])} if cut else None
    pts = pts[-keep:]
    if counts is not None:      # session 12410 (T9): after the cut, so the first year drawn is never a thin one
        pts = thin_ends(pts, counts, log, entry["id"])
        if len(pts) < 3:
            raise RuntimeError(f"{len(pts)} values counting {MIN_COUNT} or more: too few to draw")
    unit = entry.get("unit") or ""
    pts, unit, note = ratio_as_percent(pts, unit, note)
    unit = UNIT_WORDS.get(unit, unit)
    return {"id": entry["id"], "source": src, "title": entry["title"], "unit": unit, "freq": entry["freq"], "url": redact(url),
            "retrieved": retrieved, "points": pts, "cut": cut, "note": note, **({"record": record} if record and unit == UNIT_WORDS.get(entry.get("unit") or "", entry.get("unit") or "") else {})}


def ratio_as_percent(pts, unit, note=""):
    """A series its table keeps as a ratio between 0 and 1 (a capacity factor of 0.911) is handed on in percent (91.1):
    the same figure as its publisher prints it. Chain 845: both readers of the nuclear report of 10 December met
    "0.911" beside the publisher's own "91%". Any other series is returned as it came."""
    if (unit or "").strip().lower() != "ratio" or not pts or not all(isinstance(v, (int, float)) and 0 <= v <= 1 for _p, v in pts):
        return pts, unit, note
    return [[p, round(v * 100, 4)] for p, v in pts], "percent", (note + "; " if note else "") + "the table's ratio shown as percent"


def parse_fredgraph(body, sid):
    """The points of a fredgraph.csv answer: its header must be observation_date and the series asked for (an answer
    naming another series is refused); a "." is a missing value and is left out; every other value as published."""
    text = body.decode("utf-8", "replace").lstrip("\ufeff")
    lines_ = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if not lines_ or lines_[0].split(",") != ["observation_date", sid]:
        raise RuntimeError(f"FRED's answer is headed {lines_[0][:80] if lines_ else 'nothing'!r}, not observation_date,{sid}")
    pts = []
    for ln in lines_[1:]:
        parts = ln.split(",")
        if len(parts) != 2 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", parts[0]):
            raise RuntimeError(f"FRED's answer holds a line that is not a date and a value: {ln[:60]!r}")
        if parts[1] == ".":
            continue
        pts.append((parts[0], _num(parts[1])))
    return pts


def _env_key(name):
    try:
        from dotenv import dotenv_values
        return dotenv_values(os.path.join(ROOT, ".env")).get(name)
    except ImportError:
        return None


_FLOW_UNIT = re.compile(r"Wh\b|\b(?:M{0,2}cf|Bcf|bbl|barrels?|tons?|tonnes|gallons|M{0,2}Btu)\b")


def year_to_date(vals, unit, plain=str, title=""):
    """Chain 845 (a reader of storage try 4: one month's curtailment set against the same month a year before, "747%
    more" off a low month, while the report never gave the year's total its own values show): for a monthly series of
    energy (a unit in Wh), the sum of the latest year's months to date and of the same months a year earlier, with the
    change between them, when every one of those months is held in both years. Else nothing.
    Chain 930 (C82, RNG try 5 of chain 930: the writer titled D3 RINs by January to August and had no sum of 2025's
    months, which the writer's values left out): any monthly flow is summed as well, a volume (cubic feet, barrels,
    tons, gallons, Btu) or a count whose title says it is the month's ("RINs generated in the month"); never a price,
    a share, a rate or a level (a unit with "/", "per" or "%", MW, a running count)."""
    unit = unit or ""
    flow = bool(re.search(r"Wh\b", unit)) or (not re.search(r"/|\bper\b|%|\bpct\b|USD", unit) and (
        bool(_FLOW_UNIT.search(unit)) or bool(re.search(r"\bin the month\b", title or "", re.I))))
    if not flow or not vals or not re.fullmatch(r"\d{4}-\d{2}-01", str(vals[-1][0])[:10]):
        return []
    by = {str(p)[:7]: float(v) for p, v in vals}
    year, last_m = int(str(vals[-1][0])[:4]), int(str(vals[-1][0])[5:7])
    now = [by.get(f"{year}-{m:02d}") for m in range(1, last_m + 1)]
    then = [by.get(f"{year - 1}-{m:02d}") for m in range(1, last_m + 1)]
    if last_m < 3 or None in now or None in then or not sum(then):
        return []
    a, b = sum(then), sum(now)
    c = (b - a) / abs(a) * 100
    months = f"January to {MONTH_NAMES[last_m - 1]}"
    return [f"sum of {months} {year}: {plain(round(b, 3))}; sum of {months} {year - 1}: {plain(round(a, 3))}; "
            f"change in the year to date, {months} {year - 1} to {months} {year}: {c:.0f}% ({c:.1f}%)"]


MONTH_NAMES = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def clean_unit(s):
    return str(s.get("unit") or "").strip()


def metric_ton(s):
    """The latest value of a price per short ton, per metric ton; else None. Chain 975 (reader a of pellets try 4: USD 203.47 a
    short ton set against contracts of USD 200 to 220 a metric ton, which turns the comparison round)."""
    vals = [p[1] for p in s.get("points") or [] if p[1] is not None]
    return vals[-1] / 0.90718474 if vals and clean_unit(s) == "USD/short_ton" else None


def describe(s, for_writer=False):
    """The series' numbers as text, for the literal-number check of the sentence written about it: every value with
    its period, then the first and the latest value and the change between them, as the sentence may state them."""
    pts = s["points"]
    first, last = pts[0], pts[-1]
    plain = lambda v: str(int(v)) if float(v).is_integer() else f"{v:.6f}".rstrip("0").rstrip(".")      # noqa: E731  never in exponent form
    lines_ = [f"{p}: {plain(v)}" for p, v in pts]
    extra = []
    if first[1]:
        ch = (last[1] - first[1]) / abs(first[1]) * 100
        extra = [f"change from {first[0]} to {last[0]}: {ch:.0f}% ({ch:.1f}%)", f"ratio {last[1] / first[1]:.1f}"]
    # Session 14500 (6 December 2026): the changes a reader asks of a series first, so that the sentence may state them
    # and the number check finds them: from the period before the latest, from the same period a year earlier (a
    # series within the year), and since its highest value; and the highest and lowest values with their periods.
    def change(a, b, words):
        if a[1] and a[0] != b[0]:
            c = (b[1] - a[1]) / abs(a[1]) * 100
            # chain 905 (reader a of storage try 2: "It is 100% below its highest value"): a fall that rounds to all of it
            # is given as what is left, which a reader can say ("less than 1% of it")
            left = f"; the latest is {abs(b[1] / a[1]) * 100:.2g}% of it, say \"less than 1% of\"" if round(c) <= -99 and abs(b[1] / a[1]) < 0.01 else ""
            extra.append(f"{words} {a[0]} to {b[0]}: {c:.0f}% ({c:.1f}%), a difference of {plain(round(b[1] - a[1], 6))}{left}")
    vals = [p for p in pts if p[1] is not None]
    if s.get("record"):
        rec = s["record"]
        extra.append(f"the values above are the latest of a longer series, held from {rec['from'][:10]}; of all of it the highest is {plain(rec['high'][1])} ({str(rec['high'][0])[:10]}) and the lowest {plain(rec['low'][1])} ({str(rec['low'][0])[:10]})")
    recent = annual = False
    if len(vals) >= 3:
        # within the year (monthly, weekly) the period before is a season away: only the year-earlier change is given
        # an annual series is one by its frequency: a warehouse table writes a year as 2025-01-01, the EIA's API as 2025
        annual = str(s.get("freq", "")).lower() in ("p1y", "annual", "a", "yearly") or len(str(last[0])) <= 4
        dated = str(last[0])[:4].isdigit()
        back = lambda n: next((p for p in vals if str(p[0]) == f"{int(str(last[0])[:4]) - n}{str(last[0])[4:]}"), None) if dated else None      # noqa: E731
        if annual:
            change(vals[-2], last, "change from the period before,")
        year_ago = back(1)
        if year_ago is not None and year_ago[0] != vals[-2][0]:
            change(year_ago, last, "change from a year earlier,")
            recent = True
        # an annual series long enough: the change over five and over ten years (a reader's "how fast lately", where the
        # first year of a long series is decades back)
        if annual:
            for n, words in ((5, "change over five years,"), (10, "change over ten years,")):
                then = back(n)
                if then is not None and then[0] != first[0]:
                    change(then, last, words)
                    recent = True
        elif dated:      # chain 975 (pellets try 4: a month of a series from 2016, and its doubling since told nowhere)
            for n, words in ((5, "change over five years, the same month,"), (10, "change over ten years, the same month,")):
                then = back(n)
                if then is not None:
                    change(then, last, words)
        if metric_ton(s) is not None:
            extra.append(f"the latest in metric tons: {metric_ton(s):.2f} ({metric_ton(s):.0f}) {clean_unit(s).replace('short_ton', 'metric ton')}")
        extra += year_to_date(vals, s.get("unit") or "", plain, s.get("title") or "") if not annual else []
        hi, lo = max(vals, key=lambda p: p[1]), min(vals, key=lambda p: p[1])
        extra.append(f"highest value {plain(hi[1])} in {hi[0]}; lowest value {plain(lo[1])} in {lo[0]}")
        if hi[0] not in (first[0], last[0]):
            change(hi, last, "change since the highest value,")
    if for_writer and recent:
        # the writer is shown the last twelve values and no change from a first year decades back: it then states the
        # five- or ten-year change (the check's own text, for_writer False, keeps every value and every change)
        extra = [x for x in extra if not x.startswith(f"change from {first[0]} to ") and not x.startswith("ratio ")]
        lines_ = lines_[-13:]
    if for_writer and annual:
        # a yearly value is the year's (the warehouse stamps it with the year's first day): the writer reads "2026", and
        # does not write "on 1 January 2026"
        lines_ = [re.sub(r"\b(\d{4})-01-01\b", r"\1", x) for x in lines_]
        extra = [re.sub(r"\b(\d{4})-01-01\b", r"\1", x) for x in extra]
    return f"{s['title']} ({s['unit']}), {s['source']}: " + "; ".join(lines_ + extra) + f"; {len(pts)} values"
