// Chain 900, part C: the bounds block on a local build of wip/c900-C, in the internal view, for three cases and two
// widths; nothing pressed. node runs/c900/walk_c.mjs http://localhost:4941 runs/c900/walk_c
import { walk } from "../c860/walklib.mjs";
const base = process.argv[2], out = process.argv[3];
const flat = (s) => String(s).replace(/\s+/g, " ").trim();
process.exit(await walk(base, out, async (h) => {
  for (const [w, q] of [[1440, ""], [1280, ""], [1440, "?grid=ercot&dur=2&strat=dayahead"], [1440, "?grid=caiso&dur=4&strat=foresight"], [390, ""]]) {
    await h.size(w, 900);
    const ms = await h.go(`/cost-of-power/battery${q}`, 4000);
    const m = await h.measure();
    const t = await h.text(`c-${w}${q ? "-" + q.replace(/[?&=]/g, "_") : ""}`);
    const i = t.indexOf("Ancillary income between two bounds");
    h.say(`[${w}] ${q || "default"}: settle ${ms} ms; scroll ${m.pageW} of ${m.vw}; block ${i >= 0 ? "drawn" : "absent"}`);
    if (i >= 0) h.say("  " + flat(t.slice(i, i + 1500)));
    if (i >= 0 && w === 1440 && !q) await h.shotOf("c-block-1440", `document.querySelector("[data-as-bounds]")`);
  }
}));
