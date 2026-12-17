import { readFile, writeFile, copyFile, cp, mkdir, rm, readdir } from 'node:fs/promises';
import { createHash } from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { dirname, join, relative, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
import {produceSE} from './produce-se.mjs';
import {produceBGM} from './produce-bgm.mjs';

const root = resolve(dirname(fileURLToPath(import.meta.url)), '..');
const source = (...p) => join(root, ...p);
const output = (...p) => join(root, 'dist', ...p);
const pins = Object.freeze([
  {"from":"docs/01/third_party/gamepad-manager-research/LICENSE","sha":"1c0020ceeb7a982d14fcbb566a316295ce5fe0ab","to":"licenses/gamepad-manager-research-LICENSE.txt"},
  {"from":"docs/01/third_party/web-gamepad-starter-research/LICENSE","sha":"cd97dd13b991aaaad712b7851b36c77d31501699","to":"licenses/web-gamepad-starter-research-LICENSE.txt"},
  {"from":"docs/01/third_party/bind-manager-research/LICENSE.md","sha":"30e4a730cc0182a93acb46d604a2f9eae0ebeb5a","to":"licenses/bind-manager-research-LICENSE.txt"},
  {"from":"docs/01/third_party/gamepad-rumble-kit-research/LICENSE","sha":"20eb7871fcde90ff9028d69db6297978dc121dc5","to":"licenses/gamepad-rumble-kit-research-LICENSE.txt"},
  {"from":"docs/01/third_party/gamepad-manager-research/src/core/Controller.js","sha":"206367fac0dc034f87add3df2508f4b2d6f6b358","to":null},
  {"from":"docs/01/third_party/gamepad-manager-research/src/core/GamepadController.js","sha":"a4eeaf02ea2ab8aa2c1d3578876a60c033d78c7e","to":null},
  {"from":"docs/01/third_party/web-gamepad-starter-research/src/input.js","sha":"e501a1c355ffc3e9bbccbc4a0a04abf41880e575","to":null},
  {"from":"docs/01/third_party/bind-manager-research/src/core/binding-store.js","sha":"015017f09b737b77dcd6daba3ccf44ebb63077a9","to":null},
  {"from":"docs/01/third_party/bind-manager-research/src/input/gamepad-runtime.js","sha":"7cbecfa2e35ce5418cf6e66500325bacf8e75d63","to":null},
  {"from":"docs/01/third_party/gamepad-rumble-kit-research/gamepad.js","sha":"d0c37ac18d85b42406884b4d7a10d62e3af2ddb7","to":null},
  {"from":"docs/01/third_party/png-tools/src/crc32.js","sha":"42a1b0f81da9014ca949abf79fae456f6f820b90","to":null},
  {"from":"docs/01/third_party/png-tools/src/decode.js","sha":"f27a2413041c0b6df1fe8ab32315c99dd2e5ca9b","to":null},
  {"from":"docs/01/third_party/audiojs-decode-wav-2.0.1/decode-wav.js","sha":"9f375e3bd5e13fad21b2e4899a60d942cb7e4eda","to":null},
  {"from":"docs/01/third_party/audiobox/src/mp3/frame.ts","sha":"87abb26af59dc0c1c29f17ba6e9aeed2616afb04","to":null},
  {"from":"docs/01/third_party/ts-audio/packages/ogg/src/ogg-page.ts","sha":"14149368f53aeb8e0fd77060455b9d5e01b5e2fa","to":null},
  {"from":"docs/01/third_party/audiobox/LICENSE","sha":"bc5d45ad4c986a36f1f5dcf72cc564eeb479ce88","to":"licenses/audiobox-LICENSE.txt"},
  {"from":"docs/01/third_party/audiojs-decode-wav-2.0.1/LICENSE","sha":"3d158609af2c6b3ee6849062f669b82e2d347023","to":"licenses/audiojs-decode-wav-2.0.1-LICENSE.txt"},
  {"from":"docs/01/third_party/png-tools/LICENSE.md","sha":"8bda602af22ef719d0731d4bff9e83dd8dccc426","to":"licenses/png-tools-LICENSE.txt"},
  {"from":"docs/01/third_party/ts-audio/LICENSE.md","sha":"1aef080d1ae7a2ab737dd918ecdab340fffd263c","to":"licenses/ts-audio-LICENSE.txt"},

  {"from":"docs/01/assets/samples/round-red-prototype.png","sha":"0bd5d17e283e21bc252c326e2898c058568caba5","to":"assets/puyo/A.png"},
  {"from":"docs/01/assets/samples/round-green-prototype.png","sha":"e0d2c411931b4490130a2c2366ee805b79d570d5","to":"assets/puyo/B.png"},
  {"from":"docs/01/assets/samples/round-blue-prototype.png","sha":"b2259e7e37dedc67c40c15c67a3b27858e146811","to":"assets/puyo/C.png"},
  {"from":"docs/01/assets/samples/round-yellow-prototype.png","sha":"b420f88621ffa7be169d5b602caf6379cd76063e","to":"assets/puyo/D.png"},
  {"from":"docs/01/assets/samples/round-purple-prototype.png","sha":"aa0cdb918d2a7bf8169d1047121489a600c228a1","to":"assets/puyo/E.png"},
  {"from":"docs/01/third_party/filepond-image-preview-research/src/js/utils/fitToBounds.js","sha":"e6eca4d3f97e50f997c11597cf9746d1f331e075","to":null},
  {"from":"docs/01/third_party/filepond-image-preview-research/LICENSE","sha":"ac1473d8c383f654bc2740212709625c5643156e","to":"licenses/filepond-image-preview-LICENSE.txt"},
  {"from":"docs/01/third_party/sergiss-grid/LICENSE","sha":"1ce519014e671f40a8340886e3cfc7f2fd8196f2","to":"licenses/sergiss-LICENSE.txt"},

  { from: 'docs/01/third_party/howler-2.2.4/dist/howler.core.min.js', sha: '3901ac4fa38d37aedbf65b836dab7cdeb0bd6f31', to: 'app/vendor/howler.core.min.js' },
  { from: 'docs/01/third_party/howler-2.2.4/LICENSE.md', sha: '29686f511f6fbe01c49365d7cea7469180fe89b3', to: 'licenses/howler-LICENSE.md' },
  { from: 'docs/01/third_party/idb-keyval-6.3.0/src/index.ts', sha: '229e9c9e4ed43e05c3e44fbbc6b27f75a26f9084', to: null },
  { from: 'docs/01/third_party/idb-keyval-6.3.0/LICENCE', sha: 'e234988309ac5645fdf88a85156381bbb6820dbe', to: 'licenses/idb-keyval-LICENCE' },
  { from: 'docs/01/third_party/puyow-tech-research/LICENSE', sha: '261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64', to: 'licenses/Apache-2.0.txt' },
]);
const expected = Object.freeze([
  'app/ui/gamepad-settings.mjs',
  'app/input/gamepad.mjs',
  'app/input/gamepad-profile.mjs',
  'licenses/gamepad-manager-research-LICENSE.txt',
  'licenses/web-gamepad-starter-research-LICENSE.txt',
  'licenses/bind-manager-research-LICENSE.txt',
  'licenses/gamepad-rumble-kit-research-LICENSE.txt',
  'app/ui/settings-save.mjs',
  'app/storage/schema.mjs',
  'app/storage/migration.mjs',
  'app/storage/store.mjs',
  'app/ui/asset-editor.mjs',
  'app/ui/asset-batch.mjs',
  'app/assets/validate.mjs',
  'app/assets/draft.mjs',
  'app/assets/png-crc.mjs',
  'app/assets/mp3-frame.mjs',
  'app/assets/ogg-page.mjs',
  'licenses/audiobox-LICENSE.txt',
  'licenses/audiojs-decode-wav-2.0.1-LICENSE.txt',
  'licenses/png-tools-LICENSE.txt',
  'licenses/ts-audio-LICENSE.txt',

  'app/audio/bgm.mjs',
  'app/audio/activation.mjs',
  'bgm-production.json',
  'assets/audio/bgm/menu.ogg',
  'assets/audio/bgm/menu.wav',
  'assets/audio/bgm/play.ogg',
  'assets/audio/bgm/play.wav',

  'app/audio/se.mjs',
  'app/audio/manager.mjs',
  'se-production.json',
  'assets/audio/se/chain-01.wav',
  'assets/audio/se/chain-02.wav',
  'assets/audio/se/chain-03.wav',
  'assets/audio/se/chain-04.wav',
  'assets/audio/se/chain-05.wav',
  'assets/audio/se/chain-06.wav',
  'assets/audio/se/chain-07.wav',
  'assets/audio/se/chain-08.wav',
  'assets/audio/se/chain-09.wav',
  'assets/audio/se/chain-10.wav',
  'assets/audio/se/chain-11.wav',
  'assets/audio/se/chain-12.wav',
  'assets/audio/se/chain-13.wav',
  'assets/audio/se/chain-14.wav',
  'assets/audio/se/chain-15.wav',
  'assets/audio/se/chain-16.wav',
  'assets/audio/se/chain-17.wav',
  'assets/audio/se/chain-18.wav',
  'assets/audio/se/chain-19.wav',
  'assets/audio/se/land.wav',
  'assets/audio/se/clear.wav',
  'assets/audio/se/allclear.wav',
  'assets/audio/se/rotate.wav',
  'assets/audio/se/menu-select.wav',
  'assets/audio/se/menu-cancel.wav',
  'assets/audio/se/game-start.wav',
  'assets/audio/se/game-over.wav',
  'assets/audio/se/game-result.wav',
  'assets/audio/se/warning.wav',
  'assets/audio/se/pause.wav',

  'app/assets/resolve.mjs',
  'app/render/effects.mjs',
  'app/render/board.mjs',
  'assets/puyo/A.png',
  'assets/puyo/B.png',
  'assets/puyo/C.png',
  'assets/puyo/D.png',
  'assets/puyo/E.png',
  'app/render/fitToBounds.mjs',
  'licenses/filepond-image-preview-LICENSE.txt',
  'licenses/sergiss-LICENSE.txt',

  'app/ui/flow.mjs',
  'app/ui/navigation.mjs',
  'app/ui/dialog.mjs',
  'app/ui/help.mjs',
  'app/ui/screens.mjs',
  'app/style.css',
  'licenses/neon-rush-research-LICENSE.txt',
  'licenses/focus-trap-research-LICENSE.txt',
  'licenses/tabbable-research-LICENSE.txt',
  'licenses/jeweled-ui-reference-LICENSE.txt',

  'app/core/clock.mjs',
  'app/input/actions.mjs',
  'app/core/session.mjs',
  'app/input/keyboard.mjs',
  'licenses/canvas-arcade-LICENSE.txt',

  'app/core/board.mjs',
  'app/core/score.mjs',
  'app/core/random.mjs',
  'app/core/pair.mjs',
  'app/core/rules.mjs',
  'licenses/puyosim-LICENSE.txt',
  'licenses/puyoai-LICENSE.txt',
  'licenses/seedgoat-LICENSE.txt',

  'THIRD_PARTY_NOTICES.md', 'app/contracts.mjs', 'app/main.mjs',
  'app/vendor/howler.core.min.js', 'app/vendor/index.js', 'build-provenance.json',
  'index.html', 'licenses/Apache-2.0.txt', 'licenses/howler-LICENSE.md', 'licenses/idb-keyval-LICENCE',
]);
const blobSha = (buffer) => createHash('sha1').update('blob ' + buffer.length + '\0').update(buffer).digest('hex');
const sha256 = (buffer) => createHash('sha256').update(buffer).digest('hex');
const version = (binary, args) => execFileSync(binary, args, { encoding: 'utf8', cwd: root }).trim();

async function treeFiles(dir) {
  const found = [];
  for (const entry of await readdir(dir, { withFileTypes: true })) {
    const path = join(dir, entry.name);
    if (entry.isDirectory()) found.push(...await treeFiles(path));
    else if (entry.isFile()) found.push(relative(output(), path).replaceAll('\\', '/'));
    else throw new Error('Unexpected non-regular build entry: ' + path);
  }
  return found.sort();
}

if (version('node', ['--version']) !== 'v22.16.0') throw new Error('Node v22.16.0 required');
const tsc = source('node_modules/typescript/bin/tsc');
if (version(process.execPath, [tsc, '--version']) !== 'Version 5.8.3') throw new Error('TypeScript 5.8.3 required');
const inputs = [];
for (const pin of pins) {
  const content = await readFile(source(pin.from));
  const actual = blobSha(content);
  if (actual !== pin.sha) throw new Error('Fixed upstream SHA mismatch: ' + pin.from + ': ' + actual);
  inputs.push({ path: pin.from, gitBlobSha: actual, bytes: content.length });
}
await rm(output(), { force: true, recursive: true });
for (const [from, to] of [
  ['src/index.html', 'index.html'],
  ['src/app/main.mjs', 'app/main.mjs'],
  ['src/app/contracts.mjs', 'app/contracts.mjs'],
  ['src/THIRD_PARTY_NOTICES.md', 'THIRD_PARTY_NOTICES.md'],
  ['src/app/core/board.mjs', 'app/core/board.mjs'],
  ['src/app/core/score.mjs', 'app/core/score.mjs'],
  ['src/app/core/random.mjs', 'app/core/random.mjs'],
  ['src/app/core/pair.mjs', 'app/core/pair.mjs'],
  ['src/app/core/rules.mjs', 'app/core/rules.mjs'],
  ['src/licenses/puyosim-LICENSE.txt', 'licenses/puyosim-LICENSE.txt'],
  ['src/licenses/puyoai-LICENSE.txt', 'licenses/puyoai-LICENSE.txt'],
  ['src/licenses/seedgoat-LICENSE.txt', 'licenses/seedgoat-LICENSE.txt'],
  ['src/app/core/clock.mjs', 'app/core/clock.mjs'],
  ['src/app/input/actions.mjs', 'app/input/actions.mjs'],
  ['src/app/core/session.mjs', 'app/core/session.mjs'],
  ['src/app/input/keyboard.mjs', 'app/input/keyboard.mjs'],
  ['src/licenses/canvas-arcade-LICENSE.txt', 'licenses/canvas-arcade-LICENSE.txt'],
  ['src/app/ui/flow.mjs', 'app/ui/flow.mjs'],
  ['src/app/ui/navigation.mjs', 'app/ui/navigation.mjs'],
  ['src/app/ui/dialog.mjs', 'app/ui/dialog.mjs'],
  ['src/app/ui/help.mjs', 'app/ui/help.mjs'],
  ['src/app/ui/screens.mjs', 'app/ui/screens.mjs'],
  ['src/app/style.css', 'app/style.css'],
  ['src/licenses/neon-rush-research-LICENSE.txt', 'licenses/neon-rush-research-LICENSE.txt'],
  ['src/licenses/focus-trap-research-LICENSE.txt', 'licenses/focus-trap-research-LICENSE.txt'],
  ['src/licenses/tabbable-research-LICENSE.txt', 'licenses/tabbable-research-LICENSE.txt'],
  ['src/licenses/jeweled-ui-reference-LICENSE.txt', 'licenses/jeweled-ui-reference-LICENSE.txt'],
  ['src/app/assets/resolve.mjs', 'app/assets/resolve.mjs'],
  ['src/app/render/effects.mjs', 'app/render/effects.mjs'],
  ['src/app/render/board.mjs', 'app/render/board.mjs'],
  ['src/app/render/fitToBounds.mjs', 'app/render/fitToBounds.mjs'],
  ['src/app/audio/se.mjs','app/audio/se.mjs'],
  ['src/app/audio/manager.mjs','app/audio/manager.mjs'],
  ['src/app/audio/bgm.mjs','app/audio/bgm.mjs'],
  ['src/app/audio/activation.mjs','app/audio/activation.mjs'],
  ['src/app/assets/validate.mjs','app/assets/validate.mjs'],
  ['src/app/assets/draft.mjs','app/assets/draft.mjs'],
  ['src/app/ui/asset-editor.mjs','app/ui/asset-editor.mjs'],
  ['src/app/ui/asset-batch.mjs','app/ui/asset-batch.mjs'],
  ['src/app/storage/schema.mjs','app/storage/schema.mjs'],
  ['src/app/storage/migration.mjs','app/storage/migration.mjs'],
  ['src/app/storage/store.mjs','app/storage/store.mjs'],
  ['src/app/ui/settings-save.mjs','app/ui/settings-save.mjs'],
  ['src/app/input/gamepad.mjs','app/input/gamepad.mjs'],
  ['src/app/input/gamepad-profile.mjs','app/input/gamepad-profile.mjs'],
  ['src/app/ui/gamepad-settings.mjs','app/ui/gamepad-settings.mjs'],
  ...pins.filter((pin) => pin.to).map((pin) => [pin.from, pin.to]),
]) {
  await mkdir(dirname(output(to)), { recursive: true });
  await copyFile(source(from), output(to));
}
const upstream = source('docs/01/third_party/idb-keyval-6.3.0/src');
const args = [
  '--target', 'ES2022', '--module', 'ES2022', '--lib', 'ES2022,DOM',
  '--strict', '--skipLibCheck', '--rootDir', upstream,
  '--outDir', output('app/vendor'), join(upstream, 'index.ts'),
];
execFileSync(process.execPath, [tsc, ...args], { cwd: root, stdio: 'pipe' });
const emitted = await readFile(output('app/vendor/index.js'), 'utf8');
if (!emitted.includes('export function createStore') || !emitted.includes('export function setMany')) {
  throw new Error('Unexpected idb-keyval TypeScript emitted exports');
}
// Selected upstream parsing functions only; no WASM or secondary decoder.
const ts=(await import('typescript')).default;
await copyFile(source('docs/01/third_party/png-tools/src/crc32.js'),output('app/assets/png-crc.mjs'));
const frame=await readFile(source('docs/01/third_party/audiobox/src/mp3/frame.ts'),'utf8');
const frameSlice=frame.slice(0,frame.indexOf('/** Information carried by a Xing')).replace("import { DecodeError } from '../errors.ts';","");
const ogg=await readFile(source('docs/01/third_party/ts-audio/packages/ogg/src/ogg-page.ts'),'utf8');
const oggSlice=ogg.slice(0,ogg.indexOf('/** About what libogg aims for'));
for(const [name,input] of [['mp3-frame',frameSlice],['ogg-page',oggSlice]])await writeFile(output('app/assets/'+name+'.mjs'),ts.transpileModule(input,{compilerOptions:{target:ts.ScriptTarget.ES2022,module:ts.ModuleKind.ES2022}}).outputText);
await produceSE(root,output());
await produceBGM(root,output());
const outputs = {};
for (const item of expected.filter((item) => item !== 'build-provenance.json')) {
  outputs[item] = sha256(await readFile(output(item)));
}
await writeFile(output('build-provenance.json'), JSON.stringify({
  stage: '02-A', node: '22.16.0', typescript: '5.8.3',
  runtime: ['howler@2.2.4', 'idb-keyval@6.3.0'], inputs, outputs,
}, null, 2) + '\n');
const actualFiles = await treeFiles(output());
if (JSON.stringify(actualFiles) !== JSON.stringify([...expected].sort())) {
  throw new Error('Build allowlist mismatch: ' + actualFiles.join(', '));
}
await rm(join(root, 'stage/puyopuyo'), { force: true, recursive: true });
await mkdir(join(root, 'stage'), { recursive: true });
await cp(output(), join(root, 'stage/puyopuyo'), { recursive: true });
for (const item of actualFiles) {
  const original = await readFile(output(item));
  const staged = await readFile(join(root, 'stage/puyopuyo', item));
  if (sha256(original) !== sha256(staged)) throw new Error('Stage copy mismatch: ' + item);
}
process.stdout.write(JSON.stringify({ stage: '02-A', built: actualFiles.length, inputs: inputs.length, staged: actualFiles.length, outputSha256: outputs }) + '\n');
