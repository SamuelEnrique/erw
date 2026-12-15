"""Chain 910 (session 23134): the narrowest month is read from the question with the swing phrase taken out, and "lowest" is not one of
its words (oa04's "between its highest and lowest day" was read as the narrowest), in the module and in the block file.

    <python> runs/c910/fix_134.py <file> [<file> ...]
"""
import sys

EDITS = [('NARROW = re.compile(r"\\b(?:least|narrowest|smallest|calmest|lowest|fewest)\\b")',
          'NARROW = re.compile(r"\\b(?:least|narrowest|smallest|calmest|fewest)\\b")'),
         ('"end": ("min" if NARROW.search(ql) else "max")', '"end": ("min" if NARROW.search(SWING.sub(" ", ql)) else "max")')]
for path in sys.argv[1:]:
    text = open(path, encoding="utf-8", newline="").read()
    for old, new in EDITS:
        assert text.count(old) == 1, (path, old)
        text = text.replace(old, new)
    open(path, "w", encoding="utf-8", newline="").write(text)
    print("fixed", path)
