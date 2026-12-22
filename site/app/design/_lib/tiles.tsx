"use client";
// Chain 985 (session 33025): the states as one square each, a button a state, and the same choice as a list below (on a phone a square is 30 px wide). The colour, the word under the letters and the picture's name are the page's.
import { Choose } from "./stage";
import { TILE } from "./where";
export function Tiles({ fill, ink, sub, say, on, pick, label, none }: { fill: (s: string) => string; ink: (s: string) => string; sub: (s: string) => string; say: (s: string) => string; on: string; pick: (s: string) => void; label: string; none?: string }) {
  return (
    <div className="w-full" style={{ maxWidth: 700 }}><div role="group" aria-label={label} className="grid" style={{ gridTemplateColumns: "repeat(11, minmax(0, 1fr))", gap: 3, maxWidth: 700 }}>{Object.entries(TILE).map(([s, [r, c]]) => <button key={s} type="button" data-bar="" aria-pressed={on === s} aria-label={`${s.toUpperCase()} ${sub(s)}, ${say(s)}`} onClick={() => pick(s)} className="flex flex-col items-center justify-center p-0" style={{ gridRow: r + 1, gridColumn: c + 1, height: "clamp(30px, 4.3vw, 52px)", background: fill(s), color: ink(s), border: "none", outline: on === s ? "3px solid var(--color-ink)" : undefined, outlineOffset: -1, transition: "background 300ms" }}><span className="text-xs font-semibold leading-none sm:text-sm">{s.toUpperCase()}</span><span className="mt-0.5 hidden text-xs leading-none tabular-nums sm:block">{sub(s)}</span></button>)}</div>
      <div className="mt-2"><Choose label="State" value={on} onPick={pick} of={[...(none ? [["", none] as const] : []), ...Object.keys(TILE).map((s) => [s, say(s).split(":")[0]] as const).sort((a, b) => a[1].localeCompare(b[1]))]} /></div></div>);
}
