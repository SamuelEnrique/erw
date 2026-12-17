# Chain 900, session 21037: the data machine's run of 15 December stopped at 10:13 UTC as dm_predict_ahead began
# (no process left, the lock released, nothing committed). This writes runs/c900/dm_resume.sh: the run's own script,
# its preamble and helpers, then every step from dm_predict_ahead to its end (the commit, the push guard and the push),
# unchanged. The status file is appended to, not emptied, so the commit message names every step of the day.
import pathlib
import sys

root = pathlib.Path(__file__).resolve().parents[2]
src = (root / "warehouse" / "run_data_machine.sh").read_text(encoding="utf-8").split("\n")


def lines(a, b):  # 1-based, both included
    return src[a - 1:b]


start = next(i for i, s in enumerate(src, 1) if s.startswith("soft_step dm_predict_ahead "))
assert src[80] == 'cd "$(dirname "$0")/.."', src[80]
assert src[166] == ': > "$status"', src[166]
assert src[186].startswith("sha_of()") and src[187].startswith("table_stores()"), src[186]
out = ["#!/usr/bin/env bash",
       "# Written by runs/c900/build_dm_resume.py (chain 900, session 21037) from warehouse/run_data_machine.sh: the"
       " 15 December run resumed at dm_predict_ahead (line %d of the run's script)." % start]
pre = lines(2, 171)
pre[81 - 2] = 'cd "%s" || exit 9' % root.as_posix().replace("C:/", "/c/")
pre[167 - 2] = 'echo "== resumed at dm_predict_ahead (chain 900, session 21037), $(date -u +%H:%M)" >> "$status"'
out += pre
out += lines(187, 198)  # sha_of and table_stores
out += lines(start, len(src))
(root / "runs" / "c900" / "dm_resume.sh").write_text("\n".join(out), encoding="utf-8", newline="\n")
print("start line", start, "written", len(out), "lines")
sys.exit(0)
