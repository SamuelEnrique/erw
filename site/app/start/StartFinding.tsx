"use client";
// Chain 800, session 14000 (the mockup "Start", Samuel's word of 5 December 2026): today's finding on /start, with its
// chart, as Research shows it (components/research/Daily.tsx): the day is chosen by the date in Pacific time, in the
// browser, from the approved findings the server hands over (lib/daily.ts approvedFindings; nothing unapproved travels).
// The page as built chooses first; the browser chooses again once open, so a page built yesterday shows today's. With
// no finding dated today or before, the page's live grid figure with its chart takes the place: never an empty slot.
import { useEffect, useState, type ReactNode } from "react";
import { SiteLink as Link } from "@/components/SiteLink";
import { Stage } from "@/components/research/motion/Stage";
import type { Finding } from "@/components/research/motion/types";
import { dayWords, pickDay, todayPacific } from "@/lib/dailyrules";

const H2 = "m-0 font-serif text-[22px] font-semibold text-ink";

export function StartFinding({ approved, built, fallback }: { approved: Finding[]; built: string; fallback: ReactNode }) {
  const [today, setToday] = useState(built);
  useEffect(() => { const id = setTimeout(() => setToday(todayPacific()), 0); return () => clearTimeout(id); }, []);
  const f = pickDay(approved, today);
  if (!f) return <>{fallback}</>;
  const isToday = f.date === today;
  return (
    <section className="flex flex-col gap-3" aria-labelledby="start-finding" data-start-finding={f.id} data-start-finding-date={f.date}>
      {/* the Stage draws the finding's own title, its chart and its source line, as on Research */}
      <h2 id="start-finding" className={H2}>{isToday ? "Today's finding" : `The finding of ${dayWords(f.date)}`}</h2>
      {/* session 14000 (the mockup "Start"): the finding's sentence, its figure in words, is read before the chart */}
      <p className="m-0 max-w-[68ch] font-serif text-lg font-semibold leading-snug text-ink" data-start-finding-sentence="1">{f.sentence}</p>
      <Stage key={f.id} f={f} />
      <p className="m-0 text-xs text-muted">
        Table {f.table.join(", ")}, from {f.publisher}. <Link href="/research">Open Research</Link>
      </p>
    </section>
  );
}
