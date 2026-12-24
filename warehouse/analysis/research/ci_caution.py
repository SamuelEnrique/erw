"""A caution every written answer says when it reads CAISO's average CO2 rate (session 23047, chain 910, find C910-F9).

Found on 14 December 2026, counted with the csv module from carbon_intensity_hourly as held that day (entity eia930:CISO, variable
intensity_demand; the evidence is docs/state/c910/modules/caiso_rate_caution/find_f9_ciso_rate_break.txt): the hourly rate changes on
the day of caiso_join.JOIN. From that day it dips in the daylight hours of every day, and the months after it are far lower than the same months
a year before (April 146.8 kg per MWh in 2025, 73.7 in 2026). The night hours of that day show no jump, the rows on both sides were
read on the same day, and ERCOT's rows show no such change. The table's header places the join of CAISO's own series at 08:00 UTC of
that day and says this variable is EIA-930's on both sides. Whether the earlier or the later rows are right was not settled: nothing
but the table was read.

Until the table's maker rules, a card that gives a CAISO figure at the average rate says so in its paragraph, names the side of that
day its own hours lie on, and its first sentence points to it. The whole caution is taken out by emptying STEP_DAY's users: one call
in each of the four answers that read the rate (q_grid_co2_rate, q_flat_load_dollars_tons, q_curtailment_hours_price_co2,
q_battery_dollars_tons). No figure of any answer is changed by it.

Session 23051 (15 December 2026) set the rate's largest part beside another publisher's rows, and the caution now says what that showed
(APART). The CO2 EIA gives for California's gas plants (eia930_all_emissions, eia930:CISO, co2_emissions_natural_gas) was divided by
the gas generation CAISO itself publishes for the same hours (caiso_fuel_supply and caiso_fuel_supply_history, caiso:ISO,
natural_gas_mw), day by day from 2 July 2018 to 2 November 2026. On 1,948 of the 1,955 days before 12 December 2023 the day's ratio
is at or below 0.43 metric tons per MWh, and on all 307 days from 17 December 2025; on 722 of the 723 days between them it is above
0.43 (by whole month 0.46 to 0.82, against 0.40 to 0.42 before and 0.40 to 0.41 after), and the excess is in the daylight hours. Where
EIA's own gas generation is held (26 August to 4 November 2026) it equals CAISO's within 1.5% by month. So it is the rows from 12
December 2023 to 15 December 2025 that stand apart from CAISO's own; why is not known (EIA's gas generation for those months is not
held on the machine that counted). The evidence: docs/state/c910/modules/caiso_rate_caution/find_f9_gas_ratio.txt.

Session 30078 (Samuel's yes of 22 December 2026): the cause was found and those rows were rebuilt (docs/methods/eia930_caiso_break.md). EIA's
file counted geothermal and biomass plants and battery charging as natural gas from 12 December 2023 to 15 December 2025; the rate of those
days is now the ERW's own computation, CAISO's own gas at EIA's CO2 per MWh of gas. So the caution is now how the rate is made, and where the
hours read lie. EIA's tons (eia930_all_emissions) are kept as EIA prints them: APART says of them that they read too high in those days.
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "derived"))
import caiso_join as cj  # noqa: E402  (chain 900, session 21035: the join's date is one constant, test_session78)

GRID = "CAISO"
FROM_DAY, STEP_DAY = cj.REBUILT_FROM[:10], cj.JOIN_DAY      # the UTC days that hold the first rebuilt hour and the join
LAST_DAY = "2025-12-15"                                   # the last Pacific day rebuilt, the day before the join
MONTHS = ("January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December")


def _words(day):
    return f"{int(day[8:10])} {MONTHS[int(day[5:7]) - 1]} {day[:4]}"


SPAN = f"from {_words(FROM_DAY)} to {_words(LAST_DAY)}"
SHORT = "How CAISO's CO2 rate is made is said below"
CAUSE = "EIA's file counted geothermal and biomass plants and the charging of batteries as natural gas"
APART = (f"{SPAN[0].upper()}{SPAN[1:]} {CAUSE}, so the CO2 it gives for California's gas plants reads too high: by about 7.8 million metric tons in "
         "2024 and 9.8 million in 2025, set beside the gas generation CAISO itself publishes.")
SIDES = {"before": "The hours read here all lie before those days",
         "within": "The hours read here all lie in those days",
         "after": "The hours read here all lie after those days",
         "across": "The hours read here lie partly in those days",
         "unknown": "Whether the hours read here lie in those days is not said by this card"}
_DAY = __import__("re").compile(r"(?:19|20)\d\d-\d\d(?:-\d\d)?")


def _day(x, last):
    """The UTC day of an hour, a day or a month given as text or as a date: a month is its first day, or its last when last is true.
    None when x does not begin with a day or a month."""
    m = _DAY.match(str(x))
    if not m:
        return None
    s = m.group(0)
    return s + ("-31" if last else "-01") if len(s) == 7 else s


def side(first, last):
    """Where the hours from first to last lie: before the days rebuilt, within them, after them, or across an end of them (each end's own UTC day,
    which holds hours of both kinds, is across)."""
    a, b = _day(first, False), _day(last, True)
    if a is None or b is None:
        return "unknown"
    if b < FROM_DAY:
        return "before"
    if a > FROM_DAY and b < STEP_DAY:
        return "within"
    if a > STEP_DAY:
        return "after"
    return "across"


def applies(grids):
    return GRID in set(grids)


def caution(first, last):
    """The paragraph's sentences, ending in a full stop and a space, for a card whose CAISO hours run from first to last."""
    return (f"How CAISO's rate is made: {SPAN} it is ERW's own computation, not a figure EIA printed: the gas generation CAISO itself publishes, at "
            f"EIA's CO2 per MWh of gas, because in those days {CAUSE}. {SIDES[side(first, last)]}. ")
