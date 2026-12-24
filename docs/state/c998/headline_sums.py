#!/usr/bin/env python3
"""Chain 998, pass 3: the headline sum in every form the second readers asked for, from the report's own cited inputs (version 2, section 3.2). Prints; writes nothing.
A plant of COST USD million a megawatt, RATIO megawatts of plant for each megawatt of computing, against rent, or a seller of computing's revenue and profit."""
import math

COST = (1.4, 2.00)            # S73 low, S38's sample as first outlay
RENT = (1.65, 2.37)           # S191, S179: average rent, USD million a megawatt of computing a year
REV = 4 * 3661 / 1700         # S54: third quarter's revenue times four over 1,700 MW
RATIOS = {"site overhead only (S48)": (1.37, 1.37),
          "two campuses' own plans, plant for each MW of computing (S220, S410)": (900 / 672, 2000 / 1370),
          "overhead times the plans' installed over served (S202, S100)": (1.37 * 328 / 250, 1.37 * 2462 / 1600)}
MARGIN = {"revenue": 1.0, "adjusted EBITDA (62%)": .62, "adjusted operating income (10%)": .10}


def months(cost, ratio, year):
    return 12 * cost * ratio / year


for name, (lo, hi) in RATIOS.items():
    a, b = months(COST[0], lo, RENT[1]), months(COST[1], hi, RENT[0])
    print(f"{name}: ratio {lo:.2f} to {hi:.2f}")
    print(f"   landlord, months of rent {a:.1f} to {b:.1f}; on the day of the order, with 12 to 18 months to build: {a + 12:.0f} to {b + 18:.0f}")
    for m, s in MARGIN.items():
        print(f"   seller of computing, months of {m}: {months(COST[0], lo, REV * s):.1f} to {months(COST[1], hi, REV * s):.1f}")


def delay_that_pays(cost, ratio, rent, rate, term=15):
    """Months of delay whose cost, in value today, equals the plant: the whole lease of TERM years is moved, none of it lost."""
    r = math.log(1 + rate)
    whole = rent * (1 - math.exp(-r * term)) / r          # value of the lease if it starts now
    x = cost * ratio / whole
    return None if x >= 1 else -12 * math.log(1 - x) / r


print("rent put off and not lost (15-year lease, level rent, plant paid on day one):")
for rate in (.08, .10, .12):
    for name, (lo, hi) in RATIOS.items():
        print(f"   {rate:.0%}, {name[:40]}: {delay_that_pays(COST[0], lo, RENT[1], rate):.0f} to {delay_that_pays(COST[1], hi, RENT[0], rate):.0f} months")

# a landlord who has promised its tenant a date: a study's illustration, paid for by Foresight, which sells forecasts of delay: USD 86 million on 60 MW for 120 days; the same page says little of it is paid in cash today
MADE_LARGER = {"overhead times the makers' spares, engines 1.12 to 1.32 (Clarke), 1.19 (Wartsila)": (1.37 * 1.12, 1.37 * 1.32), "overhead times aeroderivatives' spares, 1.55 (Wartsila)": (1.37 * 1.55, 1.37 * 1.55)}
OWED = 86 / 60 / 120 * 365 / 12          # USD million a megawatt a month
print(f"owed to a tenant for lateness, by the illustration: USD {OWED:.2f} million a megawatt a month, beside {RENT[0] / 12:.2f} to {RENT[1] / 12:.2f} of rent")
for name, (lo, hi) in {**RATIOS, **MADE_LARGER}.items():
    print(f"   {name[:58]}: ratio {lo:.2f} to {hi:.2f}; months of rent {months(COST[0], lo, RENT[1]):.0f} to {months(COST[1], hi, RENT[0]):.0f}; months of what is owed {COST[0] * lo / OWED:.0f} to {COST[1] * hi / OWED:.0f}; "
          f"of both {COST[0] * lo / (OWED + RENT[1] / 12):.0f} to {COST[1] * hi / (OWED + RENT[0] / 12):.0f}")
