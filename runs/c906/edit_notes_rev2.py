"""Chain 906, session 22113: the battery revenue run's method goes in the shut note (docs/methods/private_data_battery.md,
sections 6 to 9), since the open note may name no battery or storage word (the ruling of 4 December 2026, tests
24003 and 12213). The open note gets the statements kind's place, in neutral words, and a pointer."""
from pathlib import Path

SP = Path("C:/Users/Shared/AppData/Local/Temp/claude/s/855435595288/scratchpad")
edited = (SP / "pd_edited.md").read_text(encoding="utf-8")


def between(text, start, end):
    i = text.index(start)
    j = text.index(end, i)
    return text[i:j]


statements_table = between(edited, "| One interval becomes up to nine rows", "**`standard`**").rstrip("\n")
run_section = between(edited, "`run_revenue` (`python -m erw.private revenue`", "## 6. The seal").rstrip("\n")
test_row = between(edited, "| `test_private_revenue.py` |", "| `test_private_run.py` |").rstrip("\n")
limits = between(edited, "The battery revenue run has been made on them with made-up statements only",
                 "\n- The warehouse's validator").rstrip("\n")
rows = between(edited, "| Settlement point prices by interval, Texas only |", "\n\n**For a place outside Texas").rstrip("\n")

# the open note: neutral words only
p = Path("docs/methods/private_data.md")
s = p.read_text(encoding="utf-8")


def rep(a, b):
    global s
    assert s.count(a) == 1, a[:80]
    s = s.replace(a, b)


rep("This note covers the workspace, the typing, the public side, the bills run, the load run, the meter run and the "
    "seal. The package's fourth run, on a rate plan's terms and a meter's peak, has a note of its own.",
    "This note covers the workspace, the typing, the public side, the bills run, the load run, the meter run, the "
    "large-load run and the seal. The package's fourth run, on a rate plan's terms and a meter's peak, has a note of "
    "its own; the fifth kind of file below and the sixth run, which reads it, are in that note too (chain 906).")
rep("([`docs/datastandard.md`](../datastandard.md)). Four kinds.",
    "([`docs/datastandard.md`](../datastandard.md)). Five kinds.")
rep("**`standard`**: a file already in one of the three shapes",
    "**`statements`** (chain 906): one row an interval of an owner's own statements: the energy delivered to the grid "
    "and drawn from it, the amounts paid, and the megawatts held in each ancillary service. Its time is read by the "
    "`meter` kind's rules, with the same code; its other rules are in the note of the run that reads it.\n\n"
    "**`standard`**: a file already in one of the three shapes")
p.write_text(s, encoding="utf-8", newline="\n")

# the shut note
q = Path("docs/methods/private_data_battery.md")
t = q.read_text(encoding="utf-8")
add = f"""

## 6. The second run: an owner's statements beside the public prices and both carbon rates (`erw.private.run_revenue`)

Written by session 22113 (chain 906, 15 December 2026). The third of the decisions the ERW answers in dollars and tons ("which site, which battery or which contract"), on the reader's own rows. Every rule of [`private_data.md`](private_data.md) holds here: the workspace, the typing, `pull`, the seal and the answer's files.

### The kind it reads: `statements`

One row an interval of a battery's statements, the columns `start`, `discharged_mwh`, `charged_mwh` and `energy_usd`, and any of `as_usd` (the interval's ancillary service amount) and the megawatts held in each service, `regup_mw`, `regdn_mw`, `rrs_mw`, `ecrs_mw` and `nonspin_mw`.

| Rule | Why |
|---|---|
{statements_table}

### The tables it reads

Each public by `erw.license` on 15 December 2026, and each for Texas; the two carbon rates' tables are those of [`private_data.md`](private_data.md), section 5, "Which tables a run reads".

| Side | Table | The row read | License verdict |
|---|---|---|---|
{rows}

### The run

{run_section}

### The test that holds it

| Test file | What fails it |
|---|---|
{test_row}

### What it does not do

- {limits}
"""
t = t.rstrip("\n") + add
q.write_text(t, encoding="utf-8", newline="\n")
for f in (p, q):
    x = f.read_text(encoding="utf-8")
    assert chr(0x2014) not in x and chr(0x2013) not in x, f
print("ok")
