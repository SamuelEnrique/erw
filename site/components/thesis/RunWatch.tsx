"use client";
// Energy Research Warehouse (ERW) site, session 135: Thesis Builder (/thesis). While a run is queued or running the
// page says so in plain words and asks GET /api/thesis/run?id= for its state every 15 seconds; when the state changes
// the page is read again, so a finished run shows its report without anyone reloading.
//
// Chain 805 (session 12404): the box shows the stage the run has reached on the strip of seven (the runner writes it into
// the row, site/lib/thesis/progress.ts), the minutes since Run and the minutes to expect. A run queued too long or
// running past its job's limit is told as stopped (tell()), and the page is read again so the reader sees what to do;
// nothing spins for ever. Reloading the page mid-run shows the same box: the state is the database's, not the browser's.
import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { HowItWorks } from "@/components/thesis/HowItWorks";
import { EXPECT_MIN, minutesWords, tell } from "@/lib/thesis/progress";

export const EVERY_MS = 15_000;

type Row = { status: string; note: string; requested_at: string | null; started_at: string | null };

export function RunWatch({ runId, status, note = "", requestedAt = null, startedAt = null }: { runId: string; status: "queued" | "running"; note?: string; requestedAt?: string | null; startedAt?: string | null }) {
  const router = useRouter();
  const [row, setRow] = useState<Row>({ status, note, requested_at: requestedAt, started_at: startedAt });
  const [now, setNow] = useState<number>(() => Date.now());
  const [unread, setUnread] = useState(false);

  useEffect(() => {
    let alive = true;
    const ask = async () => {
      setNow(Date.now());
      try {
        const res = await fetch(`/api/thesis/run?id=${encodeURIComponent(runId)}`, { cache: "no-store", credentials: "same-origin" });
        const r = res.ok ? ((await res.json()) as Partial<Row>) : null;
        if (!alive) return;
        setUnread(!r);
        if (!r || typeof r.status !== "string") return;
        const next: Row = { status: r.status, note: typeof r.note === "string" ? r.note : "", requested_at: r.requested_at ?? requestedAt, started_at: r.started_at ?? startedAt };
        setRow(next);
        const told = tell(next, Date.now()).kind;
        if (r.status !== status || told === "stopped") router.refresh();
      } catch {
        if (alive) setUnread(true);
      }
    };
    const timer = setInterval(ask, EVERY_MS);
    return () => {
      alive = false;
      clearInterval(timer);
    };
  }, [runId, status, requestedAt, startedAt, router]);

  const t = tell(row, now);
  const since = t.kind === "queued" || t.kind === "running" ? t.minutes : 0;
  const head = t.kind === "queued" ? "Queued: the run is starting" : t.kind === "running" ? t.words : "Checking the run";
  return (
    <div className="mb-4 border border-rule bg-paper px-4 py-3 text-sm" role="status" aria-live="polite" data-thesis-watch={t.kind}>
      <p className="font-semibold">{head}</p>
      <p className="mt-0.5 text-xs">
        {since >= 1 ? `${minutesWords(since)} since Run. ` : "Just started. "}
        A report takes about {EXPECT_MIN.low} to {EXPECT_MIN.high} minutes. You can leave this page and come back to its address.
        {unread ? <span data-thesis-unread-state="1"> The state could not be read just now; asking again.</span> : null}
      </p>
      <div className="mt-3">
        <HowItWorks at={t.kind === "running" ? t.stage : null} compact />
      </div>
    </div>
  );
}
