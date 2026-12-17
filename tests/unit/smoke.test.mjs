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
  assert.equal(built.built, 106);
  assert.equal(built.staged, 106);
  assert.equal(built.inputs, 32);
  const meta = JSON.parse(await readFile(join(root, 'dist/build-provenance.json'), 'utf8'));
  assert.equal(meta.inputs.length, 32);
  assert.equal(Object.keys(meta.outputs).length, 105);
  // 02-J: all ten fixed controller originals and the seven permitted runtime/license outputs.
  const controllerPins = [
    {
      "path": "docs/01/third_party/gamepad-manager-research/LICENSE",
      "gitBlobSha": "1c0020ceeb7a982d14fcbb566a316295ce5fe0ab"
    },
    {
      "path": "docs/01/third_party/web-gamepad-starter-research/LICENSE",
      "gitBlobSha": "cd97dd13b991aaaad712b7851b36c77d31501699"
    },
    {
      "path": "docs/01/third_party/bind-manager-research/LICENSE.md",
      "gitBlobSha": "30e4a730cc0182a93acb46d604a2f9eae0ebeb5a"
    },
    {
      "path": "docs/01/third_party/gamepad-rumble-kit-research/LICENSE",
      "gitBlobSha": "20eb7871fcde90ff9028d69db6297978dc121dc5"
    },
    {
      "path": "docs/01/third_party/gamepad-manager-research/src/core/Controller.js",
      "gitBlobSha": "206367fac0dc034f87add3df2508f4b2d6f6b358"
    },
    {
      "path": "docs/01/third_party/gamepad-manager-research/src/core/GamepadController.js",
      "gitBlobSha": "a4eeaf02ea2ab8aa2c1d3578876a60c033d78c7e"
    },
    {
      "path": "docs/01/third_party/web-gamepad-starter-research/src/input.js",
      "gitBlobSha": "e501a1c355ffc3e9bbccbc4a0a04abf41880e575"
    },
    {
      "path": "docs/01/third_party/bind-manager-research/src/core/binding-store.js",
      "gitBlobSha": "015017f09b737b77dcd6daba3ccf44ebb63077a9"
    },
    {
      "path": "docs/01/third_party/bind-manager-research/src/input/gamepad-runtime.js",
      "gitBlobSha": "7cbecfa2e35ce5418cf6e66500325bacf8e75d63"
    },
    {
      "path": "docs/01/third_party/gamepad-rumble-kit-research/gamepad.js",
      "gitBlobSha": "d0c37ac18d85b42406884b4d7a10d62e3af2ddb7"
    }
  ];
  assert.deepEqual(meta.inputs.filter(p => controllerPins.some(x => x.path === p.path)).map(({path,gitBlobSha}) => ({path,gitBlobSha})), controllerPins);
  for (const path of ["app/ui/gamepad-settings.mjs","app/input/gamepad.mjs","app/input/gamepad-profile.mjs","licenses/gamepad-manager-research-LICENSE.txt","licenses/web-gamepad-starter-research-LICENSE.txt","licenses/bind-manager-research-LICENSE.txt","licenses/gamepad-rumble-kit-research-LICENSE.txt"]) assert.ok(meta.outputs[path], path);
  for (const path of ["licenses/gamepad-manager-research-LICENSE.txt","licenses/web-gamepad-starter-research-LICENSE.txt","licenses/bind-manager-research-LICENSE.txt","licenses/gamepad-rumble-kit-research-LICENSE.txt"]) assert.match(await readFile(join(root,'dist',path),'utf8'), /MIT|Permission is hereby granted/i, path);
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
