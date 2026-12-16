import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';

const SCORE_CHAIN = [0, 0, 8, 16, 32, 64, 96, 128, 160, 192, 224];
const COLOR_BONUS = [0, 0, 3, 6, 12, 24];
function connectionBonus(n) {
  if (n === 4) return 0;
  if (n <= 10) return n - 3;
  return 10;
}
function resolve(fixture) {
  const { width: w, height: h } = fixture;
  const board = fixture.rows.map(row => row.split(''));
  assert.equal(board.length, h);
  assert(board.every(row => row.length === w));
  const steps = [];
  while (true) {
    const seen = new Set();
    const groups = [];
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const color = board[y][x], start = `${x},${y}`;
      if (color === '.' || seen.has(start)) continue;
      const queue = [[x, y]], cells = []; seen.add(start);
      while (queue.length) {
        const [cx,cy] = queue.shift(); cells.push([cx,cy]);
        for (const [nx,ny] of [[cx-1,cy],[cx+1,cy],[cx,cy-1],[cx,cy+1]]) {
          const key = `${nx},${ny}`;
          if (nx>=0 && nx<w && ny>=0 && ny<h && board[ny][nx]===color && !seen.has(key)) {
            seen.add(key); queue.push([nx,ny]);
          }
        }
      }
      if (cells.length >= 4) groups.push({color,cells});
    }
    if (!groups.length) break;
    const colors = {}, count = groups.reduce((sum,g)=>sum + g.cells.length, 0);
    for (const group of groups) {
      colors[group.color] = (colors[group.color] || 0) + group.cells.length;
      for (const [x,y] of group.cells) board[y][x] = '.';
    }
    const chain = steps.length + 1;
    const bonus = (SCORE_CHAIN[chain] ?? 32*(chain-3)) +
      groups.reduce((sum,g)=>sum+connectionBonus(g.cells.length),0) +
      (COLOR_BONUS[Object.keys(colors).length] ?? 0);
    steps.push({chain, colors, removed: count, score: count * 10 * Math.max(1,bonus)});
    if (fixture.mode === 'connectivity-only') break;
    for (let x=0; x<w; x++) {
      const items = board.map(row=>row[x]).filter(v=>v!=='.');
      for (let y=0; y<h; y++) board[y][x] = y < h-items.length ? '.' : items[y-(h-items.length)];
    }
  }
  return {chain_steps:steps,total_removed:steps.reduce((n,s)=>n+s.removed,0),
    remaining:board.flat().filter(c=>c!=='.').length,
    tsu_style_score_candidate:steps.reduce((n,s)=>n+s.score,0)};
}
const directory = process.argv[2] || '.';
const cases = fs.readdirSync(directory).filter(name=>/^(TC-R0[1-6]|TC-R11)\.json$/.test(name)).sort();
assert.equal(cases.length, 7, '7 fixture files must exist');
for (const filename of cases) {
  const fixture = JSON.parse(fs.readFileSync(path.join(directory,filename),'utf8'));
  const actual = resolve(fixture);
  assert.deepEqual(actual,fixture.expected,filename);
  process.stdout.write(`PASS ${fixture.id}: ${actual.total_removed} removed, ${actual.chain_steps.length} chain steps, score candidate ${actual.tsu_style_score_candidate}\n`);
}
process.stdout.write(`PASS ${cases.length}/${cases.length} fixtures (independent test data validation, NOT the game engine)\n`);
