"use client";
// Energy Research Warehouse (ERW) site, session 135: Thesis Builder (/thesis), the form that asks for a run. It sends
// the niche, and a stage and a geography when given, to POST /api/thesis/run; when the run is queued the address
// becomes /thesis?run=<its id> and the page shows its state.
//
// Session 169, the gate on the niche (lib/thesis/niche.ts, the same module the route reads). A sector or a market
// topic is refused before a run is queued: the refusal's sentence, three to five narrower niches as chips (a click
// puts the chip in the box; Run is still the reader's to press), and a "Run anyway" box. A refusal the curated table
// answers is shown at once, with no request; any other input goes to the route, which decides and answers the same
// way. The box is unticked whenever the niche's words change, so it only ever speaks for the input it was ticked on.
import { useRouter } from "next/navigation";
import { useRef, useState, type FormEvent } from "react";
import { NICHE_EXAMPLES, NICHE_HELP, NICHE_LABEL, NICHE_PLACEHOLDER, NOT_OPEN_WORDS, NOT_SHOWN, RUN_ANYWAY, forReviewer, gate, refusalWords } from "@/lib/thesis/niche";
import { EXPECT_MIN } from "@/lib/thesis/progress";

type Refusal = { message: string; suggestions: string[] };
/** Chain 805: a reviewer's Run box (lib/thesis/access.ts): no "Run anyway"; the runs left over the review when the
 *  database counts them (migration 041, `used`), else the number a day the link allows; a preview starts no run. */
export type ReviewerBox = { preview: boolean; cap: number; perDay: number; used: number | null } | null;

export function RunForm({ reviewer = null }: { reviewer?: ReviewerBox }) {
  const router = useRouter();
  const box = useRef<HTMLInputElement>(null);
  const [niche, setNiche] = useState("");
  const [busy, setBusy] = useState(false);
  const [said, setSaid] = useState("");
  const [refusal, setRefusal] = useState<Refusal | null>(null);
  const [anyway, setAnyway] = useState(false);

  function type(v: string) {
    setNiche(v);
    setAnyway(false);
    setSaid("");
  }
  function pick(v: string) {
    type(v);
    setRefusal(null);
    box.current?.focus();
  }

  async function send(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    if (busy) return;
    const f = new FormData(e.currentTarget);
    const asked = String(f.get("niche") ?? niche).replace(/\s+/g, " ").trim();      // the box as it stands, whatever set it
    setSaid("");
    // session 13505 (first-visit FT5): a reviewer's battery or storage niche is answered here, before the gate, and
    // nothing is sent: such a run would be counted and then hidden from the reviewer (lib/thesis/access.ts)
    if (reviewer && NOT_SHOWN.test(asked)) {
      setRefusal(null);
      setSaid(NOT_OPEN_WORDS);
      return;
    }
    if ((!anyway || reviewer) && asked.length >= 8) {
      // the rules, here as in the route: a refusal the table answers needs no request
      const g = gate(asked);
      if (g.verdict === "refuse" && g.suggestions.length) {
        // session 13505 (first-visit FT4): a reviewer is offered no battery or storage chip
        setRefusal({ message: refusalWords(asked), suggestions: reviewer ? forReviewer(g.suggestions) : g.suggestions });
        return;
      }
    }
    const body = { niche: asked, stage: String(f.get("stage") ?? ""), geography: String(f.get("geography") ?? ""), ...(anyway && !reviewer ? { run_anyway: true } : {}) };
    setBusy(true);
    try {
      const res = await fetch("/api/thesis/run", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body), cache: "no-store", credentials: "same-origin" });
      if (res.status === 404) {
        setSaid(reviewer ? "This review link is not open in this browser." : "The internal view is not open in this browser.");
        return;
      }
      const r = (await res.json().catch(() => null)) as { ok?: boolean; run_id?: string; reason?: string; refused?: boolean; suggestions?: unknown } | null;
      if (r && r.ok && r.run_id) {
        setRefusal(null);
        router.push(`/thesis?run=${encodeURIComponent(r.run_id)}`);
        router.refresh();
        return;
      }
      if (r && r.refused) {
        const chips = (Array.isArray(r.suggestions) ? r.suggestions : []).filter((s): s is string => typeof s === "string").slice(0, 5);
        setRefusal({ message: r.reason || refusalWords(asked), suggestions: reviewer ? forReviewer(chips) : chips });
        return;
      }
      setSaid(r?.reason || "The run could not be queued.");
    } catch {
      setSaid("The run could not be queued.");
    } finally {
      setBusy(false);
    }
  }

  const input = "w-full border border-muted bg-white px-2 py-1.5 text-base text-ink focus:border-accent focus:outline-none sm:text-sm";
  const chip = "border border-rule bg-white px-2 py-1 text-left text-xs text-ink hover:border-accent";
  const left = reviewer && reviewer.used !== null ? Math.max(0, reviewer.cap - reviewer.used) : null;
  const closed = !!reviewer && (reviewer.preview || left === 0);
  return (
    <form onSubmit={send} className="grid gap-3" data-thesis-form="1" data-thesis-form-for={reviewer ? "reviewer" : "internal"}>
      <label className="block min-w-0 text-sm font-medium">{NICHE_LABEL}
        <input ref={box} name="niche" type="text" required minLength={8} maxLength={400} autoComplete="off" placeholder={NICHE_PLACEHOLDER} value={niche}
          onChange={(e) => type(e.target.value)} aria-describedby="thesis-niche-help" className={`mt-1 ${input}`} />
      </label>
      <p id="thesis-niche-help" className="sr-only">{NICHE_HELP}</p>
      <p className="flex flex-wrap items-center gap-1.5" data-thesis-examples="1">
        {NICHE_EXAMPLES.map((x) => <button key={x} type="button" onClick={() => pick(x)} className={chip} data-thesis-example={x}>{x}</button>)}
      </p>
      <div className="grid grid-cols-2 gap-3">
        <label className="block min-w-0 text-sm font-medium">Stage
          <input name="stage" type="text" maxLength={80} autoComplete="off" placeholder="Seed to Series B" className={`mt-1 ${input}`} />
        </label>
        <label className="block min-w-0 text-sm font-medium">Geography
          <input name="geography" type="text" maxLength={80} autoComplete="off" placeholder="United States" className={`mt-1 ${input}`} />
        </label>
      </div>
      <button type="submit" disabled={busy || closed} className="min-h-11 border border-accent bg-accent px-4 py-2 text-sm font-semibold text-white disabled:opacity-60" data-thesis-run="1">{busy ? "Sending" : "Run"}</button>
      {reviewer ? (
        <p className="text-xs" data-thesis-left={left === null ? "day" : left}>
          {reviewer.preview ? "Preview: this box starts no run."
            : left === 0 ? `This link has started its ${reviewer.cap} runs.`
            : left !== null ? `${left} of ${reviewer.cap} runs left with this link.`
            : `This link starts up to ${reviewer.perDay} runs a day.`}
          {/* session 13505 (first-visit FT9): the minutes from progress.ts, and only while the box can start a run */}
          {closed ? null : <>{" "}A run takes about {EXPECT_MIN.low} to {EXPECT_MIN.high} minutes; the report opens on this page.</>}
        </p>
      ) : null}
      {refusal ? (
        <div role="alert" className="border border-accent bg-white px-3 py-2 text-sm" data-thesis-refused="1">
          <p>{refusal.message}</p>
          <p className="mt-1.5 flex flex-wrap items-center gap-1.5" data-thesis-suggestions={refusal.suggestions.length}>
            {refusal.suggestions.map((x) => <button key={x} type="button" onClick={() => pick(x)} className={chip} data-thesis-suggestion={x}>{x}</button>)}
          </p>
          {reviewer ? null : (
            <label className="mt-2 flex w-fit items-center gap-1.5 text-xs text-muted">
              <input type="checkbox" checked={anyway} onChange={(e) => setAnyway(e.target.checked)} data-thesis-anyway="1" />{RUN_ANYWAY}
            </label>
          )}
        </div>
      ) : null}
      {said ? <p role="alert" className="text-sm text-accent" data-thesis-said="1">{said}</p> : null}
    </form>
  );
}
