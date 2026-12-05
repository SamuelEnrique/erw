// Chain 820 (session 12802): ViewTabs drawn to static markup and held to its rules.
// Run from site/:  node --import ./scripts/tsx-register.mjs --test components/look/ViewTabs.test.mjs
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { h, render, tags, attr, noDashes, noMachineLook, sentenceCase } from "./testkit.mjs";

const { ViewTabs, visibleTabs } = await import("./ViewTabs.tsx");
const SRC = fs.readFileSync(new URL("./ViewTabs.tsx", import.meta.url), "utf8");
const tabs = [
  { key: "load", label: "Your load", href: "/cost-of-power" },
  { key: "grids", label: "All grids", href: "/cost-of-power?view=grids" },
];
const draw = (p = {}) => render(h(ViewTabs, { tabs, current: "load", label: "Datacenters views", ...p }));

test("plain text tabs: the current in ink with a cardinal underline, the others grey with none", () => {
  const html = draw();
  const a = tags(html, "a");
  assert.equal(a.length, 2);
  assert.equal(attr(a[0], "aria-current"), "page");
  assert.match(attr(a[0], "class"), /border-accent text-ink/);
  assert.equal(attr(a[1], "aria-current"), undefined);
  assert.match(attr(a[1], "class"), /border-transparent text-muted/);
  // globals.css colors every link cardinal outside the cascade layers: only an important class wins (window 3's pictures)
  assert.match(attr(a[0], "class"), /(^|\s)text-ink!(\s|$)/);
  assert.match(attr(a[1], "class"), /(^|\s)text-muted!(\s|$)/);
  // `.brand-a li a` underlines a link in a list item, outside the layers too: the tabs hold their own line with !
  for (const t of a) assert.match(attr(t, "class"), /(^|\s)no-underline!(\s|$)/);
  assert.equal((html.match(/border-accent/g) ?? []).length, 1);
});

test("no box, no band, no pill; a finger's height", () => {
  const html = draw();
  assert.ok(!/bg-/.test(html), "a fill");
  for (const a of tags(html, "a")) assert.match(attr(a, "class"), /min-h-\[44px\]/);
  noMachineLook(html, "ViewTabs");
});

test("a named navigation, links through the release gate, labels in sentence case", () => {
  const html = draw({ current: "grids" });
  assert.match(html, /^<nav aria-label="Datacenters views"/);
  assert.match(html, /data-site-link="1"/);
  const on = tags(html, "a").filter((a) => attr(a, "aria-current") === "page");
  assert.deepEqual(on.map((a) => attr(a, "href")), ["/cost-of-power?view=grids"]);
  for (const t of tabs) sentenceCase(t.label, t.key);
});

test("tabs without an address are buttons that say which is pressed", () => {
  const html = draw({ tabs: [{ key: "now", label: "Now" }, { key: "mix", label: "Mix" }], current: "mix" });
  const b = tags(html, "button");
  assert.deepEqual(b.map((a) => attr(a, "aria-pressed")), ["false", "true"]);
  // the brand's rule for an unpressed button (a grey edge, ink, a fog hover) outranks a class: the tab not shown wins with !
  assert.match(attr(b[0], "class"), /(^|\s)border-transparent!(\s|$)/);
  assert.match(attr(b[0], "class"), /(^|\s)text-muted!(\s|$)/);
  assert.ok(!/border-transparent!/.test(attr(b[1], "class")), "the tab shown keeps its cardinal rule");
});

test("a held grid is not drawn for a reviewer; a visitor's first HTML draws every tab", () => {
  const grids = ["ercot", "caiso", "pjm", "miso", "nyiso", "isone", "spp"].map((k) => ({ key: k, label: k.toUpperCase(), href: `/grid?grid=${k}` }));
  const held = ["pjm", "miso", "nyiso", "isone"];
  assert.deepEqual(visibleTabs(grids, held, true).map((t) => t.key), ["ercot", "caiso", "spp"]);
  assert.equal(visibleTabs(grids, held, false).length, 7);
  assert.equal(visibleTabs(grids, undefined, true).length, 7);
  const html = render(h(ViewTabs, { tabs: grids, current: "ercot", label: "Grid", reviewerHides: held }));
  // chain 800, session 13000: the server's first HTML is the reviewer's view, the narrowest (components/Reviewer.tsx:
  // useReviewer() is true until /api/reviewer answers "visitor"), so the held grids' tabs are not in it; the visitor's
  // view adds them in the browser. Chain 820 wrote this line against the opposite default.
  assert.equal(tags(html, "a").length, 3, "the server's first HTML is the reviewer's");
});

test("no dash in the markup or the file", () => {
  noDashes(draw(), "markup");
  noDashes(SRC, "ViewTabs.tsx");
  assert.ok(!/#[0-9A-Fa-f]{6}\b/.test(SRC));
});
