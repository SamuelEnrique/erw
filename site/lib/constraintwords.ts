// Energy Research Warehouse (ERW) site, session 30059 (the launch audit's line on /congestion: "the ranking is of codes with no line
// name or place"): what a binding constraint is, in words, taken from what its operator writes and nothing else. SPP names the
// monitored element beside its code ("LN CRKCREEK - CUDAHY1"); CAISO's code holds the two buses, their voltages and the kind of
// branch ("22192_DOUBLTTP_138_22300_FRIARS  _138_BR_1 _1"). A name keeps the operator's own spelling: no full name or place is
// guessed. Where neither form is found there are no words, and the code stands alone. Pure, no import.

const SPP = /^(LN|XFMR|PS) (\S+) - (\S+)$/;
const CAISO = /^\d+_(.+?)\s*_\s*([\d.]+)_\d+_(.+?)\s*_\s*([\d.]+)_(BR|XF)_/;

const kv = (s: string) => String(Number(s));

export function constraintWords(name: string, monitored: string | null | undefined): string | null {
  const s = SPP.exec(monitored ?? "");
  if (s) {
    const [, kind, a, b] = s;
    if (kind === "LN") return a === b ? `Line at ${a}` : `Line from ${a} to ${b}`;
    if (kind === "PS") return a === b ? `Phase shifter at ${a}` : `Phase shifter from ${a} to ${b}`;   // SPP's own names hold PHSHFT
    return a === b ? `Transformer at ${a}` : `Transformer from ${a} to ${b}`;
  }
  if (monitored === "Multi-Element Constraint") return "Several elements together";
  const c = CAISO.exec(name);
  if (c) {
    const [, a, va, b, vb, kind] = c;
    const volts = Number(va) === Number(vb) ? `${kv(va)} kV` : `${kv(va)} to ${kv(vb)} kV`;
    const what = kind === "XF" ? "Transformer" : Number(va) === Number(vb) ? "Line" : "Branch";
    return a === b ? `${what} at ${a}, ${volts}` : `${what} from ${a} to ${b}, ${volts}`;
  }
  if (/_NG(_|\d|$)|Nomogram/.test(name)) return "Nomogram: one limit on several elements together";
  return null;
}

/** Session 30067 (row C990-57): the constraint inside a sentence: "the line from RUSSETT to SBROWN", else its code. */
export function constraintNoun(name: string, monitored: string | null | undefined): string {
  const w = constraintWords(name, monitored);
  return w && identifies(w) ? `the ${w[0].toLowerCase()}${w.slice(1)}` : `the ${w?.startsWith("Nomogram") ? "nomogram" : "constraint"} ${name}`;
}
/** Whether the words name the element ("Line from A to B") and so can lead its row; "Nomogram: ..." fits many rows alike. */
export const identifies = (words: string): boolean => /^(Line|Transformer|Phase shifter|Branch) /.test(words);
