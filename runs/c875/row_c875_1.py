# Chain 875: write origin/main's landing file with row C875-1 replaced by the line in row_c875_1.txt.
# Usage: python row_c875_1.py MAIN_COPY ROW_FILE OUT
import sys

main_copy, row_file, out = sys.argv[1:4]
row = open(row_file, encoding="utf-8").read().strip("\n")
lines = open(main_copy, encoding="utf-8").read().split("\n")
hits = [i for i, x in enumerate(lines) if x.startswith("| C875-1 |")]
if len(hits) != 1:
    sys.exit(f"C875-1 found {len(hits)} times")
lines[hits[0]] = row
open(out, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
print(f"row C875-1 at line {hits[0] + 1} replaced; {row.count('|') - 1} cells")
