// Chain 820, session 15005 (the laptop's row FW4): irrRates and irrWhy by hand. Run from site/:
//   node --import ./scripts/alias-register.mjs scripts/c820-irr-check.mjs
import { irr, irrRates, irrWhy } from "../lib/battery/finance.ts";

let bad = 0;
const ok = (c, w) => { console.log(`${c ? "ok  " : "FAIL"} ${w}`); if (!c) bad++; };
// -100 + 230 / (1 + r) - 132 / (1 + r)^2 = 0 at r = 10 and 20 percent
const two = irrRates([-100, 230, -132]);
ok(two.length === 2 && Math.abs(two[0] - 10) < 1e-6 && Math.abs(two[1] - 20) < 1e-6, `two rates: ${two.map((v) => v.toFixed(6)).join(", ")}`);
ok(irrWhy([-100, 230, -132]).kind === "several", "several");
// one rate: -100 then 110 gives 10 percent, as the bisection does
const one = irrRates([-100, 110]);
ok(one.length === 1 && Math.abs(one[0] - 10) < 1e-6 && Math.abs(one[0] - irr([-100, 110])) < 1e-6, `one rate: ${one[0]}`);
ok(irrWhy([-100, 110]).kind === "one", "one");
// no positive year: none
ok(irrWhy([-100, -10, -10]).kind === "none", "none");
// no equity paid in
ok(irrWhy([0, 10, -5]).kind === "noequity" && irrWhy([5, 10]).kind === "noequity", "no equity");
console.log(bad ? `${bad} FAILED` : "all passed");
process.exit(bad ? 1 : 0);
