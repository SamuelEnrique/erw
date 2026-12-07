"""Chain 805 (s14505, part D): the full suite on the part D worktree (wip/c805-partd with origin/main merged), as the
landing gate runs it: python -m unittest discover -s tests, in the gate's own suite environment (land_check.suite_env:
every key taken out, ERW_LOCK_EXEMPT=1, one thread). The worktree holds no node_modules, no build and no .env.local,
as the gate's clean copy does at this step. Output to d20_suite.out, the exit code to d20_suite.rc."""
import datetime
import io
import os
import subprocess
import sys

R = "C:/Users/Shared/Documents/erw-w2d"
O = "C:/Users/Shared/Documents/erw-w2/runs/c805/partd/"
sys.path.insert(0, R + "/scripts")
import land_check  # noqa: E402

env = land_check.suite_env(os.environ)
left = [k for k in env if land_check.SECRET_NAME.search(k)]
assert not left, left
start = datetime.datetime.now(datetime.timezone.utc)
with io.open(O + "d20_suite.out", "w", encoding="utf-8") as out:
    out.write(f"start {start:%Y-%m-%dT%H:%M:%SZ}; held tables given: {'ERW_HELD_TABLES' in env}\n")
    out.flush()
    c = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"], cwd=R, env=env, stdout=out, stderr=subprocess.STDOUT).returncode
end = datetime.datetime.now(datetime.timezone.utc)
io.open(O + "d20_suite.rc", "w", encoding="utf-8").write(f"exit={c} seconds={(end - start).total_seconds():.0f} end={end:%Y-%m-%dT%H:%M:%SZ}\n")
print("exit", c)
