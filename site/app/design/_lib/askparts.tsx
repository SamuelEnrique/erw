"use client";
// Chain 985 (session 33003): the question box the two Ask directions share. A design: nothing is sent from it.
import { useId } from "react";

export function QuestionBox({ value, wide = false }: { value: string; wide?: boolean }) {
  const id = useId();
  return (
    <form onSubmit={(e) => e.preventDefault()} aria-label="Ask a question" className="bg-paper p-4 sm:p-5">
      <label htmlFor={`${id}q`} className="block text-sm font-semibold">Your question</label>
      <div className={`mt-1.5 grid gap-3 ${wide ? "sm:grid-cols-[minmax(0,1fr)_auto]" : ""}`}>
        <textarea id={`${id}q`} key={value} rows={4} maxLength={400} defaultValue={value} style={{ fontFamily: "var(--font-sans)", height: wide ? "clamp(66px, calc(190px - 9vw), 140px)" : 108, resize: "none" }} className="w-full border bg-white px-3 py-2 text-[16px] leading-snug" />
        <button type="submit" disabled className="min-h-[44px] self-start border border-muted bg-white px-6 text-sm text-muted">Ask</button>
      </div>
      <p className="m-0 mt-2 text-xs text-muted">Ask is off on this drawing: nothing you type is sent.</p>
    </form>
  );
}
