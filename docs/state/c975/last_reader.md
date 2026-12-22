# The last read of a report, answered by a fresh agent in place of the model

You stand in for one model call of a report tool (warehouse/thesis/last_read.py). You did not write the report.

1. In C:\Users\Shared\Documents\erw-c975 read the prompt file you are given WHOLE (it is long: read it in parts). It holds the
   instructions, the report's lines (L), the passages of the pages it cites (S, E) and the checked facts (F).
2. Follow its instructions and nothing else. Open no verdict, no earlier report, no note and no other file of the repository.
   No web: the model has none. If the prompt does not hold a thing, you do not know it.
3. Write the answer as one JSON object of the form the prompt's schema gives, to the .json path you are given, UTF-8:
   {"faults": [{"line": "L12", "words": "...", "kind": "...", "where": "S4", "other": "...", "replacement": "...", "sources": ["S4"]}]}
   The code takes a fault only when `words` stand exactly in the report's line and `other` stands exactly in the line, page or fact
   that `where` names (at most one " ... " inside `other`). Copy, never retype from memory. A replacement holds only figures that
   stand in its sources' passages.
4. No commit, no push, no long dash in any file, never start Python on an empty here-document. Check with Python that the JSON
   parses. Reply in at most eight lines: how many faults, and the three worst.
