import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

/** 01-A: 盤面の研究用独立解法。02の完成ゲームに対するテストではない。 */
const table = JSON.parse(fs.readFileSync(path.join(process.argv[2] ?? '.', 'edge-fixtures.json'), 'utf8'));
assert.equal(table.schema, 'research-edge-fixtures-v1');
const blank = () => '......';
const power = [0, 0, 8, 16, 32, 64, 96, 128, 160, 192, 224];
const colorBonus = [0, 0, 3, 6, 12, 24, 48];
const groupBonus = n => (n <= 4 ? 0 : n >= 11 ? 10 : n - 3);

function solve(test) {
  const height = 12, width = 6;
  assert(test.bottom_up.length <= height);
  assert(test.bottom_up.every(row => row.length === width));
  const board = Array.from({length: height - test.bottom_up.length}, () => [...blank()]);
  board.push(...test.bottom_up.toReversed().map(row => [...row]));
  const chain_steps = [];
  for (let step = 1; step <= 12; step++) {
    const seen = new Set();
    const groups = [];
    for (let y = 0; y < height; y++) for (let x = 0; x < width; x++) {
      if (board[y][x] === '.' || seen.has(y * width + x)) continue;
      const color = board[y][x], queue = [[x, y]], group = [];
      seen.add(y * width + x);
      for (let head = 0; head < queue.length; head++) {
        const [cx, cy] = queue[head]; group.push([cx, cy]);
        for (const [dx, dy] of [[1,0],[-1,0],[0,1],[0,-1]]) {
          const nx = cx + dx, ny = cy + dy, id = ny * width + nx;
          if (nx < 0 || nx >= width || ny < 0 || ny >= height || seen.has(id) || board[ny][nx] !== color) continue;
          seen.add(id); queue.push([nx, ny]);
        }
      }
      if (group.length >= 4) groups.push({color, group});
    }
    if (!groups.length) break;
    const colors = {}, removed = groups.reduce((n, g) => n + g.group.length, 0);
    for (const {color, group} of groups) {
      colors[color] = (colors[color] || 0) + group.length;
      for (const [x,y] of group) board[y][x] = '.';
    }
    const multiplier = Math.max(1, (power[step] ?? 32 * (step - 3))
      + (colorBonus[Object.keys(colors).length] ?? 0)
      + groups.reduce((n, g) => n + groupBonus(g.group.length), 0));
    chain_steps.push({chain: step, colors, removed, score: 10 * removed * multiplier});
    for (let x = 0; x < width; x++) {
      const nonEmpty = board.map(row => row[x]).filter(c => c !== '.');
      for (let y = 0; y < height; y++) board[y][x] = y < height - nonEmpty.length ? '.' : nonEmpty[y - height + nonEmpty.length];
    }
  }
  return {
    chain_steps,
    total_removed: chain_steps.reduce((sum, step) => sum + step.removed, 0),
    remaining: board.flat().filter(c => c !== '.').length,
    tsu_style_score_candidate: chain_steps.reduce((sum, step) => sum + step.score, 0),
    bottom_after: board.slice(-test.expected.bottom_after.length).reverse().map(row => row.join('')),
  };
}
assert.equal(table.cases.length, 7, 'edge-case inventory changed');
for (const test of table.cases) {
  assert.deepEqual(solve(test), test.expected, test.id);
  console.log('PASS ' + test.id + ': ' + test.description);
}
console.log('PASS ' + table.cases.length + '/' + table.cases.length + ' additional 01-A research fixtures; game-engine tests: 0');
