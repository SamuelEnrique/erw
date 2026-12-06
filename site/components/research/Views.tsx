"use client";
// session 14000 (look B, the mockup "Research"): the page's two views, Today and Library, as the mockup's tabs beside
// the title. Both views are drawn on the server and sent whole: the tabs only choose which one is in sight, so every
// card, download and link of the library stays in the page's markup, one click away. The view is read from the
// address: ?view=library, a library filter (?grid=, ?topic=), or a hash that names a part of the library (the page
// index's "#library", a card's "#card-<id>") opens the Library; anything else opens Today. Without a script both
// views show, one under the other, as the page stood before.
import { useEffect, useState, useSyncExternalStore, type ReactNode } from "react";
import { ViewTabs } from "@/components/look";

export type ResearchView = "today" | "library";
const EVENT = "erw-research-view";

/** The view the address names (the server's first paint is Today). */
export function viewOf(search: string, hash: string, inLibrary: (id: string) => boolean): ResearchView {
  const q = new URLSearchParams(search);
  if (q.get("view") === "library" || q.get("grid") || q.get("topic")) return "library";
  const id = decodeURIComponent(hash.replace(/^#/, ""));
  return id && inLibrary(id) ? "library" : "today";
}

const inLibrary = (id: string) => {
  const el = document.getElementById(id);
  return Boolean(el && el.closest('[data-research-view="library"]'));
};
const read = (): ResearchView => viewOf(window.location.search, window.location.hash, inLibrary);
const subscribe = (cb: () => void) => {
  window.addEventListener("popstate", cb);
  window.addEventListener("hashchange", cb);
  window.addEventListener(EVENT, cb);
  return () => { window.removeEventListener("popstate", cb); window.removeEventListener("hashchange", cb); window.removeEventListener(EVENT, cb); };
};

function useView(): ResearchView {
  return useSyncExternalStore(subscribe, read, () => "today");
}

/** Open a view: the address keeps it (the back button holds), and the page goes to its top. `params`, for the
 *  Library, are its filters (grid, topic), written as the library writes them. */
export function openView(v: ResearchView, params: Record<string, string> = {}) {
  const u = new URL(window.location.href);
  u.hash = "";
  for (const k of ["view", "grid", "topic"]) u.searchParams.delete(k);
  if (v === "library") {
    u.searchParams.set("view", "library");
    for (const [k, val] of Object.entries(params)) if (val) u.searchParams.set(k, val);
  }
  window.history.pushState(null, "", u.toString());
  window.dispatchEvent(new Event(EVENT));
  window.scrollTo({ top: 0 });
}

/** The tabs, beside the title (in ToolHeader's `under`; daily.css sets the header's row). */
export function ResearchTabs() {
  const view = useView();
  return (
    <div className="research-tabs" data-research-tabs={view}>
      <ViewTabs label="Views" current={view} onSelect={(k) => openView(k as ResearchView)}
        tabs={[{ key: "today", label: "Today" }, { key: "library", label: "Library" }]} />
    </div>
  );
}

/** The two views; the one not chosen is hidden. A hash into the shown view is scrolled to once it is in sight. */
export function ResearchPanels({ today, library }: { today: ReactNode; library: ReactNode }) {
  const view = useView();
  const [ready, setReady] = useState(false);
  useEffect(() => { setReady(true); }, []);
  useEffect(() => {
    const id = decodeURIComponent(window.location.hash.replace(/^#/, ""));
    if (!id) return;
    const el = document.getElementById(id);
    if (el) requestAnimationFrame(() => el.scrollIntoView({ block: "start" }));
  }, [view]);
  // with no Today (no daily part for this reader) the library is the page, always in sight
  if (today === null || today === undefined) return <div data-research-view="library">{library}</div>;
  // before the script runs both views are in sight (the page as it stood); after, only the chosen one
  return (
    <>
      <div data-research-view="today" hidden={ready && view !== "today"}>{today}</div>
      <div data-research-view="library" hidden={ready && view !== "library"}>{library}</div>
    </>
  );
}

export type FindChoice = { id: string; label: string };

/** The mockup's "Find a finding": a topic and a grid, then the Library filtered by them (the library's own filters,
 *  ?topic= and ?grid=, so the filtered view keeps its address). The choices are the library's own. */
export function FindPanel({ topics, grids }: { topics: FindChoice[]; grids: FindChoice[] }) {
  const [topic, setTopic] = useState("");
  const [grid, setGrid] = useState("");
  return (
    <form className="research-find" data-research-find="1" onSubmit={(e) => { e.preventDefault(); openView("library", { topic, grid }); }}>
      <h2 className="research-find-title">Find a finding</h2>
      <label>Topic
        <select value={topic} onChange={(e) => setTopic(e.target.value)} data-research-find-topic="1">
          <option value="">All topics</option>
          {topics.map((t) => <option key={t.id} value={t.id}>{t.label}</option>)}
        </select>
      </label>
      <label>Grid
        <select value={grid} onChange={(e) => setGrid(e.target.value)} data-research-find-grid="1">
          <option value="">All grids</option>
          {grids.map((g) => <option key={g.id} value={g.id}>{g.label}</option>)}
        </select>
      </label>
      <button type="submit" className="research-find-show">Show</button>
    </form>
  );
}
