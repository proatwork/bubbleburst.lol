/**
 * Beeswarm layout for the basket chart: one circle per indicator on a 0–100 axis, sized by weight,
 * stacked upward from the axis so no two overlap. Pure and deterministic, so the chart is drawn at build time.
 */

export interface SwarmInput {
  id: string;
  score: number;
  weight: number;
}

export interface SwarmDot<T extends SwarmInput> {
  item: T;
  x: number;
  /** Centre height; negative, since dots stack upward from the axis at y = 0. */
  y: number;
  r: number;
}

export interface SwarmLayout<T extends SwarmInput> {
  dots: SwarmDot<T>[];
  /** Left and right ends of the axis. */
  left: number;
  right: number;
  /** The highest point any dot reaches (negative). */
  top: number;
  /** Maps a 0–100 score to an x position. */
  x: (score: number) => number;
}

/**
 * Lays the dots out for a chart `width` pixels wide. `scale` shrinks the dots for narrow charts.
 * Heavier indicators are placed first, so they sit nearest the axis.
 */
export function layoutSwarm<T extends SwarmInput>(items: readonly T[], width: number, scale = 1): SwarmLayout<T> {
  const left = 14 + 18 * scale;
  const right = width - 14 - 27 * scale;
  const x = (score: number) => left + ((right - left) * Math.min(100, Math.max(0, score))) / 100;
  const gap = 3 * scale;

  const dots: SwarmDot<T>[] = [];
  const ordered = [...items].sort((a, b) => b.weight - a.weight || a.score - b.score || a.id.localeCompare(b.id));
  for (const item of ordered) {
    const r = (9 + item.weight * 9) * scale;
    const cx = x(item.score);
    let cy = -r - 3;
    for (let guard = 0; guard < 200; guard++) {
      const hit = dots.find((d) => Math.hypot(d.x - cx, d.y - cy) < d.r + r + gap - 0.01);
      if (!hit) break;
      cy = hit.y - Math.sqrt(Math.max(0, (hit.r + r + gap) ** 2 - (hit.x - cx) ** 2)) - 0.5;
    }
    dots.push({ item, x: cx, y: cy, r });
  }
  const top = dots.length ? Math.min(...dots.map((d) => d.y - d.r)) : 0;
  return { dots, left, right, top, x };
}
