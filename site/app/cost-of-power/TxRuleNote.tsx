// Chain 1010, item SIT-01 (an OWNER item): the note on Texas's rule for a large new load, beside each place "Your
// load" speaks of ERCOT's four summer peaks. The note's words and figures are lib/siting.ts's (txRuleNote), read from
// data/siting/tx_wires_rule.json, which is typed by hand from the Commission's order. While that file holds no figure
// this draws nothing.
import { SITING_FILES } from "@/lib/sitingdata";
import { txRuleNote, txRuleOn } from "@/lib/siting";

export function TxRuleNote({ at }: { at: string }) {
  const note = txRuleNote(SITING_FILES), rule = txRuleOn(SITING_FILES);
  if (!note || !rule) return null;
  return (
    <span data-tx-rule-note={at}> {note} For such a load the four peaks below save nothing: see the transmission column of the All grids tab. (<a href={rule.url} className="underline" rel="noopener">the Commission&apos;s order</a>)</span>
  );
}
