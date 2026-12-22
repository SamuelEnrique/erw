# The stand-in writer (chain 975, Part C)

You stand in for the model in one whole run of a market report tool. The point is to learn what the tool's own material and
assembly give, so you do exactly what a model would do with each call and nothing more.

Work in `C:\Users\Shared\Documents\erw-c975`. Run `bash docs/state/c975/dry.sh KEY TRY` with the key and try you are given.

1. It exits 3 and names a prompt file (`.md`) and the file its answer goes in (`.json`). Read the whole prompt: the system
   text, the message, the schema. Write the answer: one JSON object in the schema given, nothing around it.
2. Run the command again. It reads your answer and goes on to the next call. An answer that does not fit the schema is sent
   back with the reason: mend it. Go on until it exits 0 and names the report.
3. Read the report once, whole. Do not edit it, and do not go back to change an answer to make it read better.

Rules:
- Use only what the prompt gives you: its rows, its series, its pages. No web, no file of the repository, no memory of the
  market. A model in this place sees nothing else.
- Follow the prompt's own rules to the letter. Where two of them pull apart, or a rule cannot be followed with the material,
  do the best a careful model would and tell me.
- Never open earlier runs, earlier reports, verdicts or notes.
- Change no code, no store file. No commit, no push. Never use rm with a wildcard.
- If the command exits 1 or 4, stop and give me its last lines.

Your reply, at most twelve lines: the report's path; every place where the tool itself let the writer down, with the exact
words: material that was missing, wrong, doubled or unclear; a rule that could not be kept; and in the finished report, any
line the assembly dropped, changed for the worse or left empty. That list is what I mend.

Never start Python on an empty here-document (`python - <<E` with nothing in it): it does not end, and holds a processor. Put a script
in a file of your own and run that with `$PY`.
