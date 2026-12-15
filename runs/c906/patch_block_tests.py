"""Chain 906, session 22114: test_private_large.py holds the fixed block against the calculation by hand."""
from pathlib import Path

p = Path("package/tests/test_private_large.py")
s = p.read_text(encoding="utf-8")


def rep(a, b):
    global s
    assert s.count(a) == 1, a[:90]
    s = s.replace(a, b)


rep('''    b = dict(energy_all=0.0, energy=0.0, at_hub=0.0, contracted=0.0, rest=0.0, above=0, compared=0, prices=[],
             e_c=0.0, avg_t=0.0, mar_t=0.0, carbon=0, avg=[], mar=[])''',
    '''    b = dict(energy_all=0.0, energy=0.0, at_hub=0.0, contracted=0.0, rest=0.0, above=0, compared=0, prices=[],
             e_c=0.0, avg_t=0.0, mar_t=0.0, carbon=0, avg=[], mar=[], block=0.0, on_block=0.0, bought=0.0, sold=0.0,
             below=0)''')
rep('''                    b["prices"].append(p)
                    b["above"] += c > p
''', '''                    b["prices"].append(p)
                    b["above"] += c > p
                    # the fixed block: contract_mw 60 MW from 1 July, 15 MWh a quarter hour at the contract's price,
                    # the load's energy above it bought and below it sold at the hub's price
                    b["block"] += 15.0
                    b["on_block"] += 15.0 * c + (e - 15.0) * p
                    b["bought"] += max(0.0, e - 15.0)
                    b["sold"] += max(0.0, 15.0 - e)
                    b["below"] += e < 15.0
''')
rep('''    assert b["carbon"] == 284 and b["e_c"] == pytest.approx(b["energy_all"] - 4 * 12.5)
''', '''    assert b["carbon"] == 284 and b["e_c"] == pytest.approx(b["energy_all"] - 4 * 12.5)
    # the block is 60 MW: the 24 quarter hours at 60 MW match it, and every other compared one is below it
    assert b["block"] == 287 * 15.0 and b["bought"] == 0.0 and b["below"] == 287 - 24
    assert b["sold"] == pytest.approx(287 * 15.0 - b["energy"])
''')
rep('''        "marginal_less_average_t": b["mar_t"] - b["avg_t"],
    }
    for key, value in expected.items():''', '''        "marginal_less_average_t": b["mar_t"] - b["avg_t"],
        "block_energy_mwh": b["energy"], "block_contract_mwh": b["block"], "block_at_hub_usd": b["at_hub"],
        "on_block_usd": b["on_block"], "on_block_usd_per_mwh": b["on_block"] / b["energy"],
        "block_less_hub_usd": b["on_block"] - b["at_hub"],
        "block_less_hub_usd_per_mwh": (b["on_block"] - b["at_hub"]) / b["energy"], "block_bought_mwh": b["bought"],
        "block_sold_mwh": b["sold"],
    }
    assert (s["block_compared"], s["intervals_load_below_block"]) == (287, b["below"])
    for key, value in expected.items():''')
rep('''    assert "Not read from the terms: contract_power. The load's own intervals give its size." in r["answer"]
''', '''    # the block: 60 MW is 15 MWh a quarter hour; the load's 12.5 MWh is 2.5 below it, sold at the hub's 39
    assert x["contract_mw"] == 60.0 and x["block_mwh"] == 15.0
    assert x["on_block_usd"] == pytest.approx(15.0 * 60.0 - 2.5 * 39.0)
    assert "Not read from the terms" not in r["answer"]
    assert "contract_mw MW 60 from 2026-07-01" in r["answer"]
    assert "The contract as a fixed block" in r["answer"] and "in 263 of the 287 intervals" in r["answer"]
''')
rep('''    # 288 intervals x 14 (13 figures and the local start), 26 figures for the month and 26 for all, and the waits
    assert "4032 interval figures made again" in done.stdout and "4085 of 4085 figures inside the tolerance" in done.stdout''',
    '''    # 288 intervals x 17 (16 figures and the local start), 37 figures for the month and 37 for all, and the waits
    assert "4896 interval figures made again" in done.stdout and "4971 of 4971 figures inside the tolerance" in done.stdout''')
rep('''    changed("large_figures.csv", once("compared,287.0,count", "compared,286.0,count"), "4084 of 4085")''',
    '''    changed("large_figures.csv", once("compared,287.0,count", "compared,286.0,count"), "4970 of 4971")
    changed("large_figures.csv", once("intervals_load_below_block,263.0,count",
                                      "intervals_load_below_block,262.0,count"), "4970 of 4971")''')
s += '''

def test_terms_without_a_block_leave_the_block_empty_and_say_so(tmp_path):
    terms = tmp_path / "terms.csv"
    terms.write_text(MADE_UP + "term,value,unit,from\\ncontract_price,40,USD/MWh,2026-07-01\\n"
                     "contract_share,50,pct,2026-07-01\\n", encoding="utf-8")
    r = run_large(site(tmp_path, terms=terms), "site")
    assert r["sums"]["block_compared"] == 0 and r["sums"]["on_block_usd"] is None
    assert {x["on_block_usd"] for x in r["rows"]} == {None}
    assert "holds no contract_mw in force with a price, so the contract is not figured as a fixed block" in r["answer"]
    assert "The contract as a fixed block" not in r["answer"]


def test_a_block_outside_what_the_run_takes_is_refused(tmp_path):
    terms = tmp_path / "terms.csv"
    terms.write_text(MADE_UP + "term,value,unit,from\\ncontract_price,40,USD/MWh,2026-07-01\\n"
                     "contract_share,50,pct,2026-07-01\\ncontract_mw,20000,MW,2026-07-01\\n", encoding="utf-8")
    with pytest.raises(PrivateRunRefused, match="contract_power from 2026-07-01 is 20000 MW"):
        run_large(site(tmp_path, terms=terms), "site")
'''
p.write_text(s, encoding="utf-8", newline="\n")
print("tests patched")
