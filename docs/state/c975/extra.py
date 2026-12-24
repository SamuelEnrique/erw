"""One more small fill for a niche whose version is written (a page that had to be changed), by the course's own door: checked, marked by the second reader, merged, and the store
printed again. Run: python docs/state/c975/extra.py KEY VERSION TAG   (the fill is gather<VERSION><TAG>.json in the niche's folder; exit 3 when the marks are waited for)."""
import os, sys, types
sys.path.insert(0, "warehouse/thesis")
import course

key, n, tag = sys.argv[1:4]
niche = course.fl.store_companies(key)["niche"]      # its name picks the tables the store is printed with
c = course.Course(types.SimpleNamespace(key=key, niche=niche, work=f"docs/state/c975/agent/{key}", in_dir=os.environ["IN"], geo="United States", passes=4, bar=8), series=course.series_of)
try:
    c.take(n + tag)
except course.Waiting as w:
    print(w.args[0])
    sys.exit(3)
c.store(int(n), again=True)
