// Chain 1001: what the front page's film does in its ten seconds: the map plays for four, then the page is read down to its foot. For
// docs/state/c985/tools/record10.mjs --steps. Scrolling is eased, so no frame jumps.
const ease = (t) => (t < 0.5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2);
let stops = null;
export async function step(h, i) {
  if (i === 0) stops = await h.evaluate(`(() => { const y = (s) => Math.max(0, document.querySelector(s).getBoundingClientRect().top + scrollY - 12); return [0, y('.f-fog'), y('.f-two'), y('.f-index'), document.documentElement.scrollHeight - innerHeight]; })()`);
  if (i === 30) await h.evaluate("document.querySelector('.f-lead-top button').click()");   // the average stands for a second, then the week plays
  // [from picture, to picture]: a move from one stop to the next; between moves the page stands
  const moves = [[120, 145], [175, 200], [230, 252], [272, 290]];
  const m = moves.findIndex(([a, b]) => i >= a && i <= b);
  if (m < 0) return;
  const [a, b] = moves[m], y = stops[m] + (stops[m + 1] - stops[m]) * ease((i - a) / (b - a));
  await h.evaluate(`window.scrollTo({ top: ${Math.round(y)}, behavior: 'instant' })`);
}
