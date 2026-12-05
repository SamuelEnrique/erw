// Chain 820 (session 12801, the personal laptop): the look parts (docs/reviews/scv-2026-12-04/look-parts.md).
// SentenceInputs: the alternative to the left panel. The headline is a sentence whose underlined words are real
// controls ("A [100] MW load running [flat] in [ERCOT North] paid ..."): each a <select> or an <input>, each with a
// label a screen reader reads, underlined in cardinal (a control, one of cardinal's three jobs). A plain GET form, so
// the address holds the case; with onChange the page can redraw as a chosen word is changed, and the button stays for
// a reader without script. A typed figure is never sent on each keystroke: it goes with the form (Enter or the button),
// which onSubmit may take over to open the new address in place. Inputs the sentence does not hold (Folds) go in
// children, inside the same form.
import type { ChangeEvent, FormEvent, ReactNode } from "react";

export type SentenceSelect = { kind: "select"; name: string; label: string; value: string; options: { value: string; label: string }[] };
export type SentenceNumber = { kind: "number"; name: string; label: string; value: number | string; min?: number; max?: number; step?: number | "any"; width?: number };
export type SentencePart = string | SentenceSelect | SentenceNumber;

export type SentenceInputsProps = {
  /** the sentence, in order: words, and the controls among them */
  parts: SentencePart[];
  /** the form's name for a screen reader ("Your load") */
  label: string;
  /** the button's words ("Show the cost"); no button when null */
  submit?: string | null;
  action?: string;
  /** called with a select's name and its new value, as it is chosen */
  onChange?: (name: string, value: string) => void;
  /** called with every named value of the form, in place of the plain GET */
  onSubmit?: (values: Record<string, string>) => void;
  /** inputs under the sentence, in the same form (Folds) */
  children?: ReactNode;
  /** words after the sentence, in the same line (the answer, once computed) */
  after?: ReactNode;
};

// a select is as wide as the word chosen, not its longest option, where the browser sizes fields to their content
// (field-sizing; elsewhere it keeps the native width), and never wider than the line: a long name ("Lower Colorado River
// Authority load zone") is cut short on a phone rather than pushing the page sideways
const WORD = "mx-1 inline-block [field-sizing:content] max-w-full truncate h-11 cursor-pointer appearance-none border-0 border-b-2 border-accent bg-transparent px-0 align-baseline font-serif [font-size:inherit] font-semibold text-ink";

export function SentenceInputs({ parts, label, submit = "Show", action, onChange, onSubmit, after, children }: SentenceInputsProps) {
  const change = (name: string) => (onChange ? (e: ChangeEvent<HTMLSelectElement>) => onChange(name, e.target.value) : undefined);
  const submitted = onSubmit ? (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    const out: Record<string, string> = {};
    new FormData(e.currentTarget).forEach((v, k) => { if (typeof v === "string") out[k] = v; });
    onSubmit(out);
  } : undefined;
  return (
    <form data-look="sentence-inputs" aria-label={label} action={action} method="get" onSubmit={submitted}>
      <p className="m-0 max-w-[68ch] font-serif text-[20px] font-semibold leading-[1.9] text-ink sm:text-[24px]">
        {parts.map((p, i) => {
          if (typeof p === "string") return <span key={i}>{p}</span>;
          const id = `sentence-${p.name}`;
          return (
            <span key={p.name} className="whitespace-nowrap">
              <label htmlFor={id} className="sr-only">{p.label}</label>
              {p.kind === "select"
                ? <select id={id} name={p.name} {...(onChange ? { value: p.value, onChange: change(p.name) } : { defaultValue: p.value })} className={WORD}>
                    {p.options.map((o) => <option key={o.value} value={o.value}>{o.label}</option>)}
                  </select>
                : <input id={id} name={p.name} type="number" inputMode="decimal" min={p.min} max={p.max} step={p.step} defaultValue={p.value} autoComplete="off"
                    style={{ width: `${p.width ?? Math.max(3, String(p.value).length + 1)}ch` }} className={`${WORD} text-right`} />}
            </span>
          );
        })}
        {after ? <span data-sentence-after="1"> {after}</span> : null}
      </p>
      {children ? <div data-sentence-more="1" className="mt-3 max-w-[68ch]">{children}</div> : null}
      {submit ? <button type="submit" data-primary="1" className="mt-3 min-h-[44px] cursor-pointer border-0 bg-accent px-4 text-sm font-medium text-white">{submit}</button> : null}
    </form>
  );
}
