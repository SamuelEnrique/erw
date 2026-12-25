// Energy Research Warehouse (ERW) site, chain 1002 (session 44102): the head and foot of a thesis, the paper's own (components/news/Paper.tsx):
// Thesis Builder stands in the left ear, the thesis's name, state, day and sources in the right one, and the thesis's pages take the
// place of the sections. View only: neither offers the thesis to be taken away.
import Link from "next/link";
import { Colophon, Masthead } from "@/components/news/Paper";

export function ReportHead({ title, draft, place, day, sources }: { title: string; draft?: boolean; place: string; day: string; sources: number | string }) {
  return (
    <Masthead bare left={<p><Link href="/thesis" className="tb">Thesis Builder</Link><span className="pm-far">Investment theses on one energy niche at a time</span></p>}
      right={<p className="of-this"><b>{title}</b><span>{draft ? <b className="is-draft">Draft</b> : null}{place}, {day}</span> <span><a href="#sources">{sources} sources</a></span></p>} />
  );
}
export const ReportFoot = () => (
  <Colophon><p className="pm-fog-head">Sources and methods</p><p>Each small number is a source; <a href="#sources">Sources</a> lists them all, with their addresses. <a href="#full">Full text</a> is the thesis as it was written, whole.</p></Colophon>
);
