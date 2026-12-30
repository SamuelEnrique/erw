// Energy Research Warehouse (ERW) site, chain 1002 (session 44102): the head and foot of a thesis, the paper's own (components/news/Paper.tsx):
// Thesis Builder stands in the left ear, the thesis's name, state, day and sources in the right one, and the thesis's pages take the
// place of the sections. View only: neither offers the thesis to be taken away.
import Link from "next/link";
import { Colophon, Masthead } from "@/components/news/Paper";

export function ReportHead({ title, draft, place, day, sources }: { title: string; draft?: boolean; place: string; day: string; sources: number | string }) {
  return (
    <Masthead bare left={<p><Link href="/thesis?look=paper" className="tb">Thesis Builder</Link><span className="pm-far">One energy niche at a time</span></p>}
      right={<p className="of-this"><b>{title}</b><span>{draft ? <b className="is-draft">Draft</b> : null}{place}, {day}</span> <span><a href="#sources">{sources} sources</a></span></p>} />
  );
}
export const ReportFoot = () => (
  <Colophon><p>Small numbers lead to their sources, and † marks our own sums. <a href="#sources">All the sources</a>, with their addresses. <a href="#full">The full text</a>, as it was first written.</p></Colophon>
);
