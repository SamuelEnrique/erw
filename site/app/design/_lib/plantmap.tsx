"use client";
// Chain 985 (session 33013): the plants on the state lines, drawn on a canvas so that twenty thousand marks can arrive year by year on a phone.
import { useEffect, useRef } from "react";
import type { Mark } from "./who";

/** `fresh` is how many years a mark stays in the accent after it opens */
export function PlantMap({ marks, outline, year, tech, fresh, say }: { marks: Mark[]; outline: string; year: number; tech: number; fresh: number; say: string }) {
  const ref = useRef<HTMLCanvasElement>(null);
  useEffect(() => {
    const c = ref.current; if (!c) return;
    const draw = () => {
      const w = c.clientWidth, k = Math.min(2, window.devicePixelRatio || 1), g = c.getContext("2d"); if (!g || !w) return;
      c.width = Math.round(w * k); c.height = Math.round((w * 610 * k) / 975);
      const css = getComputedStyle(c), ink = css.getPropertyValue("--color-ink").trim() || "#2E2D29", red = css.getPropertyValue("--color-accent").trim() || "#8C1515", z = (w * k) / 975, r0 = w < 600 ? 1.5 : 1;
      g.setTransform(z, 0, 0, z, 0, 0); g.strokeStyle = "#CFC7B5"; g.lineWidth = 0.8 * Math.min(2, 975 / w); g.stroke(new Path2D(outline));
      for (const pass of [0, 1]) {
        g.fillStyle = pass ? red : ink; g.globalAlpha = pass ? 0.85 : 0.42;
        for (const m of marks) { if (m[4] > year || (tech >= 0 && m[2] !== tech) || (m[4] > year - fresh) !== !!pass) continue; const r = r0 * (0.55 + Math.sqrt(m[5]) * 0.13); if (r < 1.2) g.fillRect(m[0] - r, m[1] - r, 2 * r, 2 * r); else { g.beginPath(); g.arc(m[0], m[1], r, 0, 6.2832); g.fill(); } }
      }
      g.globalAlpha = 1;
    };
    draw(); const o = new ResizeObserver(draw); o.observe(c); return () => o.disconnect();
  }, [marks, outline, year, tech, fresh]);
  return <canvas ref={ref} role="img" aria-label={say} className="block w-full" style={{ aspectRatio: "975 / 610" }} />;
}
