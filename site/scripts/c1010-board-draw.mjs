// Energy Research Warehouse (ERW) site, chain 1010 (Part 2, the price board: PRI-15 and TAX-16), lane "gen": the board's
// view drawn to HTML by the site's own code on the committed board file, cut to its first group and the groups named,
// and the board's decisions as the page draws them at its foot, without a build. Not a test itself: it writes what it
// drew to a file for tests/test_c1010_pri15.py. A part that waits (the view reads the address) is waited for.
//   node --import ./scripts/events-page-register.mjs scripts/c1010-board-draw.mjs <out.json> <group id> [group id ...]
// out: { "board": "<html>", "decisions": "<html>" }. No network: a request is answered with no rows.
import fs from "node:fs";
import { register } from "node:module";
import { createElement as h } from "react";

register(`data:text/javascript,${encodeURIComponent(`
const NAV = "export function notFound() { throw new Error('notFound'); } export function redirect(u) { throw new Error('redirect ' + u); } export const usePathname = () => '/board'; export const useRouter = () => ({ push() {}, replace() {}, refresh() {} }); export const useSearchParams = () => new URLSearchParams('');";
export async function resolve(s, c, next) { return s === "next/navigation" ? { url: "erw-nav-stub:navigation", shortCircuit: true } : next(s, c); }
export async function load(u, c, next) { return u === "erw-nav-stub:navigation" ? { format: "module", source: NAV, shortCircuit: true } : next(u, c); }
`)}`);

const [outPath, ...groups] = process.argv.slice(2);
if (!outPath || !groups.length) { console.error("usage: c1010-board-draw.mjs <out.json> <group id> [group id ...]"); process.exitCode = 2; }
else {
  process.env.SUPABASE_URL = "http://localhost:9/";
  process.env.SUPABASE_ANON_KEY = "stand-in";
  globalThis.fetch = async () => new Response("[]", { status: 200, headers: { "content-type": "application/json" } });
  const { prerenderToNodeStream } = await import("react-dom/static");
  const draw = async (el) => {
    const { prelude } = await prerenderToNodeStream(el);
    const parts = [];
    for await (const c of prelude) parts.push(Buffer.from(c));
    return Buffer.concat(parts).toString("utf-8").replace(/<script[\s\S]*?<\/script>/g, "").replace(/<!-- -->/g, "");
  };
  const file = JSON.parse(fs.readFileSync(new URL("../data/board.json", import.meta.url), "utf8"));
  const keep = [file.groups[0].id, ...groups];
  const small = { ...file, groups: file.groups.filter((g) => keep.includes(g.id)), rows: file.rows.filter((r) => keep.includes(r.group)) };
  const { BoardView } = await import("../components/board/BoardView.tsx");
  const { DecisionsBlock } = await import("../components/tool/DecisionsBlock.tsx");
  const { BOARD_DECISIONS } = await import("../lib/decisions.ts");
  const out = {};
  out.board = await draw(h(BoardView, { file: small }));
  out.decisions = await draw(h(DecisionsBlock, { id: "decisions", title: "The decisions on the page", items: BOARD_DECISIONS }));
  fs.writeFileSync(outPath, JSON.stringify(out));
}
