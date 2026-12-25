"""Every grid battery in the lower 48, by EIA's list of operating generators, November 2026: power, energy, and how long that energy would carry the
demand added at night since 2019. Arithmetic on what the fleet can hold, not on what it does. Writes data/batteries.csv. ERW, chain 1004."""

import csv

import common as c

T = "eia860m_operating_generators"

if __name__ == "__main__":
    with open(c.path(T), encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(x for x in f if not x.startswith("#")) if r["technology"] == "Batteries" and r["state"] not in ("AK", "HI", "PR")]
    mw = sum(float(r["nameplate_mw"] or 0) for r in rows)
    mwh = sum(float(r["energy_capacity_mwh"] or 0) for r in rows)
    none = [float(r["nameplate_mw"] or 0) for r in rows if not r["energy_capacity_mwh"]]
    print("vintage", {r["vintage"] for r in rows}, "batteries", len(rows), {k: sum(1 for r in rows if r["eia_status_label"] == k) for k in {r["eia_status_label"] for r in rows}})
    print("%.1f GW, %.1f GWh; %d units of %.2f GW give no energy" % (mw / 1000, mwh / 1000, len(none), sum(none) / 1000))
    added = float([r for r in c.read("two_counts") if r["year"] == "2026"][0]["added_since_2019_gw"])
    print("full, it carries %.1f GW for %.1f hours" % (added, mwh / 1000 / added))
    c.write("batteries", ["Grid batteries of the lower 48 in EIA's list of operating generators, November 2026", "Source: EIA, Form EIA-860M, ERW table %s (retrieved %s)" % (T, c.retrieved(T)),
                          "units_without_energy give a power and no energy; their energy is not guessed. Units out of service are in EIA's list and are counted"],
            ["units", "power_gw", "energy_gwh", "units_without_energy", "power_of_those_gw"], [[len(rows), round(mw / 1000, 1), round(mwh / 1000, 1), len(none), round(sum(none) / 1000, 2)]])
