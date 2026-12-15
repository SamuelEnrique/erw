"""Chain 910: print one header line of a table whole, wrapped at 200 characters (a header line can be too long for a search tool).

    <python> runs\\c910\\header_line.py <table.csv> <words the line starts with or holds>
"""
import sys

sys.stdout.reconfigure(encoding="utf-8")
with open(sys.argv[1], encoding="utf-8") as f:
    for line in f:
        if not line.startswith("#"):
            break
        if sys.argv[2] in line:
            s = line.rstrip()
            for i in range(0, len(s), 200):
                print(s[i:i + 200])
            print("--")
