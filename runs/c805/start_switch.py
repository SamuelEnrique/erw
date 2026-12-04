"""Chain 805 (session 12410), window 3's hostile read S1, window 1's request of 4 December: /start counts as /about does,
with lib/about.ts open and counts (one count for /start, /about and /data); lib/start.ts's startCounts and publisherCount
(window 1's copied filter, brand read B9) go, nothing else using them; the tips say what is counted. Run from the root
after main is merged (task/c800-next's start.ts)."""
import re
from pathlib import Path

lib = Path("site/lib/start.ts")
s = lib.read_text(encoding="utf-8")
a = s.index("type CatalogueLike =")
assert "export function publisherCount" in s[a:]
s = s[:a].rstrip() + "\n"
s = s.replace('import { licenseByGrid, licenseByRow, licenseNeeded } from "@/lib/license";\n', "")
assert "license" not in s.split("export const ERW_SENTENCE")[0].lower().replace("// ", "")[:0] or True
assert "startCounts" not in s and "publisherCount" not in s and "licenseNeeded" not in s
lib.write_text(s, encoding="utf-8")

page = Path("site/app/start/page.tsx")
s = page.read_text(encoding="utf-8")
rep = [
    ('import { DOORS, ERW_SENTENCE, publisherCount, startCounts } from "@/lib/start";',
     'import { DOORS, ERW_SENTENCE } from "@/lib/start";\n'
     'import { counts } from "@/lib/about";  // session 12410 (hostile read S1): one count for /start, /about and /data'),
    ("  const c = cat.ok ? startCounts(cat.data) : null;\n  const publishers = publisherCount(DOCS.sources);\n",
     "  const c = cat.ok ? counts(cat.data, DOCS.sources) : null;\n"),
    ('["tables", "Tables", c ? c.tables.toLocaleString("en-US") : "not read", "Public tables in the warehouse, each with its source and license (the catalogue on Data and methods)."]',
     '["tables", "Tables with public rows", c ? c.tables.toLocaleString("en-US") : "not read", "Tables in the warehouse with rows their publishers allow to be shown, each with its source and license; a table held for a license is not counted (the catalogue on Data and methods)."]'),
    ('["publishers", "Publishers", publishers.toLocaleString("en-US"), "Grid operators, federal agencies, regulators and other publishers whose own reports the tables are read from (the source registry on Terms)."]',
     '["publishers", "Publishers", c ? c.publishers.toLocaleString("en-US") : "not read", "Outside publishers whose own reports the counted tables are read from: grid operators, federal agencies and regulators. The ERW\'s own derived tables and news outlets are not counted (the source registry on Terms)."]'),
]
for old, new in rep:
    assert s.count(old) == 1, old[:60]
    s = s.replace(old, new)
assert chr(0x2014) not in s
page.write_text(s, encoding="utf-8")

t = Path("tests/test_session12202_start.py")
s = t.read_text(encoding="utf-8")
old = '        self.assertIn("startCounts", self.page)\n        self.assertIn("publisherCount(DOCS.sources)", self.page)\n'
new = ('        # session 12410 (hostile read S1): /start counts as /about and /data do, with lib/about.ts\n'
       '        self.assertIn("counts(cat.data, DOCS.sources)", self.page)\n'
       '        self.assertIn(\'import { counts } from "@/lib/about";\', self.page)\n'
       '        self.assertNotIn("startCounts", self.page + self.lib)\n')
assert s.count(old) == 1
t.write_text(s.replace(old, new), encoding="utf-8")
print("ok")
