// Energy Research Warehouse (ERW) site, session 30051 (row C990-38, its rest): the words of a choice, of its default and of its source as a
// visitor reads them. The lists in the code say which session, chain or ruling made a choice, for the people who build the
// site; landing 37 took the bracket at the end of each line out of a visitor's page, and the same words still stood inside
// the sources ("Session 75; docs/methods/shoulder_hours.md") and in brackets within the text. The internal view reads
// them whole (components/Internal.tsx, Said). Pure, no import: scripts and tests read this file as it is.

const WHO = /\b[Ss]essions? \d+|\b[Cc]hains? \d+|\bdata requests? \d+|\bowner's (?:\w+ )?(?:rulings?|words?|instruction|list|idea|menu)\b|\bowner's (?:to rule\b|\()|\bSamuel\b/;

/** The parts of a list of clauses that name no session, chain or ruling; within a clause the parts between commas are read the same way. */
function clauses(s: string): string {
  return oneName(s).split("; ").map((c) => (WHO.test(c) ? c.split(", ").filter((p) => !WHO.test(p)).join(", ") : c)).filter((c) => c.trim() && !LEANS.test(c)).join("; ");
}
/** A capital at the start, but a file's path or an address keeps its own first letter. */
const capital = (s: string) => (/^[\w.-]*[/_]|^[a-z][\w-]*\.[a-z]{2,}/.test(s) ? s : s.charAt(0).toUpperCase() + s.slice(1));
/** "sessions 96, 103 and 118" as one name, so no number of the list is left behind. */
const oneName = (s: string) => s.replace(/\b([Ss])essions? (\d+)(?:(?:, | and )(?:session )?\d+)+/g, "$1ession $2");
/** What is left of a clause that leaned on the one dropped before it ("which recomputed it"). */
const LEANS = /^(?:which|who|until then|before it)\b/i;

/** Text a visitor reads: brackets lose the clauses that name a session, a chain or a ruling, and "since session 118" goes. */
export function publicText(s: string): string {
  if (!WHO.test(s)) return s;
  const out = oneName(s)
    .replace(/ ?\(([^()]*)\)/g, (all, inner: string) => {
      if (!WHO.test(inner)) return all;
      const left = clauses(inner);
      return left ? `${all.startsWith(" ") ? " " : ""}(${left})` : "";
    })
    .replace(/,? ?\b(?:[Ss]ince|[Uu]ntil|[Bb]efore|[Ff]rom) (?:session|chain) \d+(?:'s [a-z]+)?,?/g, "")
    .replace(/(^|[.?!] )[^.?!]*\b[Dd]ecided by (?:session|chain) \d+[^.?!]*[.?!]/g, "$1")
    .replace(/\bAn? (assumption|choice) of session \d+/g, "The ERW's own $1")
    .replace(/ (?:of|by|in) session \d+\b/g, "");
  return capital(out.replace(/ {2,}/g, " ").trim());
}

/** A source a visitor reads: the same, and any clause left that names a session, a chain or a ruling is dropped, a lead-in to a colon alone
 *  ("Session 16's ruling: nothing inferred" keeps what follows). Nothing left is the ERW's own choice. */
export function publicSource(s: string): string {
  if (!WHO.test(s)) return s;
  const kept = publicText(s).split(/(?<=[.?!]) (?=[A-Z"(])/).map((sentence) => {
    if (!WHO.test(sentence)) return sentence;
    const lead = /^([^:;]*): /.exec(sentence);
    const body = lead && WHO.test(lead[1]) ? sentence.slice(lead[0].length) : sentence;
    if (!WHO.test(body)) return capital(body);
    const left = clauses(body.replace(/\.$/, ""));
    return left ? `${capital(left)}.` : "";
  }).filter((x) => x && !LEANS.test(x)).join(" ");
  return kept || "The ERW's own choice.";
}
