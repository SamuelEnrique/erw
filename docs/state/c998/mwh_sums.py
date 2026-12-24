#!/usr/bin/env python3
"""Chain 998, pass 3: a megawatt-hour from an on-site gas plant, all in, from cited inputs. Prints; writes nothing. Not a quote and not a price: no signed price of gas power on site was found on a page that may be read.
Inputs: outlay, EIA (engines, 2023 edition, USD of 2022; aeroderivative, 2026 edition, USD of 2025) and Solaris' sample (2.00 at the start, with batteries); upkeep and heat rate, EIA; machines installed for each megawatt
served, Wartsila's own study for 300 MW at 99.9 percent (1.19 engines, 1.55 aeroderivatives; it sells engines); gas, what Texas power plants paid, and its heat content, ERW tables eia_gas_prices_state_monthly, eia_gas_heat_content_monthly."""
GAS = {"July 2026": (2.68, 1015.0), "January 2026": (6.31, 1016.0)}                       # USD/Mcf, Btu/ft3
YEAR = [2.76, 2.60, 2.71, 3.24, 3.30, 6.31, 3.01, 2.04, 2.06, 2.04, 2.55, 2.68]           # August 2025 to July 2026
HEAT = [1016, 1015, 1014, 1013, 1013, 1016, 1014, 1013, 1013, 1013, 1013, 1015]
GAS["mean of the twelve months to July 2026"] = (sum(YEAR) / 12, sum(HEAT) / 12)
PLANT = {"gas engines": dict(outlay=2.240, spare=1.19, var=6.40, fixed=39.57, heat=8295),
         "gas engines at Solaris' outlay": dict(outlay=2.000, spare=1.19, var=6.40, fixed=39.57, heat=8295),
         "aeroderivative turbines": dict(outlay=2.275, spare=1.55, var=5.97, fixed=9.99, heat=9447)}


def crf(rate, years):
    return rate / (1 - (1 + rate) ** -years)


def fuel(heat, price, content):            # Btu/kWh, USD/Mcf, Btu/ft3 -> USD/MWh
    return heat * 1000 / 1e6 * price / (content / 1000)


for n, p in PLANT.items():
    print(n)
    for rate, years in ((.10, 15), (.10, 7), (.08, 15)):
        for use in (1.0, .8):
            hours = 8760 * use
            cap = p["outlay"] * 1e6 * p["spare"] * crf(rate, years) / hours
            keep = p["var"] + p["fixed"] * 1000 * p["spare"] / hours
            f = {k: fuel(p["heat"], *v) for k, v in GAS.items()}
            print(f"   {rate:.0%} over {years} years, load at {use:.0%}: capital {cap:.0f} + upkeep {keep:.0f} = {cap + keep:.0f} before gas; with gas " + ", ".join(f"{cap + keep + x:.0f} ({k})" for k, x in f.items()))
    print("   gas alone: " + ", ".join(f"{fuel(p['heat'], *v):.0f} ({k})" for k, v in GAS.items()))

# Socrates South, by Williams' filing for the third quarter of 2026 (note on leases): fixed payments of USD 205 million a year, 2027 to 2031, on about USD 1,000 million of plant and pipeline; fuel and power generated are charged on top
FIXED = 205e6
for mw, what in ((200, "the 200 MW Ohio approved for this plant"), (278, "half of the 556 MW the filing gives for the two plants together")):
    for load in (1.0, .85):
        print(f"Socrates South, fixed payments over {what}, at {load:.0%} load: USD {FIXED / (mw * 8760 * load):.0f} a MWh, before gas and usage; USD {FIXED / mw / 1e6:.2f} million a MW a year")
print(f"fixed payments over the outlay: {FIXED / 1000e6:.1%} a year")
