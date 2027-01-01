"use client";
// Session 49504 (chain 1016): on the kit's demo page alone, a button that draws its pieces again, so that a motion that plays once can be seen twice.
import { Fragment, useState, type ReactNode } from "react";

export function Again({ children }: { children: ReactNode }) {
  const [n, setN] = useState(0);
  return (
    <div>
      <Fragment key={n}>{children}</Fragment>
      <button type="button" onClick={() => setN(n + 1)} className="mt-3 min-h-[24px] border border-rule bg-white px-3 py-1 text-sm">Play again</button>
    </div>
  );
}
