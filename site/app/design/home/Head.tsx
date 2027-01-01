// Chain 1017 (session 49600): the head and the foot of the home page preview and of a card's page. Samuel's words: the ERW's mark in the
// dark ink and today's date in Pacific time at the top left, six tabs, Ask at the right; About and Data in the foot. On these pages only.
import { Wordmark } from "@/components/Wordmark";
import { todayPacific } from "@/lib/dailyrules";
import { Edition } from "../front/Edition";

/** The six tabs of the roadmap's menu (section 6b), each at its section's first page. */
const TABS: [string, string][] = [["Prices", "/board"], ["Grid", "/grid"], ["Build", "/map"], ["Tools", "/cost-of-power/battery"], ["News", "/research"], ["Learn", "/tour"]];

/** home: where the mark leads from a page that is not the front page. */
export function Head({ home }: { home?: string }) {
  return (
    <header className="hp-head" data-home-head="1">
      <Edition day={todayPacific()} home={home} />
      <nav aria-label="Sections"><ul>{TABS.map(([name, href]) => <li key={name}><a href={href}>{name}</a></li>)}</ul></nav>
      <a href="/ask" className="hp-ask"><span>Ask</span></a>
    </header>
  );
}

export function Foot() {
  return (
    <footer className="hp-foot" data-home-foot="1">
      <p className="hp-name"><Wordmark height={18} /><span>Energy Research Warehouse</span></p>
      <nav aria-label="About the warehouse"><a href="/about">About</a><a href="/data">Data</a></nav>
    </footer>
  );
}
