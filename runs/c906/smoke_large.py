"""Chain 906: a smoke run of erw.private's large-load run on the made-up fixtures (no real figure).

    python runs/c906/smoke_large.py WORKSPACE_FOLDER
"""
import subprocess
import sys
from pathlib import Path

from erw.private import Workspace, add, pull, run_large

FIX = Path(__file__).resolve().parents[2] / "package" / "tests" / "fixtures" / "private"
ws = Workspace.create(sys.argv[1])
add(ws, FIX / "fixture_large_load.csv", label="site", kind="meter", tz="America/Chicago", state="TX")
add(ws, FIX / "fixture_contract_large.csv", label="site", kind="terms", state="TX")
for t in ("ercot_all_hub_prices_history", "carbon_intensity_hourly", "epa_avert_marginal_co2_hourly",
          "interconnection_durations_summary", "ercot_large_load_status"):
    pull(ws, t, from_file=FIX / f"fixture_public_{t}.csv")
r = run_large(ws, "site")
print(r["answer"])
done = subprocess.run([sys.executable, "-I", str(Path(r["folder"]) / "replicate.py")], capture_output=True, text=True)
print("replicate exit", done.returncode)
print("\n".join(done.stdout.splitlines()[:2] + done.stdout.splitlines()[-3:]))
print(done.stderr[-2000:])
