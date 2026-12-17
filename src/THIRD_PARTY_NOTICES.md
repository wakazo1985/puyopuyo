# Third-party notices (runtime bundle, 02-A)

- **Howler.js 2.2.4** — James Simpson and GoldFire Studios, Inc. Copyright (c) 2013–2020. MIT License. Unmodified distribution from goldfire/howler.js v2.2.4. Full license: licenses/howler-LICENSE.md.
- **idb-keyval 6.3.0** — Jake Archibald, Copyright 2016. Apache License 2.0. The upstream TypeScript source is compiled to ES2022 JavaScript without logic modifications. Full upstream license notice: licenses/idb-keyval-LICENCE. Apache License 2.0 full legal text included locally: licenses/Apache-2.0.txt (canonical license text retained from the fixed Apache-2.0 research source).

The retained originals and Git blob hashes are recorded in docs/01/ROADMAP_02_EXECUTION_20261216.json and checked at build time. Source files and reference tests that are not shipped here remain under docs/01 and are not runtime dependencies.

## 02-B adapted source
- PuyoW (HJOW, Apache-2.0), findExplosionGroupsOnBoard: coordinate and color adaptation; Apache-2.0.txt.
- PuyoSim (Nick Woronekin, MIT), dropPuyo and clearBonus: pure board and fixed coefficients; puyosim-LICENSE.txt.
- puyoai (MIT), KumipuyoMovingState: JS port with RULE_SPEC timing and coordinates; puyoai-LICENSE.txt.
- SeedGoat (ImIcterine, MIT), xorshift32: integer output and strict seed; seedgoat-LICENSE.txt.

## 02-C adapted source
- Canvas Arcade (Fabiano Arthur, MIT), input.ts InputBuffer and loop.ts FixedStepper; integer timing and PC input adapted to RULE_SPEC. licenses/canvas-arcade-LICENSE.txt.

## 02-D adapted source
- NEON-RUSH Menu.js (MIT), single screen, delegated action and focus selection.
- focus-trap and tabbable (MIT), native dialog focus boundary and enabled visible candidates.
- Jeweled (MIT), centered title/result action layout; no branding or ranking.
Full notices in licenses/neon-rush-research-LICENSE.txt, focus-trap-research-LICENSE.txt, tabbable-research-LICENSE.txt, jeweled-ui-reference-LICENSE.txt.

## 02-E
- Kenney Puzzle Pack 2, CC0 1.0 palette derivatives, 5 fixed PNGs from 01-C (https://kenney.nl/assets/puzzle-pack-2). Same original shape, no official Puyo Puyo assets.
- sergiss/puyo-puyo (MIT), grid and pair Canvas drawing adapted to the product rules. licenses/sergiss-LICENSE.txt.
- FilePond image-preview fitToBounds (MIT), pinned original copied by build. licenses/filepond-image-preview-LICENSE.txt.
- Jeweled (MIT), DPR and transform / Tween interpolation adapted to the fixed logical clock. Existing Jeweled license.

## 02-F
30 SE slots use the CC0 source files fixed in 01-C ASSET_MANIFEST, Kenney Interface Sounds and Soundza Interface Sounds (see source provenance). PCM16 WAV conversion at build time, FFmpeg not shipped. Howler 2.2.4 MIT and PuyoW Sound.en.md Apache-2.0 mapping reference. No proprietary Puyo Puyo audio.

## 02-G
BGM: qubodup, Two Simple Game Music Loops (CC0-1.0), https://opengameart.org/content/two-simple-game-music-loops . Two pinned original Ogg files, PCM16 WAV fallback, independent title/play/result slots. Howler 2.2.4 MIT.

## 02-H selected parser components
png-tools CRC32 (101arrowz MIT), audiobox frame.ts and ts-audio ogg-page.ts (fixed 01 originals, selected function slices), audiojs decode-wav header scan reference (no WASM). License notices: licenses/audiobox-LICENSE.txt, licenses/audiojs-decode-wav-2.0.1-LICENSE.txt, licenses/png-tools-LICENSE.txt, licenses/ts-audio-LICENSE.txt. Original paths and SHA in build-provenance.

## Gamepad input (02-J)
- gamepad-manager (Garrett Johnson, MIT), fixed f36a0253c5d3e13403000d2b618752936f05ffc3; radial deadzone, thresholds and edge state. licenses/gamepad-manager-research-LICENSE.txt.
- web-gamepad-starter (Hsiehting Lin, MIT), fixed 9a7e7c54da2e4c3004ee979b0fa3fb31e2fcfcc4; source union and edge reference. licenses/web-gamepad-starter-research-LICENSE.txt.
- bind-manager (Bind Manager contributors, MIT), fixed 9a7f83522ec683267d915c0fb394b118e9e21972; binding and profile reference. licenses/bind-manager-research-LICENSE.txt.
- gamepad-rumble-kit (SpaceChakra, MIT), fixed 814f9e572eaa38c55c0e67873ac38de8a1e6c505; neutral fence reference. licenses/gamepad-rumble-kit-research-LICENSE.txt.
