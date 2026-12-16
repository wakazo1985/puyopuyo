import { test } from 'node:test';
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { readFile, readdir } from 'node:fs/promises';
import { resolve, join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import { CONTRACTS } from '../../src/app/contracts.mjs';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '../..');
const runBuild = () => JSON.parse(execFileSync('node', ['scripts/build.mjs'], { cwd: root, encoding: 'utf8' }));
const hash = (buffer) => createHash('sha256').update(buffer).digest('hex');

test('single contract per runtime responsibility, no game logic shipped', () => {
  assert.deepEqual(Object.keys(CONTRACTS).sort(), [
    'assets', 'audio', 'board', 'clock', 'gamepad', 'input', 'renderer', 'screens', 'storage',
  ]);
  for (const [name, value] of Object.entries(CONTRACTS)) {
    assert.equal(value.owner, name);
    assert.ok(value.phase.startsWith('02-'));
    assert.ok(value.operations.length > 0);
  }
});

test('fixed originals, full notices and only approved static dist files', async () => {
  const built = runBuild();
  assert.equal(built.built, 95);
  assert.equal(built.staged, 95);
  assert.equal(built.inputs, 22);
  const meta = JSON.parse(await readFile(join(root, 'dist/build-provenance.json'), 'utf8'));
  assert.equal(meta.inputs.length, 22);
  assert.equal(Object.keys(meta.outputs).length, 94);
  for (const [path, digest] of Object.entries(meta.outputs)) {
    assert.equal(hash(await readFile(join(root, 'dist', path))), digest, path);
    assert.equal(hash(await readFile(join(root, 'stage/puyopuyo', path))), digest, 'stage/' + path);
  }
  const listed = await readdir(join(root, 'dist'));
  assert.ok(!listed.includes('docs'));
  const notes = await readFile(join(root, 'dist/THIRD_PARTY_NOTICES.md'), 'utf8');
  assert.ok(notes.includes('Howler.js 2.2.4'));
  assert.ok(notes.includes('idb-keyval 6.3.0'));
  assert.ok((await readFile(join(root, 'dist/licenses/howler-LICENSE.md'), 'utf8')).includes('MIT'));
  assert.ok((await readFile(join(root, 'dist/licenses/idb-keyval-LICENCE'), 'utf8')).includes('Apache'));
  assert.ok((await readFile(join(root, 'dist/licenses/Apache-2.0.txt'), 'utf8')).includes('TERMS AND CONDITIONS'));
});

test('clean build is reproducible and emitted modules parse', async () => {
  const first = runBuild();
  const second = runBuild();
  assert.deepEqual(first.outputSha256, second.outputSha256);
  for (const path of ['app/main.mjs', 'app/contracts.mjs', 'app/vendor/index.js', 'app/vendor/howler.core.min.js']) {
    execFileSync('node', ['--check', join(root, 'dist', path)], { cwd: root });
  }
  const idb = await import('../../dist/app/vendor/index.js');
  assert.equal(typeof idb.createStore, 'function');
  assert.equal(typeof idb.setMany, 'function');
});
