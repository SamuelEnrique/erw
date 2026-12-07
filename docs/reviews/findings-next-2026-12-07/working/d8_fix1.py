import io
P = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd/d8_review_md.py"
s = io.open(P, encoding="utf-8", newline="").read()
def sub(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:60])
    s = s.replace(old, new)
sub('''newer = [r for r in listed if d9[r["slug"]]["newer_full_year"] not in ("", "none", "cannot tell")]
cannot = [r for r in listed if d9[r["slug"]]["newer_full_year"] == "cannot tell"]''',
    '''cannot = [r for r in listed if d9[r["slug"]]["newer_full_year"].startswith("cannot tell")]
newer = [r for r in listed if d9[r["slug"]]["newer_full_year"] not in ("", "none") and r not in cannot]''')
sub('''(f"; for {len(cannot)} the script's output cannot say" if cannot else "")''',
    '''(f"; for {len(cannot)} (the drafts of the interconnection queue table, whose scripts stop at 2024 while the table now holds requests through 2025) the script's output cannot say" if cannot else "")''')
sub('''    if n not in ("", "none", "cannot tell"):
        t += f"; a newer full year in the table: {n}"''', '''    if n.startswith("cannot tell"):
        t += "; the table now holds 2025 and the script stops at 2024"
    elif n not in ("", "none"):
        t += f"; a newer full year in the table: {n}"''')
sub('''if out_moved or out_not or newer:''', '''if out_moved or out_not or newer or cannot:''')
sub('''    for r in newer:
        A(f"- **A newer full year:**''', '''    for r in cannot:
        A(f"- **The table has moved on:** {r['order']}, `{r['family']}/{r['slug']}`: the sentence ends in {r['last_year']} and its script reads no later year; the table now holds requests through 2025. Whether 2025 is a full year by the draft's rule cannot be told from the script's output ({d9[r['slug']]['newer_full_year'].split('(')[0].replace('cannot tell: ', 'a variant with the window lifted gives ').strip()}).")
    for r in newer:
        A(f"- **A newer full year:**''')
io.open(P, "w", encoding="utf-8", newline="").write(s)
print("ok")
