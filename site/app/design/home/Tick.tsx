"use client";
// Chain 1017 (session 49600): a tile's figure, and the page's quiet refresh. The page is drawn on the server and kept for fifteen
// minutes; every five minutes an open page asks for the newest drawing. When a figure comes back changed, only the characters that
// changed roll in (CSS: .hp-tick [data-new]); a figure that did not change does not move, and is one piece of text.
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";

const EVERY_MS = 5 * 60_000;

/** Asks the server for the page again while the tab is in view. Draws nothing. */
export function Refresh() {
  const router = useRouter();
  useEffect(() => {
    const id = setInterval(() => { if (!document.hidden) router.refresh(); }, EVERY_MS);
    return () => clearInterval(id);
  }, [router]);
  return null;
}

export function Tick({ text }: { text: string }) {
  const [seen, setSeen] = useState({ text, was: text, turn: 0 });
  if (seen.text !== text) setSeen({ text, was: seen.text, turn: seen.turn + 1 });   // a new figure arrived: keep the one before it to tell which characters changed
  const now = [...text], was = [...seen.was], shift = was.length - now.length;   // compared from the right, so "9.98" against "10.02" lines its cents up
  // runs of characters: one that stayed is plain text, one that changed is its own piece and rolls in
  const runs: { text: string; changed: boolean; at: number }[] = [];
  now.forEach((ch, i) => {
    const changed = seen.turn > 0 && was[i + shift] !== ch, last = runs[runs.length - 1];
    if (last && !changed && !last.changed) last.text += ch;
    else runs.push({ text: ch, changed, at: i });
  });
  return (
    <span className="hp-tick">
      {runs.map((r) => r.changed ? <span key={`${seen.turn}-${r.at}`} data-new="1">{r.text}</span> : r.text)}
    </span>
  );
}
