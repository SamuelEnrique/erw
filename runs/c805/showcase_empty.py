"""Chain 805 (session 12410): Samuel's word of 4 December 13:00 PST, "A report that cannot be made right in the hour
leaves the showcase." R1 (T2, T5, T9, T13, T15), R4 (T5, T6, T7) and R5 (T5, T7, T9) need new runs on a builder
mended for them; none can be made right in the hour, so the showcase is empty until a new run is read end to end.
Run from the repository root."""
from pathlib import Path

p = Path("site/lib/thesis/showcase.ts")
s = p.read_text(encoding="utf-8")
for run in ("20261204T100301Z-02cf36", "20261204T122522Z-fdd20e", "20261204T122831Z-9ff98f"):
    lines = [l for l in s.splitlines(True) if f'run_id: "{run}"' in l]
    assert len(lines) == 1, run
    s = s.replace(lines[0], "")
a = "export type Showcase ="
assert s.count(a) == 1
s = s.replace(a, "// Session 12410, Samuel's word of 4 December 13:00 PST (\"A report that cannot be made right in the hour leaves the\n"
                 "// showcase\"): R1, datacenter grid access (T2, T5, T9, T13, T15), R4, nuclear life extension (T5, T6, T7) and R5, gas\n"
                 "// turbine supply (T5, T7, T9), are off as well; each needs a new run on a builder mended for its faults, read end to\n"
                 "// end before it is listed again. With the list empty the page shows no cards (Cards returns nothing).\n" + a)
assert chr(0x2014) not in s
p.write_text(s, encoding="utf-8")
print(s[s.index("export const SHOWCASE"):][:200])
