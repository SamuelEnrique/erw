"""A caution every written answer says when it reads CAISO's average CO2 rate (session 23047, chain 910, find C910-F9).

Found on 14 December 2026, counted with the csv module from carbon_intensity_hourly as held that day (entity eia930:CISO, variable
intensity_demand; the evidence is docs/state/c910/modules/caiso_rate_caution/find_f9_ciso_rate_break.txt): the hourly rate changes on
16 December 2025. From that day it dips in the daylight hours of every day, and the months after it are far lower than the same months
a year before (April 146.8 kg per MWh in 2025, 73.7 in 2026). The night hours of that day show no jump, the rows on both sides were
read on the same day, and ERCOT's rows show no such change. The table's header places the join of CAISO's own series at 08:00 UTC of
that day and says this variable is EIA-930's on both sides. Whether the earlier or the later rows are right was not settled: nothing
but the table was read.

Until the table's maker rules, a card that gives a CAISO figure at the average rate says so in its paragraph, names the side of that
day its own hours lie on, and its first sentence points to it. The whole caution is taken out by emptying STEP_DAY's users: one call
in each of the four answers that read the rate (q_grid_co2_rate, q_flat_load_dollars_tons, q_curtailment_hours_price_co2,
q_battery_dollars_tons). No figure of any answer is changed by it.
"""
GRID = "CAISO"
STEP_DAY = "2025-12-16"      # the UTC day the change falls on
COUNTED = "14 December 2026"
SHORT = "CAISO's CO2 rate carries a caution, given below"
SIDES = {"before": "The hours read here all lie before that day",
         "after": "The hours read here all lie after that day",
         "across": "The hours read here lie on both sides of that day, so the figure mixes the two",
         "unknown": "Which side of that day the hours read here lie on is not said by this card"}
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
    """Where the hours from first to last lie: before the day of the change, after it, or across it (that day itself is across)."""
    a, b = _day(first, False), _day(last, True)
    if a is None or b is None:
        return "unknown"
    if b < STEP_DAY:
        return "before"
    if a > STEP_DAY:
        return "after"
    return "across"


def applies(grids):
    return GRID in set(grids)


def caution(first, last):
    """The paragraph's sentences, ending in a full stop and a space, for a card whose CAISO hours run from first to last."""
    return ("A caution on CAISO's rate: in the table held, CAISO's hourly rate changes on 16 December 2025. From that day it dips in the daylight "
            "hours of every day, and the months after it are far lower than the same months a year before (April: 146.8 kg per MWh in 2025 and "
            f"73.7 in 2026, counted on {COUNTED}); ERCOT's rows show no such change. Whether the earlier or the later rows are right is not "
            f"settled. {SIDES[side(first, last)]}; a CAISO figure from one side of it is not comparable with one from the other. ")
