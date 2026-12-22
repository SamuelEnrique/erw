// Chain 970: blocks that have stopped. Every date said beside a word of currency, on every page: node stale_scan.mjs <base> <out.json> <days>. Reads only.
import fs from "node:fs"; import path from "node:path"; import { pathToFileURL } from "node:url";
const [base, out, days = "10"] = process.argv.slice(2); const site = "C:/Users/Shared/Documents/erw/site";
const j = JSON.parse(fs.readFileSync("runs/c970/pagelist.json", "utf8")); const pages = [...new Set([...j.pages, ...j.internal])];
const { unlockPost } = await import(pathToFileURL(path.join(site, "scripts", "browser.mjs")).href);
const tok = process.env.INTERNAL_TOKEN || (fs.readFileSync(site + "/.env.local", "utf8").match(/^INTERNAL[A-Z_]*=["']?([^"'\r\n]+)/m) ?? [])[1];
const u = await unlockPost(base, tok); const cookie = (u.headers.getSetCookie?.() ?? []).map((c) => c.split(";")[0]).join("; "); if (!cookie) { console.error("no internal cookie"); process.exit(2); }
const M = "January|February|March|April|May|June|July|August|September|October|November|December", m3 = M.split("|").map((x) => x.slice(0, 3));
const D = `(?:(\\d{1,2}) (${M}|${m3.join("|")})\\.? (20\\d\\d)|(${M}|${m3.join("|")})\\.? (\\d{1,2}), (20\\d\\d)|(20\\d\\d)-(\\d\\d)-(\\d\\d))`;
const RE = new RegExp(`(latest|newest|updated|as of|today|yesterday|last (?:day|hour|read|update|run)|now|through|rows to|data to|current|this week|live)[^.]{0,40}?${D}`, "gi");
const now = Date.now(), res = []; let i = 0;
await Promise.all(Array.from({ length: 5 }, async () => { while (i < pages.length) { const p = pages[i++]; try {
  const r = await fetch(base + p, { headers: { cookie }, signal: AbortSignal.timeout(60000) }); const h = await r.text();
  const t = h.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>|<template[\s\S]*?<\/template>/g, " ").replace(/<!-- -->/g, "").replace(/<[^>]+>/g, " ").replace(/&#x27;/g, "'").replace(/&amp;/g, "&").replace(/\s+/g, " ");
  const f = []; for (const m of t.matchAll(RE)) { const g = m.slice(2); const mo = (x) => m3.findIndex((k) => x.toLowerCase().startsWith(k.toLowerCase()));
    const d = g[0] ? Date.UTC(+g[2], mo(g[1]), +g[0]) : g[3] ? Date.UTC(+g[5], mo(g[3]), +g[4]) : Date.UTC(+g[6], +g[7] - 1, +g[8]);
    f.push({ age: Math.round((now - d) / 864e5), text: t.slice(Math.max(0, m.index - 50), m.index + m[0].length + 50).trim() }); }
  res.push({ page: p, status: r.status, dates: f.length, newest: f.length ? Math.min(...f.map((x) => x.age)) : null, old: f.filter((x) => x.age > +days) });
} catch (e) { res.push({ page: p, status: 0, dates: 0, newest: null, old: [{ age: -1, text: String(e) }] }); } } }));
fs.writeFileSync(out, JSON.stringify(res, null, 1)); const c = {}; for (const r of res) for (const o of r.old) { const k = o.text.replace(/\d+/g, "#"); (c[k] ??= { n: 0, age: o.age, page: r.page, text: o.text }).n++; }
console.log(res.length, "pages;", res.filter((r) => r.status !== 200).length, "not 200;", Object.keys(c).length, "different old lines");
for (const o of Object.values(c).sort((a, b) => a.age - b.age)) console.log(`${o.age} d  x${o.n}  ${o.page}  | ${o.text}`);
