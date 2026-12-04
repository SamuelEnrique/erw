// Chain 820 (session 12802): ViewTabs drawn to static markup and held to its rules.
// Run from site/:  node --import ./scripts/tsx-register.mjs --test components/look/ViewTabs.test.mjs
import { test } from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { h, render, tags, attr, noDashes, noMachineLook, sentenceCase } from "./testkit.mjs";

const { ViewTabs } = await import("./ViewTabs.tsx");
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
});

test("no dash in the markup or the file", () => {
  noDashes(draw(), "markup");
  noDashes(SRC, "ViewTabs.tsx");
  assert.ok(!/#[0-9A-Fa-f]{6}\b/.test(SRC));
});
