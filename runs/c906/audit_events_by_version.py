"""Chain 906: every audit event CPython raises, by branch, read from the source tarballs (no file extracted).

    python audit_events_by_version.py cpython-3.12.tar.gz cpython-3.13.tar.gz cpython-3.14.tar.gz

The tarballs are GitHub's of the branches 3.12, 3.13 and 3.14 (codeload.github.com/python/cpython/tar.gz/refs/heads/
<branch>), read on 14 December 2026. Prints, for each later branch, the events it raises that 3.12 does not, with the
files that raise them; then the events raised in other files or other numbers of places. An event a later Python
raises and 3.12 does not, or raises in more places, may be a call that 3.12 makes with no event for the seal to read
(ctypes.call_function moved from one debugging function into every call in 3.14).
"""
import re
import sys
import tarfile

C_AUDIT = re.compile(r'PySys_Audit(?:Tuple)?\s*\(\s*"([^"]+)"|_PySys_Audit\s*\(\s*[a-z_]+\s*,\s*"([^"]+)"')
PY_AUDIT = re.compile(r'sys\.audit\(\s*[\'"]([^\'"]+)[\'"]|_sys\.audit\(\s*[\'"]([^\'"]+)[\'"]'
                      r'|audit\(\s*[\'"]([a-z_][\w.]*/?\w*)[\'"]')
SKIP = ("Lib/test/", "Doc/", "Tools/", "Lib/idlelib/idle_test/", "Programs/")


def sites(path):
    """{event: {file: how many places raise it}}."""
    found = {}
    with tarfile.open(path, "r:gz") as t:
        for m in t:
            if not m.isfile():
                continue
            name = m.name.split("/", 1)[1] if "/" in m.name else m.name
            if name.startswith(SKIP) or not name.endswith((".c", ".h", ".py")):
                continue
            text = t.extractfile(m).read().decode("utf-8", "replace")
            pattern = C_AUDIT if name.endswith((".c", ".h")) else PY_AUDIT
            for hit in pattern.finditer(text):
                ev = next(g for g in hit.groups() if g)
                found.setdefault(ev, {}).setdefault(name, 0)
                found[ev][name] += 1
    return found


def main(paths):
    base = sites(paths[0])
    print(f"{paths[0]}: {len(base)} events")
    for p in paths[1:]:
        later = sites(p)
        print(f"\n{p}: {len(later)} events; raised here and not in {paths[0]}:")
        for ev in sorted(set(later) - set(base)):
            print(f"  {ev:40s} {', '.join(sorted(later[ev]))}")
        print(f"  (in {paths[0]} and not here: {sorted(set(base) - set(later))})")
        print(f"\n{p}: events raised in other files or other numbers of places than in {paths[0]}:")
        for ev in sorted(set(later) & set(base)):
            if later[ev] != base[ev]:
                print(f"  {ev:32s} {paths[0]}: {base[ev]}\n  {'':32s} here: {later[ev]}")


if __name__ == "__main__":
    main(sys.argv[1:])
