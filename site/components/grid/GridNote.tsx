// Energy Research Warehouse (ERW) site, chain 800, session 13094 (the laptop's audit row LA61; brand read B4): a note of
// the Grid tool's Network and Gravity views, word for word, in a Fold under its table or chart, where it stood as a grey
// paragraph (look B: no visible grey paragraph; a paragraph at most 68 characters a line). Server or client, no state.
import type { ReactNode } from "react";
import { Fold } from "@/components/look";

export function GridNote({ label, mark, children }: { label: string; mark: string; children: ReactNode }) {
  return (
    <div className="mt-2 max-w-3xl" data-grid-note={mark}>
      <Fold label={label}><div className="max-w-[68ch] text-sm">{children}</div></Fold>
    </div>
  );
}
