import { test } from 'node:test';
import assert from 'node:assert/strict';
import { layoutSwarm } from './swarm.ts';

const items = [
  { id: 'a', score: 100, weight: 1 },
  { id: 'b', score: 100, weight: 0.75 },
  { id: 'c', score: 100, weight: 0.5 },
  { id: 'd', score: 98, weight: 1.5 },
  { id: 'e', score: 0, weight: 0.75 },
  { id: 'f', score: 50, weight: 1 },
];

test('swarm dots never overlap and sit above the axis', () => {
  for (const [width, scale] of [[720, 0.72], [360, 0.62]] as const) {
    const { dots } = layoutSwarm(items, width, scale);
    assert.equal(dots.length, items.length);
    for (const d of dots) assert.ok(d.y + d.r <= 0, `${d.item.id} crosses the axis`);
    for (let i = 0; i < dots.length; i++) {
      for (let j = i + 1; j < dots.length; j++) {
        const [p, q] = [dots[i], dots[j]];
        assert.ok(Math.hypot(p.x - q.x, p.y - q.y) >= p.r + q.r - 0.01, `${p.item.id} overlaps ${q.item.id} at ${width}px`);
      }
    }
  }
});

test('swarm x follows the score and dots grow with weight', () => {
  const layout = layoutSwarm(items, 720);
  const byId = new Map(layout.dots.map((d) => [d.item.id, d]));
  assert.equal(byId.get('e')!.x, layout.left);
  assert.equal(byId.get('a')!.x, layout.right);
  assert.ok(byId.get('d')!.r > byId.get('a')!.r && byId.get('a')!.r > byId.get('c')!.r);
  assert.ok(layout.top < 0);
});
