"use client";
// Session 88: the calculator of /battery/customer. Everything here happens in the reader's browser. The fields live in
// this component's memory only: no form is submitted, nothing is put in the address, no request is made and nothing
// is stored (scripts/check-no-request.mjs drives a real browser through this page and counts the requests: none).
// The arithmetic is lib/customerbattery.ts, which imports nothing.
// Session 7504: a typed number is printed back as typed (typed, rate), and a refused one is told its range in words.
import { useState } from "react";
// Session 7513: a refused rate is told that the field takes dollars (inDollars), not its range alone.
import { BIGGER_SHARE, BIGGER_WORDS, FIELDS, SEASON_FIELDS, inDollars, qty, range, rate, readAll, readSeason, saving, shaveWords, typed, usd, yearBySeasons, type Example, type Season } from "@/lib/customerbattery";

const field = "w-full border border-rule bg-white px-2 py-1 text-sm";

/** `opensWith` (session 30044): an example the fields open on, said to be one until none of it is left; without it they open as FIELDS says. */
export function Calc({ opensWith }: { opensWith?: Example } = {}) {
  const blank = () => Object.fromEntries(FIELDS.map((f) => [f.key, f.start ?? ""]));
  const [text, setText] = useState<Record<string, string>>(() => (opensWith ? { ...opensWith.typed } : blank()));
  // entry 19, decided by chain 795 on 29 November 2026: up to two more seasons, four values each
  const [seasons, setSeasons] = useState<string[][]>(() => [["", "", "", ""], ["", "", "", ""]]);
  // the fields with no starting value of their own (the bill and the battery) that still hold the example
  const left = opensWith ? FIELDS.filter((f) => f.start === undefined && text[f.key] === opensWith.typed[f.key]).length : 0;
  const whole9 = opensWith !== undefined && FIELDS.every((f) => text[f.key] === opensWith.typed[f.key]);
  const r = readAll(text);
  const s = r.ok ? saving(r.x) : null;
  const x = r.ok ? r.x : null;
  const bad = (k: string) => !r.ok && r.missing.includes(k) && text[k].trim() !== "";
  const read = seasons.map((t) => readSeason(t));
  const whole = read.filter((v): v is Season => v !== "empty" && v !== null);
  const partly = read.findIndex((v) => v === null);
  const by = x && whole.length && partly < 0 ? yearBySeasons(x, whole) : null;
  const year = s ? (by ? by.year : s.yearSaved) : 0;
  return (
    <div className="grid gap-8 lg:grid-cols-[300px_minmax(0,1fr)]">
      <aside>
        <section className="mb-4 bg-paper px-4 py-4" aria-label="Your numbers">
          <h2 className="mb-1 font-serif text-lg text-accent">Your numbers</h2>
          <p className="mb-3 text-xs text-muted">From your own bill and your own battery quote. Nothing here leaves this page.</p>
          {opensWith && left > 0 ? (
            <div className="mb-3 border-l-2 border-accent bg-white px-3 py-2 text-sm" data-example={left}>
              <p>{whole9 ? <><strong>An example, not your bill:</strong> a 400 kW customer and a 4 hour battery, at {opensWith.tariff}.</>
                : <><strong>Part of this is still the example:</strong> {left} of the {FIELDS.filter((f) => f.start === undefined).length} numbers of your bill and battery.</>}</p>
              <button type="button" className="mt-2 border border-rule bg-white px-3 py-1 text-sm" data-example-clear="1" onClick={() => setText(blank())}>Clear it and type mine</button>
            </div>
          ) : null}
          <div className="space-y-3 text-sm">
            {FIELDS.map((f) => (
              <label key={f.key} className="block">
                <span className="font-semibold">{f.label}</span> <span className="text-xs text-muted">{f.unit}</span>
                <input
                  type="text" inputMode="decimal" autoComplete="off" name={f.key} data-field={f.key} value={text[f.key]} className={field}
                  aria-invalid={bad(f.key) ? "true" : undefined}
                  onChange={(e) => setText((t) => ({ ...t, [f.key]: e.target.value }))}
                />
                <span className={`block text-xs ${bad(f.key) ? "text-accent" : "text-muted"}`}>{bad(f.key) ? `Not a number this page can use (${range(f)}).${inDollars(f)}` : f.hint}</span>
              </label>
            ))}
          </div>
        </section>
        <section className="mb-4 bg-paper px-4 py-4" aria-label="Other seasons" data-seasons="1">
          <h2 className="mb-1 cursor-help font-serif text-lg text-accent" title="If your plan charges other rates in some months, type each season&#39;s months and rates. The rates above hold for the months left.">Other seasons</h2>
          {seasons.map((t, i) => (
            <fieldset key={i} className="mb-3 space-y-2 text-sm" data-season={i + 1}>
              <legend className="font-semibold">Season {i + 2}</legend>
              {SEASON_FIELDS.map((f, j) => (
                <label key={j} className="block">
                  <span>{f.label}</span> <span className="text-xs text-muted">{f.unit}</span>
                  <input type="text" inputMode="decimal" autoComplete="off" name={`season${i + 2}-${j}`} data-season-field={`${i + 1}-${j}`} value={t[j]} className={field}
                    onChange={(e) => setSeasons((all) => all.map((row, a) => (a === i ? row.map((v, b) => (b === j ? e.target.value : v)) : row)))} />
                </label>
              ))}
              {read[i] === null ? <span className="block text-xs text-accent" data-season-bad={i + 1}>Season {i + 2} is not whole: every value is needed ({range(SEASON_FIELDS[0])} months; rates as above).</span> : null}
            </fieldset>
          ))}
        </section>
      </aside>

      <div className="min-w-0" aria-live="polite">
        {!s || !x ? (
          <p className="mb-6 border border-rule bg-paper px-3 py-2 text-sm" role="status" data-result="waiting">
            Fill in every field to see what the battery saves. {!r.ok ? `${r.missing.length} of ${FIELDS.length} still needed.` : ""} No number is assumed for you.
          </p>
        ) : (
          <>
            <p className="mb-2 max-w-3xl font-serif text-xl leading-snug" data-result="summary">
              {left > 0 ? "In this example" : "On your numbers"}, a {typed(x.batteryKw)} kW battery holding {typed(x.batteryKwh)} kWh ({qty(s.hours, 1)} hours) lowers the bill by{" "}
              <span data-n="month">{usd(s.monthSaved)}</span> a month, <span data-n="year">{usd(year)}</span> a year{by ? " by your seasons" : ""}:{" "}
              <span data-n="demand">{usd(s.demandSaved)}</span> a month from a lower peak and <span data-n="energy">{usd(s.energySaved)}</span> a month from moving energy.
            </p>
            {/* chain 1010, items BAT-19 and BIL-06: what the figure is and is not. The second sentence is about the example
                the page opens on (Seattle City Light's time-of-use rates), so it is drawn while the example is on the page. */}
            <p className="mb-6 max-w-3xl text-sm" data-not-a-return={left > 0 ? "example" : "own"}>
              This is the saving on the bill, not a return: what the battery costs is not counted.{left > 0 ? <span data-on-the-rate="1"> It is taken to be on the city&apos;s optional time-of-use rate already.</span> : null}
            </p>
            <div className="mb-10 grid gap-6 sm:grid-cols-3">
              <div className="border-t-2 border-accent pt-2">
                <div className="text-xs uppercase tracking-wide text-muted">Saved a year</div>
                <div className="font-serif text-3xl" data-n="year-tile">{usd(year)}</div>
                <div className="text-xs text-muted" data-year-by={by ? "seasons" : "twelve"}>{by
                  ? by.parts.map((p, i) => `${p.months} ${p.months === 1 ? "month" : "months"} at ${usd(p.month)}`).join(", ") + "."
                  : `${usd(s.monthSaved)} a month, twelve months alike.`}{partly >= 0 ? ` Season ${partly + 2} is not whole, so it is not counted.` : ""}{whole.length && !by && partly < 0 ? " The seasons typed take twelve months or more: none is left for the rates above, so they are not counted." : ""}</div>
              </div>
              <div className="border-t-2 border-accent pt-2">
                <div className="text-xs uppercase tracking-wide text-muted">From shaving the peak</div>
                <div className="font-serif text-3xl">{usd(s.demandSaved)}<span className="text-base text-muted"> a month</span></div>
                <div className="text-xs text-muted"><span className="cursor-help" title={shaveWords(s)} data-shave-share={s.long ? "85" : "100"}>{qty(s.shavedKw, 1)} kW</span> off a {typed(x.peakKw)} kW peak; the demand charge was {usd(s.demandBefore)} a month.
                  {/* chain 1010, item BIL-05: beside a battery whose power is over a quarter of the peak typed */}
                  {x.batteryKw > BIGGER_SHARE * x.peakKw ? <span data-bigger-battery={BIGGER_SHARE}> {BIGGER_WORDS}</span> : null}</div>
              </div>
              <div className="border-t-2 border-accent pt-2">
                <div className="text-xs uppercase tracking-wide text-muted">From shifting energy</div>
                <div className="font-serif text-3xl">{usd(s.energySaved)}<span className="text-base text-muted"> a month</span></div>
                <div className="text-xs text-muted">{qty(s.dischargedKwh)} kWh a day out at the peak rate, {qty(s.chargedKwh)} kWh a day in at the off-peak rate, {typed(x.days)} days.</div>
              </div>
            </div>

            <section className="mb-10">
              <h2 className="mb-3 border-b border-rule pb-1 font-serif text-xl text-accent">How the two numbers are made</h2>
              <ul className="max-w-3xl list-disc space-y-2 pl-5 text-sm">
                <li>
                  <strong>The peak.</strong> To lower your peak the battery must discharge through all {typed(x.peakHours)} hours of it. Its power allows <span className="cursor-help" title={shaveWords(s)}>{s.long ? <>{qty(s.powerKw, 1)} kW (85 percent of its {typed(x.batteryKw)} kW)</> : <>{typed(x.batteryKw)} kW</>}</span>;
                  its energy allows {qty(x.batteryKwh / x.peakHours, 1)} kW for that long; your peak is {typed(x.peakKw)} kW. The smallest of the three is what comes off:{" "}
                  <strong>{qty(s.shavedKw, 1)} kW</strong>, set by {s.limit === "power" ? "the battery's power" : s.limit === "energy" ? "the battery's energy" : "your peak itself"}.
                  At {rate(x.demandCharge)} per kW that is {usd(s.demandSaved)} a month.
                </li>
                <li>
                  <strong>The energy.</strong>{" "}
                  {s.shifts ? (
                    <>Each day it runs, the battery puts out {qty(s.dischargedKwh)} kWh in the peak hours and takes in {qty(s.chargedKwh)} kWh off-peak (more, because of the round
                      trip). That is {usd(s.shiftPerDay)} a day, {usd(s.energySaved)} over {typed(x.days)} days.{s.capped ? <span data-capped={s.capKwh}> The battery holds {typed(x.batteryKwh)} kWh,
                      but your building takes at most {qty(s.capKwh)} kWh in the peak hours ({typed(x.peakKw)} kW for {typed(x.peakHours)} hours): only that much is moved.</span> : null}</>
                  ) : (
                    <>At your rates moving energy does not pay: each kWh out at the peak rate costs more than it saves once the round trip is counted (the peak rate would
                      have to pass ${qty(s.breakEvenRate, 3)} per kWh). So the battery is run only for the peak, {qty(s.cyclesForPeak)} kWh a day, and the energy it loses
                      on the way is a cost: {usd(s.energySaved)} a month.</>
                  )}
                </li>
                <li><strong>The year</strong> {by ? <>is the sum over your seasons: {by.firstMonths} {by.firstMonths === 1 ? "month" : "months"} at the rates above and each other season&apos;s months at its own rates, the same peak, battery and days.</>
                  : <>is the month twelve times. Type your plan&apos;s other seasons under the fields to count each at its own rates.</>}</li>
              </ul>
            </section>
          </>
        )}
      </div>
    </div>
  );
}
