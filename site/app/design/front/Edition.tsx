"use client";
// Chain 1011 (session 49200): the left of the edition strip on the three design pages. Samuel's word of 30 December 2026: where the strip
// read "Stanford," it shows the ERW's mark as the site's menu draws it (components/Wordmark.tsx: the three bars and "ERW" in ink), and the
// date beside it is today's in Pacific time, not a fixed day. The page is drawn on the server and kept until its next reader, so the
// server's day can be an old one: the browser works the Pacific day out again and shows its own, and looks again each minute.
import { useSyncExternalStore } from "react";
import { Wordmark } from "@/components/Wordmark";

const MON = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
const WEEK = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
const NBSP = String.fromCharCode(160);

/** Today in Pacific time, as 2026-12-30 (the form of lib/dailyrules.ts todayPacific). */
function pacific(): string {
  const p = new Intl.DateTimeFormat("en-CA", { timeZone: "America/Los_Angeles", year: "numeric", month: "2-digit", day: "2-digit" }).formatToParts(new Date());
  const get = (t: string) => p.find((x) => x.type === t)?.value ?? "";
  return `${get("year")}-${get("month")}-${get("day")}`;
}
/** "Wednesday, 30 December 2026" */
const words = (iso: string) => `${WEEK[new Date(`${iso}T12:00:00Z`).getUTCDay()]}, ${Number(iso.slice(8, 10))}${NBSP}${MON[Number(iso.slice(5, 7)) - 1]} ${iso.slice(0, 4)}`;
const everyMinute = (changed: () => void) => { const id = setInterval(changed, 60_000); return () => clearInterval(id); };

/** day: the server's Pacific day, shown until the browser has its own. home: where the mark leads, on a page that is not the front page. */
export function Edition({ day, home }: { day: string; home?: string }) {
  const today = useSyncExternalStore(everyMinute, pacific, () => day);
  const mark = <Wordmark height={16} />;
  return (
    <p className="f-today" data-edition="today">
      {home ? <a href={home} aria-label="ERW, the front page">{mark}</a> : mark}
      <span><time dateTime={today}>{words(today)}</time></span>
    </p>
  );
}
