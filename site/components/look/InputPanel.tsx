// Chain 820 (session 12801, the personal laptop): the look parts (docs/reviews/scv-2026-12-04/look-parts.md).
// InputPanel: the left fog panel that holds every input of a tool (the brandbook's anatomy of a tool page: the left box
// holds the inputs, the right side only results). Each input is a Field: a visible label tied to its control, the
// control at least 44 px tall. Long lists go into Folds (./Fold). One primary button, in cardinal. A plain GET form by
// default, so the page's address holds the reader's choices and a shared address opens the same case.
import type { ReactNode, SelectHTMLAttributes, InputHTMLAttributes, FormHTMLAttributes } from "react";

/** a control's own class: 44 px tall, its edge the captions grey (a rule-colored edge is too faint for a control) */
export const CONTROL = "min-h-[44px] w-full border border-muted bg-surface px-2 text-base text-ink sm:text-sm";

export type FieldProps = {
  /** the id the control carries; the label points at it */
  id: string;
  /** the label, sentence case ("Load, MW") */
  label: string;
  /** the control: a <select> or <input> with this id, or Select / NumberInput below */
  children: ReactNode;
};

export function Field({ id, label, children }: FieldProps) {
  return (
    <div data-field={id} className="flex flex-col gap-1">
      <label htmlFor={id} className="text-sm font-medium text-ink">{label}</label>
      {children}
    </div>
  );
}

export type Option = { value: string; label: string };

export function Select({ options, className, ...rest }: SelectHTMLAttributes<HTMLSelectElement> & { options: Option[]; id: string }) {
  return (
    <select {...rest} className={`${CONTROL} ${className ?? ""}`}>
      {options.map((o) => <option key={o.value} value={o.value}>{o.label}</option>)}
    </select>
  );
}

export function NumberInput({ className, ...rest }: InputHTMLAttributes<HTMLInputElement> & { id: string }) {
  return <input type="number" inputMode="decimal" {...rest} className={`${CONTROL} font-mono ${className ?? ""}`} />;
}

export type InputPanelProps = {
  /** the panel's name for a screen reader, and its title if shown ("Your load") */
  title: string;
  /** write the title above the fields (serif, ink); a panel under an obvious heading may leave it to screen readers */
  showTitle?: boolean;
  /** the one button's words ("Show the cost") */
  submit: string;
  /** where the form goes; the page itself by default */
  action?: string;
  method?: "get" | "post";
  onSubmit?: FormHTMLAttributes<HTMLFormElement>["onSubmit"];
  /** Fields, then Folds that hold the long lists */
  children: ReactNode;
};

export function InputPanel({ title, showTitle = true, submit, action, method = "get", onSubmit, children }: InputPanelProps) {
  return (
    <form data-look="input-panel" aria-label={title} action={action} method={method} onSubmit={onSubmit} className="flex flex-col gap-4 border border-rule bg-paper p-4">
      {showTitle ? <h2 className="m-0 font-serif text-[20px] font-semibold text-ink">{title}</h2> : null}
      {children}
      <button type="submit" data-primary="1" className="min-h-[44px] w-full cursor-pointer border-0 bg-accent px-4 text-sm font-medium text-white">{submit}</button>
    </form>
  );
}

/** The page's two columns: the inputs at the left (320 px), the results at the right; one column on a phone, the
 *  inputs first. Session 14502 (/thesis as a reviewer reads it, whose form starts nothing): `resultsFirst` puts the
 *  results over the inputs in the one column of a phone; the two columns are as they are, and so is every page that
 *  does not ask for it. */
export function InputsAndResults({ inputs, children, resultsFirst = false }: { inputs: ReactNode; children: ReactNode; resultsFirst?: boolean }) {
  return (
    <div data-look="inputs-and-results" className="grid gap-8 lg:grid-cols-[320px_minmax(0,1fr)]">
      <div className={resultsFirst ? "order-2 lg:order-none" : undefined}>{inputs}</div>
      {/* each class list whole, so that the stylesheet's scan reads every class name (a name joined to "${" is not read) */}
      <div className={resultsFirst ? "order-1 flex min-w-0 flex-col gap-12 lg:order-none" : "flex min-w-0 flex-col gap-12"}>{children}</div>
    </div>
  );
}
