"use client";
// Chain 985 (session 33049): the sun and the wind of the lower 48 on one grid of cells, drawn on a canvas; the page says which cells are lit.
import { useEffect, useRef } from "react";
export type Ground = { west: number; north: number; cell: number; cols: number; rows: number; sun: (number | null)[]; wind: (number | null)[]; notice: string };
export type Layer = "sun" | "wind";
export const UNIT: Record<Layer, string> = { sun: "kWh a square meter a day", wind: "meters a second" };
export const latOf = (g: Ground, i: number) => g.north - (Math.floor(i / g.cols) + 0.5) * g.cell;
export const lonOf = (g: Ground, k: number) => g.west + (k + 0.5) * g.cell;
/** A degree of longitude is narrower than one of latitude: 0.788 of it at 38 degrees north, the middle of the map. */
const NARROW = 0.788, TOWN: [string, number, number][] = [["Seattle", 47.6, -122.3], ["Denver", 39.7, -105.0], ["Phoenix", 33.4, -112.1], ["Dallas", 32.8, -96.8], ["Chicago", 41.9, -87.6], ["Atlanta", 33.7, -84.4], ["New York", 40.7, -74.0]];
export function Lit({ g, color, say, line }: { g: Ground; color: (i: number) => string | null; say: string; line?: { row: number; col: number } }) {
  const ref = useRef<HTMLCanvasElement>(null);
  useEffect(() => {
    const c = ref.current, x = c?.getContext("2d"); if (!c || !x) return;
    const w = c.width / g.cols, h = c.height / g.rows; x.clearRect(0, 0, c.width, c.height);
    g.sun.forEach((v, i) => { const q = v === null ? null : color(i); if (q) { x.fillStyle = q; x.fillRect(Math.floor((i % g.cols) * w), Math.floor(Math.floor(i / g.cols) * h), Math.ceil(w), Math.ceil(h)); } });
    if (line) { x.fillStyle = "#1A1917"; x.fillRect(0, (line.row + 0.5) * h - 1.5, c.width, 3); x.beginPath(); x.arc((line.col + 0.5) * w, (line.row + 0.5) * h, 13, 0, 7); x.fillStyle = "#8C1515"; x.fill(); x.lineWidth = 4; x.strokeStyle = "#FFFFFF"; x.stroke(); }
  });
  return (
    <div className="relative w-full" style={{ aspectRatio: `${g.cols * NARROW} / ${g.rows}` }}><canvas ref={ref} width={1168} height={Math.round((1168 * g.rows) / (g.cols * NARROW))} role="img" aria-label={say} className="absolute inset-0 h-full w-full" />
      {TOWN.map(([n, a, o]) => <span key={n} aria-hidden="true" className="absolute hidden text-xs font-semibold sm:block" style={{ left: `${(100 * (o - g.west)) / (g.cols * g.cell)}%`, top: `${(100 * (g.north - a)) / (g.rows * g.cell)}%`, transform: "translate(-50%, -50%)", textShadow: "0 0 3px #FFFFFF, 0 0 3px #FFFFFF, 0 0 3px #FFFFFF, 0 0 3px #FFFFFF" }}>{n}</span>)}</div>
  );
}
