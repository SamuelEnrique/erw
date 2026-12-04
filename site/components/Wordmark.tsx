// The ERW's mark in the site header (chain 810, session 12601, 4 December 2026): the three bars and "ERW", the lockup
// of docs/brand/erw-lockup.svg, inline. Samuel's ruling of 30 November 2026: the mark is the three bars from the
// character's chest, with no circle and no square around it. In a 100 by 100 box the bars' left edges are at x = 10,
// their tops at y = 13, 41.5 and 70, each 17 high, their widths 80, 56 and 80, the corner radius 2.72; the word begins a
// quarter of the bars' width after them. The bars are cardinal and the word is ink (docs/brand.md, section 8).
// The word is Source Serif 4 at weight 600, drawn as outlines (docs/brand/mark-2026-12-04/build_mark.py reads them
// from the font file the site bundles), because the header loads no serif. No external assets.
// Until this session the header drew the E in a cardinal square beside "ERW" in Georgia (session 25); that mark is
// retired, its files kept (docs/brand/erw-mark.svg, docs/brand/erw-wordmark.svg).
const BARS = [
  { y: 13, width: 80 },
  { y: 41.5, width: 56 },
  { y: 70, width: 80 },
];
// E, R and W, with the font's own kerning, the baseline at y = 0 and the capital's height 74 (letters.json, "paths")
const LETTERS = [
  "M0 0V-5.23L15.33 -6.9H16.74V0ZM9.26 0Q9.48 -5.68 9.54 -11.37Q9.59 -17.05 9.59 -22.9Q9.59 -28.75 9.59 -34.55V-39.38Q9.59 -45.17 9.59 -50.95Q9.59 -56.74 9.54 -62.53Q9.48 -68.32 9.26 -74H24.3Q24.19 -68.43 24.08 -62.64Q23.97 -56.86 23.97 -51.07Q23.97 -45.29 23.97 -39.38V-35.48Q23.97 -29.31 23.97 -23.33Q23.97 -17.35 24.08 -11.57Q24.19 -5.79 24.3 0ZM16.74 0V-5.87H52.46L48.55 -2.52L51.45 -19.54H59.17L58.39 0ZM16.74 -35V-40.86H41.63V-35ZM39.81 -25.37 38.14 -37.23V-39.37L39.81 -50.6H45.56V-25.37ZM0 -68.77V-74H16.74V-67.1H15.33ZM49.22 -54.53 46.33 -71.44 50.23 -68.1H16.74V-74H56.16L56.94 -54.53Z",
  "M66.75 0V-5.23L82.08 -6.9H84.98L100.31 -5.23V0ZM76.01 0Q76.23 -5.68 76.29 -11.37Q76.34 -17.05 76.34 -22.9Q76.34 -28.75 76.34 -34.55V-39.38Q76.34 -45.17 76.34 -50.95Q76.34 -56.73 76.29 -62.52Q76.23 -68.32 76.01 -74H90.9Q90.79 -68.28 90.68 -62.54Q90.57 -56.8 90.57 -50.93Q90.57 -45.06 90.57 -38.71V-35.33Q90.57 -29.24 90.57 -23.29Q90.57 -17.35 90.68 -11.57Q90.79 -5.79 90.9 0ZM125.43 1.34Q119.35 1.34 116.03 -0.65Q112.71 -2.63 111.78 -7.78L108.43 -23.33Q107.65 -27.53 106.06 -29.87Q104.48 -32.21 101.93 -33.18Q99.39 -34.14 95.37 -34.14H83.64V-39.71H97.13Q102.92 -39.71 106.48 -41.68Q110.03 -43.64 111.64 -46.97Q113.26 -50.3 113.26 -54.35Q113.26 -61.22 109.53 -64.75Q105.79 -68.29 98.02 -68.29H83.49V-74H100.31Q113.27 -74 120.36 -68.98Q127.46 -63.97 127.46 -54.98Q127.46 -50.52 125.02 -46.37Q122.59 -42.23 117.3 -39.46Q112.01 -36.7 103.41 -36.07V-37.07Q108.29 -36.88 111.74 -35.84Q115.19 -34.8 117.49 -32.84Q119.79 -30.87 121.2 -27.88Q122.61 -24.9 123.54 -20.78L127.79 -2.87L121.5 -6.79L135.59 -5.23V0Q133.78 0.44 132.26 0.72Q130.74 1 129.16 1.17Q127.58 1.34 125.43 1.34ZM66.75 -68.77V-74H83.49V-67.1H82.08Z",
  "M160.51 0.52 138.67 -74H153.71L168.88 -16.14H166.98L167.5 -17.89L185.35 -74H192.78L210.63 -15.51H208.77L209.22 -17.26L225.04 -74H231.39L210.3 0.52H202.67L183.97 -57.35H186.05L185.53 -55.71L168.14 0.52ZM132.38 -68.77V-74H164.68V-68.77L150.42 -67.1H147.42ZM173.56 -68.77V-74H205.31V-68.77L191.64 -67.1H187.53ZM214.12 -68.77V-74H238.6V-68.77L227.71 -67.1H225.15Z",
];
// the lockup without its clear space: from the bars' left edge to the word's right edge, 2 units over and under the
// bars (the R and the W dip 1.34 units under the baseline)
const VIEW = { x: 8, y: 11, width: 342.6, height: 78 };

export function Wordmark({ height = 24 }: { height?: number }) {
  return (
    <svg viewBox={`${VIEW.x} ${VIEW.y} ${VIEW.width} ${VIEW.height}`} height={height} width={(height * VIEW.width) / VIEW.height} role="img" aria-label="ERW" className="block" data-mark="bars">
      {BARS.map((b) => (
        <rect key={b.y} x="10" y={b.y} width={b.width} height="17" rx="2.72" fill="#8C1515" />
      ))}
      <g transform="translate(110 87)" fill="#2E2D29">
        {LETTERS.map((d) => (
          <path key={d.slice(0, 12)} d={d} />
        ))}
      </g>
    </svg>
  );
}
