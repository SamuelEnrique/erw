"use client";
// Energy Research Warehouse (ERW) site, chain 1002 (session 44004): a long list that shows its first rows on a phone and opens on a
// tap. On a wide screen every row stands (news.css draws the button only under 900 px), and every row is in the page.
import { useState, type ReactNode } from "react";

/** `keep`: how many a phone shows; a table of groups marks the rows it hides itself (data-deep). */
export function Fold({ children, n, what, className, keep = 5 }: { children: ReactNode; n: number; what: string; className?: string; keep?: number }) {
  const [open, setOpen] = useState(false);
  return (
    <>
      <div className={className} data-fold={open || n <= keep ? undefined : 1}>{children}</div>
      {open || n <= keep ? null : <button type="button" className="more" onClick={() => setOpen(true)}>{keep === 5 ? `Show the other ${n - 5} ${what}` : `Show all ${n} ${what}`}</button>}
    </>
  );
}
