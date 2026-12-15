"""Chain 906, session 22114 (Part C goes on): the large-load run reads contract_mw as a fixed block (large.py)."""
from pathlib import Path

p = Path("package/src/erw/private/large.py")
s = p.read_text(encoding="utf-8")


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (s.count(a), a[:90])
    s = s.replace(a, b)


# ---- constants
rep('''INTERVAL_COLUMNS = ["ts_utc", "local_start", "month", "energy_mwh", "mw", "hub_usd_per_mwh", "at_hub_usd",
                    "contract_usd_per_mwh", "contract_share_pct", "contracted_usd", "rest_at_hub_usd",
                    "on_contract_usd", "average_kg_per_mwh", "average_t", "marginal_kg_per_mwh", "marginal_t"]''',
    '''INTERVAL_COLUMNS = ["ts_utc", "local_start", "month", "energy_mwh", "mw", "hub_usd_per_mwh", "at_hub_usd",
                    "contract_usd_per_mwh", "contract_share_pct", "contracted_usd", "rest_at_hub_usd",
                    "on_contract_usd", "average_kg_per_mwh", "average_t", "marginal_kg_per_mwh", "marginal_t",
                    "contract_mw", "block_mwh", "on_block_usd"]''')
rep('''            "intervals_contract_above_hub", "carbon_intervals", "energy_carbon_mwh", "average_t",
            "average_kg_per_mwh", "average_mean_kg_per_mwh", "marginal_t", "marginal_kg_per_mwh",
            "marginal_mean_kg_per_mwh", "marginal_less_average_t"]
COUNT_KEYS = ("intervals", "priced", "on_terms", "compared", "intervals_contract_above_hub", "carbon_intervals")''',
    '''            "intervals_contract_above_hub", "carbon_intervals", "energy_carbon_mwh", "average_t",
            "average_kg_per_mwh", "average_mean_kg_per_mwh", "marginal_t", "marginal_kg_per_mwh",
            "marginal_mean_kg_per_mwh", "marginal_less_average_t",
            "block_compared", "block_energy_mwh", "block_contract_mwh", "block_at_hub_usd", "on_block_usd",
            "on_block_usd_per_mwh", "block_less_hub_usd", "block_less_hub_usd_per_mwh", "block_bought_mwh",
            "block_sold_mwh", "intervals_load_below_block"]
COUNT_KEYS = ("intervals", "priced", "on_terms", "compared", "intervals_contract_above_hub", "carbon_intervals",
              "block_compared", "intervals_load_below_block")''')
rep('''    "marginal_less_average_t": "tCO2",
}''', '''    "marginal_less_average_t": "tCO2",
    "block_compared": "count", "block_energy_mwh": "MWh", "block_contract_mwh": "MWh", "block_at_hub_usd": "USD",
    "on_block_usd": "USD", "on_block_usd_per_mwh": "USD/MWh", "block_less_hub_usd": "USD",
    "block_less_hub_usd_per_mwh": "USD/MWh", "block_bought_mwh": "MWh", "block_sold_mwh": "MWh",
    "intervals_load_below_block": "count",
}''')
rep('''TERMS_READ = ("contract_price", "contract_share")''',
    '''TERMS_READ = ("contract_price", "contract_share")
# the term contract_mw, typed as contract_power in MW (intake.TERMS): read when the terms hold it, as a fixed block
# (chain 906, session 22114). Without it the block's figures are empty and the answer says so.
BLOCK = "contract_power"''')

# ---- large_rows
rep('''    terms in force at the interval's start. The CO2: the interval's energy at the rate of the hour it starts in
    (average) and at the profile's rate for its month and local standard hour (marginal), in tonnes."""''',
    '''    terms in force at the interval's start. The fixed block, when terms holds contract_power: the block's energy
    (its MW for the interval's length) at the contract's price, and the load's energy above the block bought, or below
    it sold, at the hub's price in the same interval. The CO2: the interval's energy at the rate of the hour it starts
    in (average) and at the profile's rate for its month and local standard hour (marginal), in tonnes."""''')
rep('''        else:
            r["contracted_usd"] = r["rest_at_hub_usd"] = r["on_contract_usd"] = None
''', '''        else:
            r["contracted_usd"] = r["rest_at_hub_usd"] = r["on_contract_usd"] = None
        block = _in_force(terms.get(BLOCK, []), ts)
        held = block is not None and price is not None
        r["contract_mw"] = block if held else None
        r["block_mwh"] = block * iv["minutes"] / 60.0 if held else None
        r["on_block_usd"] = (r["block_mwh"] * price + (energy - r["block_mwh"]) * r["hub_usd_per_mwh"]
                             if held and r["hub_usd_per_mwh"] is not None else None)
''')

# ---- _sums
rep('''    e_c = sum(r["energy_mwh"] for r in carbon)
    avg_t = sum(r["average_t"] for r in carbon) if carbon else None
    mar_t = sum(r["marginal_t"] for r in carbon) if carbon else None
    return {''', '''    e_c = sum(r["energy_mwh"] for r in carbon)
    avg_t = sum(r["average_t"] for r in carbon) if carbon else None
    mar_t = sum(r["marginal_t"] for r in carbon) if carbon else None
    blocked = [r for r in rows if r["on_block_usd"] is not None]
    e_b = sum(r["energy_mwh"] for r in blocked)
    b_hub = sum(r["at_hub_usd"] for r in blocked) if blocked else None
    on_block = sum(r["on_block_usd"] for r in blocked) if blocked else None
    b_less = None if on_block is None else on_block - b_hub
    return {''', n=2)
rep('''        "marginal_less_average_t": None if not carbon else mar_t - avg_t,
    }


def large_figures''', '''        "marginal_less_average_t": None if not carbon else mar_t - avg_t,
        "block_compared": len(blocked), "block_energy_mwh": e_b,
        "block_contract_mwh": sum(r["block_mwh"] for r in blocked), "block_at_hub_usd": b_hub,
        "on_block_usd": on_block, "on_block_usd_per_mwh": None if not blocked or e_b <= 0 else on_block / e_b,
        "block_less_hub_usd": b_less, "block_less_hub_usd_per_mwh": None if b_less is None or e_b <= 0 else b_less / e_b,
        "block_bought_mwh": sum(max(0.0, r["energy_mwh"] - r["block_mwh"]) for r in blocked),
        "block_sold_mwh": sum(max(0.0, r["block_mwh"] - r["energy_mwh"]) for r in blocked),
        "intervals_load_below_block": sum(1 for r in blocked if r["energy_mwh"] < r["block_mwh"]),
    }


def large_figures''')

# ---- _run_large: read the block, check its range
rep('''    limits = {"contract_price": LOAD_FIELDS[1], "contract_share": LOAD_FIELDS[2]}
    for v in TERMS_READ:''', '''    g = terms[terms["variable"] == BLOCK].sort_values("ts_utc")
    changes[BLOCK] = [(t, float(x)) for t, x in zip(g["ts_utc"], g["value"])]
    limits = {"contract_price": LOAD_FIELDS[1], "contract_share": LOAD_FIELDS[2], BLOCK: LOAD_FIELDS[0]}
    for v in TERMS_READ + (BLOCK,):''')
rep('''        "terms_read": list(TERMS_READ), "meter_minutes": step,''',
    '''        "terms_read": list(TERMS_READ), "block_term": BLOCK, "meter_minutes": step,''')

# ---- the answer
rep('''    unread = sorted(set(terms["variable"]) - set(TERMS_READ))''',
    '''    unread = sorted(set(terms["variable"]) - set(TERMS_READ) - {BLOCK})''')
rep('''        f"contract_share percent of the energy {said(changes['contract_share'])}. Each interval takes the terms in "
        "force at its start.",
    ]''', '''        f"contract_share percent of the energy {said(changes['contract_share'])}"
        + (f"; contract_mw MW {said(changes[BLOCK])}" if changes[BLOCK] else "")
        + ". Each interval takes the terms in force at its start.",
    ]''')
rep('''        f"- The contract's price was above the hub's price in {sums['intervals_contract_above_hub']} of the "
        f"{sums['compared']} intervals.",
        "",''', '''        f"- The contract's price was above the hub's price in {sums['intervals_contract_above_hub']} of the "
        f"{sums['compared']} intervals.",
        "",
    ]
    if sums["block_compared"]:
        lines += [
            "The contract as a fixed block, over the intervals with the block, its price and the hub's price",
            f"- {sums['block_compared']} of {sums['intervals']} intervals. The load's energy "
            f"{mwh(sums['block_energy_mwh'])} MWh; the block's {mwh(sums['block_contract_mwh'])} MWh (contract_mw "
            "for each interval's length).",
            f"- On the block: the block's energy at the contract's price, and the load's energy above the block bought, "
            f"or below it sold, at the hub's price in the same interval: USD {_money(sums['on_block_usd'])}, USD "
            f"{_money(sums['on_block_usd_per_mwh'])} per MWh of the load.",
            f"- The block less the hub: USD {_money(sums['block_less_hub_usd'])} (USD "
            f"{_money(sums['block_less_hub_usd_per_mwh'])} per MWh).",
            f"- Bought at the hub above the block: {mwh(sums['block_bought_mwh'])} MWh; sold at the hub below it: "
            f"{mwh(sums['block_sold_mwh'])} MWh, in {sums['intervals_load_below_block']} of the "
            f"{sums['block_compared']} intervals.",
            "",
        ]
    else:
        lines += ["- The terms hold no contract_mw in force with a price, so the contract is not figured as a fixed "
                  "block.", ""]
    lines += [''')
rep('''        f"By month, on the grid's clock ({conf['tz']})",
        "month | intervals | compared | MWh compared | at the hub USD | on the contract USD | contract less hub USD | "
        "t CO2 average | t CO2 marginal",
    ]
    for m in months:
        lines.append(f"{m['month']} | {m['intervals']} | {m['compared']} | {mwh(m['energy_mwh'])} | "
                     f"{_money(m['at_hub_usd'])} | {_money(m['on_contract_usd'])} | "
                     f"{_money(m['contract_less_hub_usd'])} | {tco2(m['average_t'])} | {tco2(m['marginal_t'])}")''',
    '''        f"By month, on the grid's clock ({conf['tz']})",
        "month | intervals | compared | MWh compared | at the hub USD | on the contract USD | contract less hub USD | "
        "on the block USD | block less hub USD | t CO2 average | t CO2 marginal",
    ]
    for m in months:
        lines.append(f"{m['month']} | {m['intervals']} | {m['compared']} | {mwh(m['energy_mwh'])} | "
                     f"{_money(m['at_hub_usd'])} | {_money(m['on_contract_usd'])} | "
                     f"{_money(m['contract_less_hub_usd'])} | {_money(m['on_block_usd'])} | "
                     f"{_money(m['block_less_hub_usd'])} | {tco2(m['average_t'])} | {tco2(m['marginal_t'])}")''')
rep('''        "- They are the Datacenters page's contract arithmetic taken interval by interval: a share of each interval's "
        "energy at the typed price, the rest at the hub's price in the same interval. A real contract has a shape, a "
        "settlement point, collateral and a term that are not here; a block of fixed megawatts is not modeled.",''',
    '''        "- They are the Datacenters page's contract arithmetic taken interval by interval: a share of each interval's "
        "energy at the typed price, the rest at the hub's price in the same interval. A real contract has a shape, a "
        "settlement point, collateral and a term that are not here.",
        "- The fixed block is a volume at the contract's price settled against the hub: the same as the load bought "
        "at the hub's price plus the block's difference between the contract's price and the hub's. A block's shape "
        "by hour, its delivery point and a cap on the energy sold back are not here.",''')
p.write_text(s, encoding="utf-8", newline="\n")
print("large.py patched")

# ---- the replication in Python (LARGE_PY)
rep('''        "marginal_less_average_t": None if not carbon else mar_t - avg_t,
    }


def main():''', '''        "marginal_less_average_t": None if not carbon else mar_t - avg_t,
        "block_compared": float(len(blocked)), "block_energy_mwh": e_b,
        "block_contract_mwh": sum(r["block_mwh"] for r in blocked), "block_at_hub_usd": b_hub,
        "on_block_usd": on_block, "on_block_usd_per_mwh": None if not blocked or e_b <= 0 else on_block / e_b,
        "block_less_hub_usd": b_less, "block_less_hub_usd_per_mwh": None if b_less is None or e_b <= 0 else b_less / e_b,
        "block_bought_mwh": sum(max(0.0, r["energy_mwh"] - r["block_mwh"]) for r in blocked),
        "block_sold_mwh": sum(max(0.0, r["block_mwh"] - r["energy_mwh"]) for r in blocked),
        "intervals_load_below_block": float(sum(1 for r in blocked if r["energy_mwh"] < r["block_mwh"])),
    }


def main():''')
rep('''COUNTS = ["intervals", "priced", "on_terms", "compared", "intervals_contract_above_hub", "carbon_intervals"]''',
    '''COUNTS = ["intervals", "priced", "on_terms", "compared", "intervals_contract_above_hub", "carbon_intervals",
          "block_compared", "intervals_load_below_block"]''')
rep('''           "marginal_less_average_t"]
EACH = ["energy_mwh", "mw", "hub_usd_per_mwh", "at_hub_usd", "contract_usd_per_mwh", "contract_share_pct",
        "contracted_usd", "rest_at_hub_usd", "on_contract_usd", "average_kg_per_mwh", "average_t",
        "marginal_kg_per_mwh", "marginal_t"]''', '''           "marginal_less_average_t", "block_energy_mwh", "block_contract_mwh", "block_at_hub_usd", "on_block_usd",
           "on_block_usd_per_mwh", "block_less_hub_usd", "block_less_hub_usd_per_mwh", "block_bought_mwh",
           "block_sold_mwh"]
EACH = ["energy_mwh", "mw", "hub_usd_per_mwh", "at_hub_usd", "contract_usd_per_mwh", "contract_share_pct",
        "contracted_usd", "rest_at_hub_usd", "on_contract_usd", "average_kg_per_mwh", "average_t",
        "marginal_kg_per_mwh", "marginal_t", "contract_mw", "block_mwh", "on_block_usd"]''')
rep('''        for name in run["terms_read"]:''', '''        for name in run["terms_read"] + [run["block_term"]]:''')
rep('''                "marginal_kg_per_mwh": m, "marginal_t": None if m is None else m * energy / 1000.0}
''', '''                "marginal_kg_per_mwh": m, "marginal_t": None if m is None else m * energy / 1000.0}
        # the fixed block: its MW for the interval's length at the contract's price, the rest at the hub's price
        block = in_force(changes.get(run["block_term"], []), start)
        held_b = block is not None and price is not None
        mine["contract_mw"] = block if held_b else None
        mine["block_mwh"] = block * step / 60.0 if held_b else None
        mine["on_block_usd"] = (mine["block_mwh"] * price + (energy - mine["block_mwh"]) * hub
                                if held_b and hub is not None else None)
''')

# ---- the replication in Stata (LARGE_DO)
rep('''foreach term in contract_price contract_share {''', '''foreach term in contract_price contract_share contract_power {''')
rep('''gen double my_on_contract = my_contracted + my_rest
''', '''gen double my_on_contract = my_contracted + my_rest
* the fixed block, when the terms hold contract_mw (typed as contract_power): its MW for the interval's length at the
* contract's price, the load's energy above or below it at the hub's price
gen double my_block_mwh = my_contract_power * `step' / 60 if !missing(my_contract_price)
gen double my_on_block = my_block_mwh * my_contract_price + (my_energy - my_block_mwh) * my_hub ///
    if !missing(my_block_mwh) & !missing(my_hub)
''')
rep('''assert reldif(my_marginal_t, marginal_t) < 0.000001 if !missing(my_marginal)
''', '''assert reldif(my_marginal_t, marginal_t) < 0.000001 if !missing(my_marginal)
assert missing(my_on_block) == missing(on_block_usd)
assert reldif(my_on_block, on_block_usd) < 0.000001 if !missing(my_on_block)
''')
rep('''gen double mar_carbon = cond(is_carbon, my_marginal_t, 0)
collapse (sum) n = one n_compared = is_compared e_all = my_energy e_compared hub_compared on_compared ///
    n_carbon = is_carbon e_carbon avg_carbon mar_carbon (mean) hub_mean = hub_price_compared, by(month)''',
    '''gen double mar_carbon = cond(is_carbon, my_marginal_t, 0)
gen byte is_block = !missing(my_on_block)
gen double on_block = cond(is_block, my_on_block, 0)
collapse (sum) n = one n_compared = is_compared e_all = my_energy e_compared hub_compared on_compared ///
    n_carbon = is_carbon e_carbon avg_carbon mar_carbon n_block = is_block on_block ///
    (mean) hub_mean = hub_price_compared, by(month)''')
rep('''assert reldif(mar_carbon, marginal_t) < 0.000001 if carbon_intervals > 0
''', '''assert reldif(mar_carbon, marginal_t) < 0.000001 if carbon_intervals > 0
assert block_compared == n_block
assert reldif(on_block, on_block_usd) < 0.000001 if block_compared > 0
''')
p.write_text(s, encoding="utf-8", newline="\n")
print("replication patched")
