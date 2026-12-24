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

# the proof of version 3, point 5: every party counted both ways, so that no gap between parties is a gap between methods
PLANS = RATIOS["two campuses' own plans, plant for each MW of computing (S220, S410)"]
DEAR = RATIOS["overhead times the plans' installed over served (S202, S100)"]
print("the same delay counted two ways, 10 percent a year; 'never' where moving the whole contract costs less than the plant")


def both(name, low, high, term):
    """low and high: what a megawatt of computing brings a year, USD million; term: years of the contract that is moved."""
    for label, (lo, hi) in (("campuses' plans", PLANS), ("dear case", DEAR)):
        off = [delay_that_pays(COST[0], lo, high, .10, term), delay_that_pays(COST[1], hi, low, .10, term)]
        print(f"   {name}, {label}: lost {months(COST[0], lo, high):.1f} to {months(COST[1], hi, low):.1f}; put off ({term} years) " + " to ".join("never" if x is None else f"{x:.1f}" for x in off))


both("landlord's rent", *RENT, 15)
for m, s in (("revenue", 1.0), ("adjusted EBITDA", 2256 / 3661), ("adjusted operating income", 379 / 3661)):
    for term in (3, 5, 6):
        both(f"seller's {m}", REV * s, REV * s, term)


def owed_and_put_off(cost, ratio, rent, rate=.10):
    """Months at which what is owed (cash, by the month) plus the rent put off reach the plant's cost; both in value on the day the plant would start."""
    r, need, x = math.log(1 + rate), cost * ratio, 0.0
    whole = rent * (1 - math.exp(-r * 15)) / r
    while OWED * 12 * (1 - math.exp(-r * x / 12)) / r + whole * (1 - math.exp(-r * x / 12)) < need:
        x += .01
    return x


for label, (lo, hi) in (("campuses' plans", PLANS), ("dear case", DEAR)):
    print(f"   landlord who owes a date, with the rent put off, {label}: {owed_and_put_off(COST[0], lo, RENT[1]):.1f} to {owed_and_put_off(COST[1], hi, RENT[0]):.1f}")
print(f"   highest rent over its own 20 years: {delay_that_pays(COST[0], PLANS[0], RENT[1], .10, 20):.1f} months")

# the readers of version 3 (two of three): the sum gives the plant no value on the day the grid arrives. The same delay, when a share of the cost comes back on that day (sold, moved or kept working)
def delay_with_worth(cost, ratio, rent, share, term=15, rate=.10):
    """Months of delay that pay for the plant when SHARE of its cost comes back at the end of the delay, all in value on the day it starts; the contract is put off, not lost."""
    r, x = math.log(1 + rate), 0.0
    whole = rent * (1 - math.exp(-r * term)) / r
    while whole * (1 - math.exp(-r * x / 12)) + cost * ratio * share * math.exp(-r * x / 12) < cost * ratio:
        x += .01
        if x > 600:
            return float("inf")
    return x


print("landlord, rent put off, when a share of the plant's cost comes back as the grid arrives (months from its start; from the order, 12 to 18 more):")
for label, (lo, hi) in (("campuses' plans", PLANS), ("dear case", DEAR)):
    for share in (0, .2, .5, .8, 1.0):
        a, b = delay_with_worth(COST[0], lo, RENT[1], share), delay_with_worth(COST[1], hi, RENT[0], share)
        print(f"   {label}, {share:.0%} back: {a:.1f} to {b:.1f}; from the order {a + 12:.0f} to {b + 18:.0f}")
print("seller of computing, five-year contract put off, half back: "
      + "; ".join(f"{m} {delay_with_worth(COST[0], PLANS[0], REV * s, .5, 5):.1f} to {delay_with_worth(COST[1], PLANS[1], REV * s, .5, 5):.1f}" for m, s in (("revenue", 1.0), ("adjusted EBITDA", 2256 / 3661), ("adjusted operating income", 379 / 3661))))

# the one signed price of used mobile turbines on the pages read (New Fortress to Puerto Rico's power authority, March 2024): 0.75 million a MW at the contract's ratings, over the store's sample cost of a new plant, 2.0
for price in (.75,):          # the contract's own ratings, 410 MW; the energy bureau's 350 MW would make it 0.88
    share = price / 2.0
    a, b = delay_with_worth(COST[0], PLANS[0], RENT[1], share), delay_with_worth(COST[1], PLANS[1], RENT[0], share)
    print(f"landlord, rent put off, {share:.0%} back (USD {price} million a MW, the Puerto Rico price): {a:.1f} to {b:.1f} months; from the order {a + 12:.0f} to {b + 18:.0f}")
