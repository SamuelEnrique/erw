// Chain 1010, AIE-15: the Ask page's sentence on the one set Ask had not seen, written from the counts file.
//   node --import ./scripts/alias-register.mjs scripts/test-c1010-aie15.mjs      (from site/)
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { askMeasuredWords, askMeasuredWhy } from "../lib/askmeasured.ts";

const here = path.dirname(fileURLToPath(import.meta.url));
const h = JSON.parse(fs.readFileSync(path.join(here, "..", "data", "ask_heldout.json"), "utf8"));

// the sentence of the owner's list, word for word, from the file's counts
assert.equal(askMeasuredWords(h), "On 14 November 2026 Ask answered 24 questions it had not seen, 23 of them right. Its rules have changed since.");

// the counts are read, not typed: other counts give other words
assert.equal(askMeasuredWords({ ...h, day: "2027-01-05", answered: 30, right: 29 }),
  "On 5 January 2027 Ask answered 30 questions it had not seen, 29 of them right. Its rules have changed since.");

// the hover adds what the sentence leaves out: the set's size, the error, the ones never asked
const why = askMeasuredWhy(h);
assert.ok(why.includes("35 questions were written after the last mends and never asked before."), why);
assert.ok(why.includes("25 were asked before the API key reached its limit: 24 came back with an answer, 23 right and 1 wrong, and 1 ended in an error."), why);
assert.ok(why.includes("10 were never asked."), why);
assert.ok(why.includes("not a measure of Ask as it stands"), why);
assert.ok(!why.includes(String.fromCharCode(0x2014)));

console.log("ok: test-c1010-aie15");
