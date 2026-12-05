// Energy Research Warehouse (ERW) site, chain 800, session 13062 (the laptop's audit of main, 5 December 2026, rows LA29
// and LA48; Samuel's ruling of 4 December 2026, "batteries are out": no battery or storage file, page, name or figure
// reaches a reviewer, and a grid's own totals that include batteries, such as a fuel mix, stay whole). Pure, no imports:
// the route handlers and the node tests read it as it is.
//
// Two files a reviewer's browser fetches carried batteries: a balancing authority's facts (/grid/authority/<code>, the
// Grid tool's panel: owns.capacity_mw.storage, burns.generation_mwh.storage and share_pct.storage, the storage plants
// among the largest, the storage projects coming and going) and the Network view's stories (/grid/story/<event>:
// batteries by the hour, missing.batteries_reported, the storage table's name among the sources). The reviewer's form
// of each is the file read through this function; the internal view's form, at /internal/full/<the same path>
// (lib/fullpaths.ts), is the file whole. The totals (owns.total_mw, burns.net_generation_mwh) are left as they are.

// Chain 800, session 13123 (the laptop's audit row LA87): "BESS", a battery energy storage system, as a word of a name
// ("Joppa BESS LLC", a plant's operator in glhb.json; "Roadrunner Solar and BESS", a solar plant's name in walc.json),
// between characters that are not letters, so that a name such as Bessemer is left as it is.
const WORDS = /batter|storage|(?:^|[^a-z])bess(?:[^a-z]|$)/i;

const named = (v: unknown): boolean => typeof v === "string" && WORDS.test(v);

/** The value without a key that names a battery or storage, without an item of a list that is such a name (a table's),
 *  and without an item that is a thing whose own words name one (a plant or a project whose technology is storage). */
export function withoutStorage(x: unknown): unknown {
  if (Array.isArray(x)) {
    return x.filter((v) => !named(v) && !(v && typeof v === "object" && !Array.isArray(v) && Object.values(v).some(named))).map(withoutStorage);
  }
  if (x && typeof x === "object") {
    return Object.fromEntries(Object.entries(x).filter(([k]) => !WORDS.test(k)).map(([k, v]) => [k, withoutStorage(v)]));
  }
  return x;
}

/** A JSON file's bytes read through withoutStorage, as the text a route answers with. */
export function withoutStorageText(body: Uint8Array): string {
  return JSON.stringify(withoutStorage(JSON.parse(new TextDecoder().decode(body))));
}
