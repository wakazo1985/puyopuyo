# 01-G 選択公開コード・依存関係の確定（2026-12-16）

79採用参照・66固有ファイル、追加原本114件、59直接依存辺（54保存・3非採用・2生成物）、13作業の利用箇所を照合。全上流アプリの導入・追加ランタイム・仕様変更なし。

## 02-A
自己完結Howlerとidb-keyvalの固定版、TS変換と静的配布。MIT／Apache-2.0。

- [howler.core.min.js L1](third_party/howler-2.2.4/dist/howler.core.min.js#L1)：固定配布core
- [index.ts L12](third_party/idb-keyval-6.3.0/src/index.ts#L12)：createStore

## 02-B
PuyoWの連結部品は4定数と盤面のみ、JSON5/AI/通信不要。PuyoSim map.setの描画副作用を純粋盤面アクセサへ分離、classic係数を採用済み仕様と照合。puyoaiのC++選択部品をJSに適合、39追加原本のincludeを収録。入力順・座標・接地30tick/再接地8はRULE_SPEC優先、glog/gtest/SIMDや全C++ゲームは導入しない。xorshiftの浮動小数返却/文字列seedは非採用。Apache-2.0/MIT、乱数原典のLICENSE保持。

- [puyow.js L6310](third_party/puyow-tech-research/upstream/src/js/puyow.js#L6310)：findExplosionGroupsOnBoard; COLUMNS35/VISIBLE_ROWS39/COLORS83/DIRECTIONS138
- [simulator.js L758](third_party/puyosim-tech-research/resources/scripts/simulator.js#L758)：dropPuyo; Field160/map.puyo319/map.set327
- [simulator.js L620](third_party/puyosim-tech-research/resources/scripts/simulator.js#L620)：clearBonus; classic係数366–377
- [kumipuyo_moving_state.cc L143](third_party/puyoai-rule-research/src/core/kumipuyo_moving_state.cc#L143)：回転分岐、51/103/295移動・接地・落下
- [seedgoat.js L54](third_party/seedgoat-xorshift-reference/seedgoat.js#L54)：xorshift32; 62–66の符号なし遷移
- [xorshift.js L1](third_party/random-seedable-xorshift-reference/src/xorshift.js#L1)：独立乱数参照

## 02-C
固定時計の参考と既存整数時計・250ms超停止・短押し・時刻割当てを適合。Mulberry32乱数は非採用。MIT。

- [input.ts L39](third_party/canvas-arcade/src/engine/input.ts#L39)：InputBuffer press44/release50/clear58
- [loop.ts L10](third_party/canvas-arcade/src/engine/loop.ts#L10)：FixedStepper/startLoop39

## 02-D
メニュー原本のlevels/GameStateは保存済み、他ゲームの能力/保存は非採用。focus-trap/tabbableはnative dialog焦点参照。Jeweledのタイトル/結果の計算・配置参考、ランキング・多言語・Canvas操作・別画面状態は不採用。DOM・90状態・48px既定を維持。MIT。

- [Menu.js L144](third_party/neon-rush-research/src/ui/Menu.js#L144)：show/buildScreens18/bindMouse117
- [index.js L839](third_party/focus-trap-research/index.js#L839)：checkKeyNav/tryFocus510
- [index.js L651](third_party/tabbable-research/src/index.js#L651)：tabbable/focusable676
- [title.js L297](third_party/jeweled-ui-reference/src/scenes/title.js#L297)：drawBrandTitle/bakeBrandTitle306/settings overlay382
- [result.js L214](third_party/jeweled-ui-reference/src/scenes/result.js#L214)：computeResultLayout

## 02-E
sergiss描画のgrid.cols/rows/getCell・ctx・色・Pair a/bを唯一の盤面へ適合。AI非採用。Jeweledは変換/alpha/寿命/イベント受渡し参考、atlas・特殊駒・achievements・別音声/入力/保存・ヒント等は不要。12/6tick・軽減・PC寸法維持。MIT。

- [game.js L271](third_party/sergiss-grid/reference/resources/js/game.js#L271)：render
- [grid.js L10](third_party/sergiss-grid/reference/resources/js/grid.js#L10)：setCell/getCell
- [pair.js L13](third_party/sergiss-grid/reference/resources/js/pair.js#L13)：Pair.render
- [fitToBounds.js L1](third_party/filepond-image-preview-research/src/js/utils/fitToBounds.js#L1)：fitToBounds
- [render.js L128](third_party/jeweled-ui-reference/src/render.js#L128)：DPR/resize; drawGemWithEffects649/drawFlash672
- [sceneCommon.js L27](third_party/jeweled-ui-reference/src/scenes/sceneCommon.js#L27)：tickEffects/clearEffects42/wireCascadePresentation54
- [animations.js L27](third_party/jeweled-animation-research/src/animations.js#L27)：Tween
- [floaters.js L1](third_party/jeweled-ui-reference/src/floaters.js#L1)：連鎖数字の表示・寿命
- [waves.js L1](third_party/jeweled-ui-reference/src/waves.js#L1)：波紋の寿命参照

## 02-F
Howler単一再生責務、19段・11SE、CC0音源、FFmpeg原本と変換手順。上流の権利未提供音源なし。MIT/Apache-2.0。

- [howler.core.js L741](third_party/howler-2.2.4/src/howler.core.js#L741)：play/stop1079/volume1213/on1817/off1835
- [Sound.en.md L1](third_party/puyow-tech-research/upstream/docs/Sound.en.md#L1)：連鎖割当仕様

## 02-G
両ハーネスHTML/CSS保存、権利確認済み自素材で02適合。別音声エンジン不要、BGM2原本3独立枠。MIT/CC0。

- [howler.core.js L301](third_party/howler-2.2.4/src/howler.core.js#L301)：_unlockAudio/pause1009/loop1440/unload1747/once1878
- [core.webaudio.js L1](third_party/howler-2.2.4/tests/js/core.webaudio.js#L1)：WebAudio検査
- [core.html5audio.js L1](third_party/howler-2.2.4/tests/js/core.html5audio.js#L1)：HTML5 fallback検査

## 02-H
PNG構造・CRCはreadChunks/reader、完全復号はブラウザ。同期inflate必須のdecode全体は採用しない。WAV/MP3/Ogg既存部品で構造・時間・ch、ブラウザ復号で無音/透明/境界検査。Ogg Vorbis限定、別WASM/codec不要。FilePond URL寿命参考のみ、外部アップロードなし。新収録WPT破損圧縮/失効/画像errorを02検査へ。MIT/BSD-3-Clause。

- [decode.js L494](third_party/png-tools/src/decode.js#L494)：readChunks/reader510/readIHDR473; checkCRC:true
- [crc32.js L1](third_party/png-tools/src/crc32.js#L1)：CRC
- [decode-wav.js L46](third_party/audiojs-decode-wav-2.0.1/decode-wav.js#L46)：decoder/PCM decodeRaw134
- [frame.ts L103](third_party/audiobox/src/mp3/frame.ts#L103)：parseFrameHeader/findFrame189/id3v2Size216
- [probe.ts L48](third_party/audiobox/src/mp3/probe.ts#L48)：probeMp3
- [ogg-page.ts L52](third_party/ts-audio/packages/ogg/src/ogg-page.ts#L52)：parseOggPage/CRC85/OggPager102
- [codec-timing.ts L130](third_party/ts-audio/packages/ogg/src/codec-timing.ts#L130)：vorbisTiming/VorbisSampleCounter166
- [createImageWrapperView.js L249](third_party/filepond-image-preview-research/src/js/view/createImageWrapperView.js#L249)：createObjectURL/revokeObjectURL260
- [url-in-tags-revoke.window.js L1](third_party/wpt-asset-validation-reference/FileAPI/url/url-in-tags-revoke.window.js#L1)：URL失効検査

## 02-I
idb-keyval単一DB、idb-migrateのsrc/plan/types/errors/context・lock/tsconfig収録。distは上流ビルド生成物、実行時に別runtime導入しない。idbのcomplete/abort/error参考。fake-indexeddbは上流模擬。Apache-2.0/MIT/ISC。

- [index.ts L1](third_party/idb-keyval-6.3.0/src/index.ts#L1)：promisifyRequest/createStore12/setMany92/update124
- [migrate.ts L72](third_party/idb-migrate-research/src/migrate.ts#L72)：openWithMigrations/applyMigrations36
- [context.ts L1](third_party/idb-migrate-research/src/context.ts#L1)：requestToPromise/cursor
- [wrap-idb-value.ts L69](third_party/idb-transaction-reference/src/wrap-idb-value.ts#L69)：cacheDonePromiseForTransaction
- [open.ts L1](third_party/idb-transaction-reference/test/open.ts#L1)：blocked/blocking

## 02-J
選択imports保存済み。標準/非標準、profile/codes/registry/resolver、0.1/0.5/<0.4・10操作・OR・切断中立。starter既定閾値は不採用。振動/Vite/モデル非採用、模擬は物理試験代替不可。MIT。

- [Controller.js L151](third_party/gamepad-manager-research/src/core/Controller.js#L151)：_setButton
- [GamepadController.js L287](third_party/gamepad-manager-research/src/core/GamepadController.js#L287)：update
- [input.js L175](third_party/web-gamepad-starter-research/src/input.js#L175)：poll/justPressed223
- [binding-store.js L149](third_party/bind-manager-research/src/core/binding-store.js#L149)：set/get72/reset184
- [gamepad-runtime.js L204](third_party/bind-manager-research/src/input/gamepad-runtime.js#L204)：GamepadRuntime
- [gamepad.js L86](third_party/gamepad-rumble-kit-research/gamepad.js#L86)：suppressUntilNeutral/reset97
- [screenshot.mjs L1](third_party/web-gamepad-starter-research/scripts/screenshot.mjs#L1)：addInitScript fake getGamepads

## 02-K
非採用監査のみ、追加実装不要。MODE_SCOPE/DECISIONSを維持。



## 02-L
54製品テスト、既存node:test/Python Playwrightに上流試験の手順・期待を適合。上流全アプリのテスト実行やVitest/gtest/WPTハーネスを製品に導入しない。各原典LICENSE。

- [test01_combo_render.spec.js L1](third_party/puyow-tech-research/upstream/tests/test01_combo_render.spec.js#L1)：描画順/共通helpers
- [input.test.ts L1](third_party/canvas-arcade/tests/engine/input.test.ts#L1)：入力検査
- [render-env.test.js L1](third_party/jeweled-ui-reference/test/render-env.test.js#L1)：DPR・軽減・欠損
- [rollback.test.mjs L1](third_party/idb-migrate-research/test/rollback.test.mjs#L1)：rollback
- [decompression-corrupt-input.any.js L1](third_party/wpt-asset-validation-reference/compression/decompression-corrupt-input.any.js#L1)：破損検査

## 02-M
公開ファイル選別参考のみ。gh-pages外部npm依存/Mocha/自動deploy非採用。静的dist・相対URL・.nojekyll、03手動公開を維持。MIT。

- [index.js L66](third_party/gh-pages-research/lib/index.js#L66)：publishInternal/files76/dotfiles78
- [include.spec.js L1](third_party/gh-pages-research/test/integration/include.spec.js#L1)：配布選別
- [helper.js L1](third_party/gh-pages-research/test/helper.js#L1)：検査補助

[全作業の参照台帳](CODE_DEPENDENCY_FINAL_20261216.json)／[66ファイル・59依存辺の証拠](dependency_audit/selected-direct-dependencies-final.json)。完全な上流コールグラフ・コンパイル・実製品の検証ではない。現行の選択部品と非採用範囲を明示し、02の既存試験条件を維持。
