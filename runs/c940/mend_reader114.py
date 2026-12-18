"""Chain 940 (session 26023), mend 114: a figure kept only because it continues the figure before it ("up to 45
megawatts ... with an option to expand service to up to 75 megawatts"), whose own words name no load kind, takes the
kind of the figure it continues, when that figure's kind is read from its own words."""
p = "C:/Users/Shared/Documents/erw-c940/runs/c925/large_load_rows.py"
s = open(p, encoding="utf-8").read()
EDITS = [(
"""    for k in range(len(out) - 1):  # session 26023 (notstated_scan N19 to N22)""",
"""    for k in range(1, len(out)):  # session 26023 (mend 114): the crypto customer's "option to expand service to up to 75 megawatts"
        if out[k]["x_measure_words"].startswith("(continues the figure before it)") and \\
                out[k]["x_load_kind"].startswith("large load; data centers not named") and \\
                re.match(r"(?:not data centers|data centers)", out[k - 1]["x_load_kind"]):
            out[k]["x_load_kind"] = out[k - 1]["x_load_kind"].split(" (")[0] + " (the figure it continues)"
    for k in range(len(out) - 1):  # session 26023 (notstated_scan N19 to N22)""")]
for a, b in EDITS:
    assert s.count(a) == 1, a[:60]
    s = s.replace(a, b, 1)
open(p, "w", encoding="utf-8", newline="\n").write(s)
print("ok")
