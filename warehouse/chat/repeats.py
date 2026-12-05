"""Energy Research Warehouse (ERW), chain 805, session 13522 (5 December 2026): a publisher's placeholders in an hourly
series, as site/lib/chat/repeats.ts (the same rule and words). EIA's hourly generation for two balancing authorities
began, on 4 December 2026, to copy each hour of the day before for every fuel. A read whose newest hours do that says so,
so that an answer never states such values as measured.

The rule: walking back from the newest hour the rows hold, an hour repeats when every value read at it (every entity and
variable) equals its value 24 hours earlier; the run ends at the first hour that does not, or at a gap in the hours. A run
of at least MIN_HOURS (12) consecutive hours in which some value moves (a flat series repeats by nature) is the
publisher's repeat: no whole day is needed, and a newest partial day counts the same (EIA's MISO and SPP rows repeated
for 22 hours from 4 December 2026 05:00 and 06:00 UTC, window 1's read of the API)."""
import math
from datetime import datetime, timedelta, timezone

MIN_HOURS = 12
HOUR = timedelta(hours=1)


def repeats_note(start, hours):
    return (f"the publisher's values from {start} repeat the same hour of the day before for every value read ({hours} hours): "
            "likely placeholders, not measurements; say so and do not state them as measured")


def _ts(t):
    if t is None:
        return None
    if isinstance(t, datetime):
        d = t
    else:
        try:
            d = datetime.fromisoformat(str(t).replace("Z", "+00:00"))
        except ValueError:
            return None
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def publisher_repeats(rows):
    """rows: iterable of (t, v, entity, variable). The newest run of hours that repeat the day before at every value read,
    as {"from", "hours", "note"}; None when there is none of MIN_HOURS hours."""
    at = {}
    for t, v, entity, variable in rows:
        d = _ts(t)
        if d is None or v is None:
            continue
        try:
            v = float(v)
        except (TypeError, ValueError):
            continue
        if not math.isfinite(v):
            continue
        at.setdefault(d, {})[f"{entity or ''}|{variable or ''}"] = v
    run, first, prev, moves, seen = 0, None, None, False, {}
    for h in sorted(at, reverse=True):
        if run and prev - h != HOUR:
            break
        now, before = at[h], at.get(h - 24 * HOUR)
        if before is None or not now or any(before.get(k) != v for k, v in now.items()):
            break
        for k, v in now.items():
            if k in seen and seen[k] != v:
                moves = True
            seen[k] = v
        run, first, prev = run + 1, h, h
    if run < MIN_HOURS or not moves:
        return None
    start = first.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return {"from": start, "hours": run, "note": repeats_note(start, run)}
