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
import { CONTROL, Field } from "@/components/look";
import { NICHE_HELP, NICHE_LABEL, NICHE_PLACEHOLDER, NOT_OPEN_WORDS, NOT_SHOWN, RUN_ANYWAY, forReviewer, gate, nicheExamples, refusalWords } from "@/lib/thesis/niche";
import { REVIEWER_RUNS_OFF, runsOffWords } from "@/lib/thesis/runwords";  // session 14502: Run is off for a reviewer; the words are the route's too

type Refusal = { message: string; suggestions: string[] };
/** Chain 805: a reviewer's Run box (lib/thesis/access.ts): no "Run anyway"; a preview starts no run. Session 14502
 *  (Samuel's ruling B1 of 6 December 2026): Run is off for a reviewer. The form is drawn, its Run button disabled, and
 *  one plain line under it says so (`reports`: how many finished reports the page lists for the reviewer). The count of
 *  runs a link had left, and the minutes a reviewer's run would take, are no longer said: no run is promised. */
export type ReviewerBox = { preview: boolean; reports: number } | null;

export function RunForm({ reviewer = null }: { reviewer?: ReviewerBox }) {
  const router = useRouter();
  const box = useRef<HTMLInputElement>(null);
  const [niche, setNiche] = useState("");
  const [busy, setBusy] = useState(false);
  const [said, setSaid] = useState("");
  const [refusal, setRefusal] = useState<Refusal | null>(null);
  const [anyway, setAnyway] = useState(false);
  const off = !!reviewer && REVIEWER_RUNS_OFF;            // session 14502: the route refuses a reviewer's run as well (403)
  const closed = !!reviewer && (off || reviewer.preview);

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
    if (busy || closed) return;                           // session 14502: a closed box sends nothing, however it is submitted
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

  // chain 800 (session 13081, look B, from chain 820's wiring-thesis.patch): the box is drawn as the InputPanel is
  // (components/look/InputPanel.tsx): each input a labelled Field with the shared CONTROL, the one cardinal button. The
  // form keeps its own submit (busy, closed, the gate), so InputPanel's form is not used. The examples and the refusal's
  // suggestions are plain underlined words after "Try:"; each is still a button: it fills the field and goes nowhere.
  // Session 13083, from the first after-picture: in the 320 px box a button wraps as a block, so a comma between them
  // was left alone at a line's start; they now stand one under another, no commas, each at least 24 px tall. Their
  // hover carries "!": the brand's unpressed-button rule (app/tokens.css, unlayered) would draw them ink on a fog ground
  // under the pointer.
  const input = `${CONTROL} focus:border-accent focus:outline-none`;
  const chip = "min-h-6 cursor-pointer border-0 bg-transparent p-0 text-left text-ink underline decoration-muted underline-offset-2 hover:text-accent! hover:bg-transparent!";
  const words = (list: readonly string[], kind: "example" | "suggestion") => (
    <span className="flex min-w-0 flex-col items-start gap-0.5">
      {list.map((x) => (
        <button key={x} type="button" onClick={() => pick(x)} className={chip}
          data-thesis-example={kind === "example" ? x : undefined} data-thesis-suggestion={kind === "suggestion" ? x : undefined}>{x}</button>
      ))}
    </span>
  );
  // session 14502: the examples are the niches of the finished reports this reader is shown (lib/thesis/niche.ts
  // nicheExamples, read from the showcase's list); a click fills the box and sends nothing, as before
  const examples = nicheExamples(!!reviewer);
  return (
    <form onSubmit={send} className="flex flex-col gap-4" data-thesis-form="1" data-thesis-form-for={reviewer ? "reviewer" : "internal"}>
      <div className="flex flex-col gap-1.5">
        <Field id="thesis-niche" label={NICHE_LABEL}>
          <input ref={box} id="thesis-niche" name="niche" type="text" required minLength={8} maxLength={400} autoComplete="off" placeholder={NICHE_PLACEHOLDER} value={niche}
            onChange={(e) => type(e.target.value)} aria-describedby="thesis-niche-help" className={input} />
        </Field>
        <p id="thesis-niche-help" className="sr-only">{NICHE_HELP}</p>
        {examples.length ? <p className="m-0 grid grid-cols-[auto_minmax(0,1fr)] gap-x-1.5 text-sm leading-snug" data-thesis-examples={examples.length}><span className="min-h-6 py-0.5">Try:</span>{words(examples, "example")}</p> : null}
      </div>
      <Field id="thesis-stage" label="Stage">
        <input id="thesis-stage" name="stage" type="text" maxLength={80} autoComplete="off" placeholder="Seed to Series B" className={input} />
      </Field>
      <Field id="thesis-geography" label="Geography">
        <input id="thesis-geography" name="geography" type="text" maxLength={80} autoComplete="off" placeholder="United States" className={input} />
      </Field>
      <button type="submit" disabled={busy || closed} aria-describedby={off ? "thesis-run-off" : undefined} className="min-h-[44px] w-full cursor-pointer border-0 bg-accent px-4 text-sm font-medium text-white disabled:cursor-default disabled:opacity-60" data-primary="1" data-thesis-run="1">{busy ? "Sending" : "Run"}</button>
      {/* session 14502 (Samuel's ruling B1 of 6 December 2026): Run is off for a reviewer, and one plain line says so, open
          under the button. The fold "Runs from this link" (session 14000), its count of runs left and "A run takes
          about ... the report opens on this page" promised a reviewer runs and are gone; the internal view's box holds
          no such line and is as it was. */}
      {off && reviewer ? <p id="thesis-run-off" className="m-0 max-w-[68ch] text-sm leading-snug text-ink" data-thesis-off="1">{runsOffWords(reviewer.reports)}</p> : null}
      {refusal ? (
        <div role="alert" className="border border-accent bg-white px-3 py-2 text-sm" data-thesis-refused="1">
          <p>{refusal.message}</p>
          <p className="mt-1.5 leading-snug" data-thesis-suggestions={refusal.suggestions.length}>{words(refusal.suggestions, "suggestion")}</p>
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
