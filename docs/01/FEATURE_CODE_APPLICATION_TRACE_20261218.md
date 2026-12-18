# 01-B｜採用機能・コード・依存・検査資料の全対応（2026-12-18 JST）

対象はWindows 11 x64 .exe、プレイヤー対CPUと承認済み一人用/練習等。既存仕様を維持。旧61＋追加32＝93追跡IDの対応表。旧UI-018多言語、INPUT-042スマホ操作、A-F11ローカル2人、A-F24オンラインの4 IDは全体対象外、残り89は維持（PLAN-060/061は資料作業）。部分除外の大会・お気に入り・協力/チーム/同時3人以上/解放条件/対戦中途永続復元は各残存IDから排除。

- [機械可読の実コード・SHA・採用方法・既存検査対応](FEATURE_CODE_APPLICATION_TRACE_20261218.json)
- [Windowsホスト・Worker・SHA-256の補充原本](third_party/runtime-boundary-research/MANIFEST.json)
- 既存6収集台帳514/514原本参照SHA一致（505追加＋9再利用）、旧採用58/58参照および旧選択66/66ファイルSHA一致。旧59直接依存辺の保存済54/除外又は生成5の資料を保持。過去の検査を今回の動作検査にしない。
- 今回追加63原本（WPT 13、Electron Packager 41、Electron 9）、追加累計568。上流コード/テストの取得のみ、実行なし。Windowsランタイム自体の再コンパイルは行わない。

## 選定部品（実コード指示、製品の実装は02）
### CPU
- 適用：既存Session/Pair/InputBuffer/Clockを二者で独立、CPUは合法BFS→固定予算の有限先読み。FIFOはyocto、評価優先度はtinyqueue、同点は固定キー。現行規定512/1024/2048総展開・64/128/256 per tick。探索状態を論理と分離し分割実行を第一選択（決定性）。専用Workerは測定の比較、非同期結果で勝敗を変えない。
- 採否：yocto/tinyqueueは依存なしESM、既存BFSへの差分部品。Graphオブジェクト全体・C++AI・MCTS/別ゲームのルール非採用。WPTは分離比較用でRuntime追加なし。
- 既存：`src/app/core/session.mjs`、`src/app/core/pair.mjs`、`src/app/core/clock.mjs`、`src/app/input/actions.mjs`
- 固定原本・ライセンス・上流検査：[yocto-queue/index.js](../../docs/01/third_party/cpu-versus-rule-research/sindresorhus/yocto-queue/index.js)、[yocto-queue/license](../../docs/01/third_party/cpu-versus-rule-research/sindresorhus/yocto-queue/license)、[yocto-queue/package.json](../../docs/01/third_party/cpu-versus-rule-research/sindresorhus/yocto-queue/package.json)、[yocto-queue/test.js](../../docs/01/third_party/cpu-versus-rule-research/sindresorhus/yocto-queue/test.js)、[tinyqueue/index.js](../../docs/01/third_party/cpu-versus-rule-research/mourner/tinyqueue/index.js)、[tinyqueue/LICENSE](../../docs/01/third_party/cpu-versus-rule-research/mourner/tinyqueue/LICENSE)、[tinyqueue/package.json](../../docs/01/third_party/cpu-versus-rule-research/mourner/tinyqueue/package.json)、[tinyqueue/test.js](../../docs/01/third_party/cpu-versus-rule-research/mourner/tinyqueue/test.js)、[breadth-first-search/breadthFirstSearch.js](../../docs/01/third_party/cpu-versus-rule-research/trekhleb/javascript-algorithms/src/algorithms/graph/breadth-first-search/breadthFirstSearch.js)、[__test__/breadthFirstSearch.test.js](../../docs/01/third_party/cpu-versus-rule-research/trekhleb/javascript-algorithms/src/algorithms/graph/breadth-first-search/__test__/breadthFirstSearch.test.js)、[javascript-algorithms/LICENSE](../../docs/01/third_party/cpu-versus-rule-research/trekhleb/javascript-algorithms/LICENSE)、[workers/Worker-structure-message.html](../../docs/01/third_party/runtime-boundary-research/web-platform-tests--wpt/workers/Worker-structure-message.html)、[workers/Worker-terminate-forever.html](../../docs/01/third_party/runtime-boundary-research/web-platform-tests--wpt/workers/Worker-terminate-forever.html)

### ATTACK
- 適用：両者の解決イベント→同tick集約、旧受信FIFO→相互相殺→新受信登録→次tick以降安全境界、最大12個/波。送受状態はシリアライズ可能な配列と列カーソル、結果一回。
- 採否：原本FIFO規則・既存論理順を適合。外部対戦サーバ/別作品ルール非採用。
- 既存：`src/app/core/session.mjs`、`src/app/core/board.mjs`、`src/app/core/score.mjs`、`src/app/core/clock.mjs`
- 固定原本・ライセンス・上流検査：[yocto-queue/index.js](../../docs/01/third_party/cpu-versus-rule-research/sindresorhus/yocto-queue/index.js)、[yocto-queue/test.js](../../docs/01/third_party/cpu-versus-rule-research/sindresorhus/yocto-queue/test.js)、[yocto-queue/license](../../docs/01/third_party/cpu-versus-rule-research/sindresorhus/yocto-queue/license)、[tinyqueue/index.js](../../docs/01/third_party/cpu-versus-rule-research/mourner/tinyqueue/index.js)、[tinyqueue/test.js](../../docs/01/third_party/cpu-versus-rule-research/mourner/tinyqueue/test.js)、[tinyqueue/LICENSE](../../docs/01/third_party/cpu-versus-rule-research/mourner/tinyqueue/LICENSE)

### ABILITY
- 適用：6能力のゲージ／発動／効果期限・無効・解除を既存Session状態とイベントに追加。同期tick・一回処理を優先。ソース参照の遷移ガード・lifecycleを利用、任意Promiseやタイマーを論理へ導入しない。
- 採否：原本の状態ガードを参照部分使用、ライブラリ全体/他作品固有能力非採用。ランタイム追加なし。
- 既存：`src/app/core/session.mjs`、`src/app/core/random.mjs`、`src/app/core/pair.mjs`、`src/app/core/board.mjs`
- 固定原本・ライセンス・上流検査：[dist/state-machine.js](../../docs/01/third_party/ability-fusion-rule-research/jakesgordon/javascript-state-machine/dist/state-machine.js)、[javascript-state-machine/LICENSE](../../docs/01/third_party/ability-fusion-rule-research/jakesgordon/javascript-state-machine/LICENSE)、[test/transitions.js](../../docs/01/third_party/ability-fusion-rule-research/jakesgordon/javascript-state-machine/test/transitions.js)、[test/lifecycle.js](../../docs/01/third_party/ability-fusion-rule-research/jakesgordon/javascript-state-machine/test/lifecycle.js)、[test/errors.js](../../docs/01/third_party/ability-fusion-rule-research/jakesgordon/javascript-state-machine/test/errors.js)

### FUSION
- 適用：既存盤面4近傍走査を小群取得に適合し、別ruleVersionで可視2/3質量群・予約アンカー・核エンコード・重力・消去質量を適用。通常セルと得点は保持。
- 採否：既存盤面探索と汎用 BFS を利用。Graphology本体/Go/Godotを移植せず、視覚bitmaskを論理判定に流用しない。新規ルールの製品実装は02。
- 既存：`src/app/core/board.mjs`、`src/app/core/rules.mjs`、`src/app/core/score.mjs`、`src/app/core/session.mjs`
- 固定原本・ライセンス・上流検査：[breadth-first-search/breadthFirstSearch.js](../../docs/01/third_party/cpu-versus-rule-research/trekhleb/javascript-algorithms/src/algorithms/graph/breadth-first-search/breadthFirstSearch.js)、[__test__/breadthFirstSearch.test.js](../../docs/01/third_party/cpu-versus-rule-research/trekhleb/javascript-algorithms/src/algorithms/graph/breadth-first-search/__test__/breadthFirstSearch.test.js)、[javascript-algorithms/LICENSE](../../docs/01/third_party/cpu-versus-rule-research/trekhleb/javascript-algorithms/LICENSE)、[core/bitmask.ts](../../docs/01/third_party/visual-interaction-rule-research/syropian/autotile/src/core/bitmask.ts)、[test/autotile.test.ts](../../docs/01/third_party/visual-interaction-rule-research/syropian/autotile/test/autotile.test.ts)、[autotile/LICENSE](../../docs/01/third_party/visual-interaction-rule-research/syropian/autotile/LICENSE)

### NAV
- 適用：既存FLOW、navigation、入力マッピングを共通選択状態へ拡張。roving-tabindexの方向・無効項目処理だけ参照、DOM独立イベント二重化禁止。
- 採否：既存DOM・padを維持。custom element全体は非導入。
- 既存：`src/app/ui/flow.mjs`、`src/app/ui/screens.mjs`、`src/app/ui/navigation.mjs`、`src/app/input/actions.mjs`
- 固定原本・ライセンス・上流検査：[roving-tabindex/roving-tabindex.js](../../docs/01/third_party/visual-interaction-rule-research/jakelazaroff/roving-tabindex/roving-tabindex.js)、[roving-tabindex/roving-tabindex.test.js](../../docs/01/third_party/visual-interaction-rule-research/jakelazaroff/roving-tabindex/roving-tabindex.test.js)、[roving-tabindex/LICENSE](../../docs/01/third_party/visual-interaction-rule-research/jakelazaroff/roving-tabindex/LICENSE)

### ANIM
- 適用：Tween ESMをvisual-only Groupに利用、画面退出/軽減で停止、6人の反応は論理event/sequenceID、背景・人物・HUD層を分離。直接操作可、論理clock/乱数不変。
- 採否：Tween ESM単体（importなし・依存なし、MIT）同梱候補を選定。Kontra全面置換、d3-contour新依存なし。素材固有物は01-C/02。
- 既存：`src/app/render/effects.mjs`、`src/app/render/board.mjs`、`src/app/ui/screens.mjs`、`src/app/main.mjs`
- 固定原本・ライセンス・上流検査：[dist/tween.esm.js](../../docs/01/third_party/visual-interaction-rule-research/tweenjs/tween.js/dist/tween.esm.js)、[tween.js/LICENSE](../../docs/01/third_party/visual-interaction-rule-research/tweenjs/tween.js/LICENSE)、[src/tests.ts](../../docs/01/third_party/visual-interaction-rule-research/tweenjs/tween.js/src/tests.ts)、[unit/nodeunitheadless.cjs](../../docs/01/third_party/visual-interaction-rule-research/tweenjs/tween.js/test/unit/nodeunitheadless.cjs)、[tween.js/package.json](../../docs/01/third_party/visual-interaction-rule-research/tweenjs/tween.js/package.json)

### MASK
- 適用：AutotileのcomputeMaskと上下左右4ビット・色groupを固定可視セルへ適合、16形状の描画レイヤーとピース画像・記号保持。
- 採否：bitmask純関数/型・4方向対応のみ移植。TSを既存ビルドに適合、テーマや地形素材は流用しない。
- 既存：`src/app/render/board.mjs`、`src/app/render/effects.mjs`、`src/app/core/board.mjs`
- 固定原本・ライセンス・上流検査：[core/bitmask.ts](../../docs/01/third_party/visual-interaction-rule-research/syropian/autotile/src/core/bitmask.ts)、[core/types.ts](../../docs/01/third_party/visual-interaction-rule-research/syropian/autotile/src/core/types.ts)、[profiles/path-fourWay.ts](../../docs/01/third_party/visual-interaction-rule-research/syropian/autotile/src/profiles/path-fourWay.ts)、[test/autotile.test.ts](../../docs/01/third_party/visual-interaction-rule-research/syropian/autotile/test/autotile.test.ts)、[autotile/LICENSE](../../docs/01/third_party/visual-interaction-rule-research/syropian/autotile/LICENSE)、[autotile/package.json](../../docs/01/third_party/visual-interaction-rule-research/syropian/autotile/package.json)

### FIT
- 適用：object-fit-mathのfitAndPositionから背景 cover/anchor の式を適合、立ち絵/ピースの既存contain維持。背景差替えは既存プレビュー・保存。
- 採否：fitterの型参照のみ、TS純関数の限定利用。fixture 2880件。既存描画を全面置換しない。
- 既存：`src/app/render/fitToBounds.mjs`、`src/app/render/board.mjs`、`src/app/ui/asset-editor.mjs`、`src/app/storage/store.mjs`
- 固定原本・ライセンス・上流検査：[src/fitter.ts](../../docs/01/third_party/visual-interaction-rule-research/nrkn/object-fit-math/src/fitter.ts)、[src/types.ts](../../docs/01/third_party/visual-interaction-rule-research/nrkn/object-fit-math/src/types.ts)、[test/index.ts](../../docs/01/third_party/visual-interaction-rule-research/nrkn/object-fit-math/src/test/index.ts)、[test/fixtures.json](../../docs/01/third_party/visual-interaction-rule-research/nrkn/object-fit-math/src/test/fixtures.json)、[object-fit-math/LICENSE](../../docs/01/third_party/visual-interaction-rule-research/nrkn/object-fit-math/LICENSE)、[object-fit-math/package.json](../../docs/01/third_party/visual-interaction-rule-research/nrkn/object-fit-math/package.json)

### REPLAY
- 適用：採用するのは固定版RLE encode/runsLengthの原理、入力を逐次bounded復号、版/seed/tick/両者入力/状態 hash。ファイル完了/再生を記録と分離。
- 採否：他ゲームのsim/inputビット・mulberry32・FNV整合単独利用なし。RLE純関数部分のTS適合、既存PRNG・正規化SHA256。入力型・上限を既存schemaに接続。
- 既存：`src/app/core/session.mjs`、`src/app/core/random.mjs`、`src/app/core/clock.mjs`、`src/app/input/actions.mjs`、`src/app/storage/schema.mjs`
- 固定原本・ライセンス・上流検査：[src/recording.ts](../../docs/01/third_party/replay-backup-validation-research/m2-md--input-recording-deterministic-replay/src/recording.ts)、[test/recording.test.ts](../../docs/01/third_party/replay-backup-validation-research/m2-md--input-recording-deterministic-replay/test/recording.test.ts)、[test/corruption.test.ts](../../docs/01/third_party/replay-backup-validation-research/m2-md--input-recording-deterministic-replay/test/corruption.test.ts)、[test/divergence.test.ts](../../docs/01/third_party/replay-backup-validation-research/m2-md--input-recording-deterministic-replay/test/divergence.test.ts)、[m2-md--input-recording-deterministic-replay/LICENSE](../../docs/01/third_party/replay-backup-validation-research/m2-md--input-recording-deterministic-replay/LICENSE)、[m2-md--input-recording-deterministic-replay/package.json](../../docs/01/third_party/replay-backup-validation-research/m2-md--input-recording-deterministic-replay/package.json)、[digest/digest.https.any.js](../../docs/01/third_party/runtime-boundary-research/web-platform-tests--wpt/WebCryptoAPI/digest/digest.https.any.js)、[digest/digest_test_data.js](../../docs/01/third_party/runtime-boundary-research/web-platform-tests--wpt/WebCryptoAPI/digest/digest_test_data.js)、[digest/digest.js](../../docs/01/third_party/runtime-boundary-research/web-platform-tests--wpt/WebCryptoAPI/digest/digest.js)

### SAVE
- 適用：既存IDB atomic transaction＋版/schema/ID/容量検査、非圧縮JSON manifest＋Base64バイト。secure-json-parseのproto/constructor拒否・stable-stringifyの順序・base64の厳密境界・SHA256。外部送信なし、失敗時旧状態、ZIP未採用。
- 採否：CJS2本を公開済み関数の限定ESM変換（Buffer無しガード）・UMD同梱、原本/変換SHA保持。JS実行依存なし。復号厳格化は02。ZIP/JTD/Natrixは非採用。
- 既存：`src/app/storage/schema.mjs`、`src/app/storage/store.mjs`、`src/app/storage/migration.mjs`、`src/app/assets/validate.mjs`、`src/app/ui/settings-save.mjs`
- 固定原本・ライセンス・上流検査：[fastify--secure-json-parse/index.js](../../docs/01/third_party/replay-backup-validation-research/fastify--secure-json-parse/index.js)、[test/index.test.js](../../docs/01/third_party/replay-backup-validation-research/fastify--secure-json-parse/test/index.test.js)、[fastify--secure-json-parse/LICENSE](../../docs/01/third_party/replay-backup-validation-research/fastify--secure-json-parse/LICENSE)、[fastify--secure-json-parse/package.json](../../docs/01/third_party/replay-backup-validation-research/fastify--secure-json-parse/package.json)、[epoberezkin--fast-json-stable-stringify/index.js](../../docs/01/third_party/replay-backup-validation-research/epoberezkin--fast-json-stable-stringify/index.js)、[test/nested.js](../../docs/01/third_party/replay-backup-validation-research/epoberezkin--fast-json-stable-stringify/test/nested.js)、[test/cmp.js](../../docs/01/third_party/replay-backup-validation-research/epoberezkin--fast-json-stable-stringify/test/cmp.js)、[epoberezkin--fast-json-stable-stringify/LICENSE](../../docs/01/third_party/replay-backup-validation-research/epoberezkin--fast-json-stable-stringify/LICENSE)、[epoberezkin--fast-json-stable-stringify/package.json](../../docs/01/third_party/replay-backup-validation-research/epoberezkin--fast-json-stable-stringify/package.json)、[feross--base64-js/base64js.min.js](../../docs/01/third_party/replay-backup-validation-research/feross--base64-js/base64js.min.js)、[test/corrupt.js](../../docs/01/third_party/replay-backup-validation-research/feross--base64-js/test/corrupt.js)、[test/convert.js](../../docs/01/third_party/replay-backup-validation-research/feross--base64-js/test/convert.js)、[feross--base64-js/LICENSE](../../docs/01/third_party/replay-backup-validation-research/feross--base64-js/LICENSE)、[feross--base64-js/package.json](../../docs/01/third_party/replay-backup-validation-research/feross--base64-js/package.json)、[digest/digest.js](../../docs/01/third_party/runtime-boundary-research/web-platform-tests--wpt/WebCryptoAPI/digest/digest.js)、[digest/digest_test_data.js](../../docs/01/third_party/runtime-boundary-research/web-platform-tests--wpt/WebCryptoAPI/digest/digest_test_data.js)、[util/helpers.js](../../docs/01/third_party/runtime-boundary-research/web-platform-tests--wpt/WebCryptoAPI/util/helpers.js)

### TUTOR
- 適用：既存FLOW/Sessionの操作・終了イベントを14課題の固定目標、完了ラッチ、世代照合、取消、再試行へ接続。時計は論理tick。
- 採否：完了ラッチ・世代/abortの参考部分だけ使用、DOM overlay・windowタイマーはゲーム論理に非導入、既存部品維持。
- 既存：`src/app/ui/help.mjs`、`src/app/ui/flow.mjs`、`src/app/core/session.mjs`、`src/app/core/clock.mjs`
- 固定原本・ライセンス・上流検査：[tour/completion.ts](../../docs/01/third_party/tutorial-challenge-audio-research/nilbuild--driver.js/packages/driver/src/tour/completion.ts)、[tour/lifecycle.ts](../../docs/01/third_party/tutorial-challenge-audio-research/nilbuild--driver.js/packages/driver/src/tour/lifecycle.ts)、[tour/action-steps.test.ts](../../docs/01/third_party/tutorial-challenge-audio-research/nilbuild--driver.js/packages/driver/tests/tour/action-steps.test.ts)、[tour/lifecycle.test.ts](../../docs/01/third_party/tutorial-challenge-audio-research/nilbuild--driver.js/packages/driver/tests/tour/lifecycle.test.ts)、[tests/utils.ts](../../docs/01/third_party/tutorial-challenge-audio-research/nilbuild--driver.js/packages/driver/tests/utils.ts)、[driver/license](../../docs/01/third_party/tutorial-challenge-audio-research/nilbuild--driver.js/packages/driver/license)、[driver/package.json](../../docs/01/third_party/tutorial-challenge-audio-research/nilbuild--driver.js/packages/driver/package.json)

### DAILY
- 適用：Windowsローカル日付YYYY-MM-DDに固定版を加えた既定seed式、既存xorshift維持。taneのdayKey/日付境界の検証を参照。
- 採否：daily.tsの日付境界の限定参照。UTC既定・mulberry32・React peerを導入しない。
- 既存：`src/app/core/random.mjs`、`src/app/storage/schema.mjs`、`src/app/core/session.mjs`
- 固定原本・ライセンス・上流検査：[src/daily.ts](../../docs/01/third_party/tutorial-challenge-audio-research/johnmorrisdotca--tane/src/daily.ts)、[src/daily.test.ts](../../docs/01/third_party/tutorial-challenge-audio-research/johnmorrisdotca--tane/src/daily.test.ts)、[src/seeds.ts](../../docs/01/third_party/tutorial-challenge-audio-research/johnmorrisdotca--tane/src/seeds.ts)、[src/random.ts](../../docs/01/third_party/tutorial-challenge-audio-research/johnmorrisdotca--tane/src/random.ts)、[johnmorrisdotca--tane/LICENSE](../../docs/01/third_party/tutorial-challenge-audio-research/johnmorrisdotca--tane/LICENSE)、[johnmorrisdotca--tane/package.json](../../docs/01/third_party/tutorial-challenge-audio-research/johnmorrisdotca--tane/package.json)

### STATS
- 適用：固定の実績判定・既存結果イベント・一意recordID、再生や重複イベントは非加算。ネット順位・解放条件なし。
- 採否：比較演算の原本参照＋既存固定条件。汎用式エンジン・遠隔fixture・ユーザー任意式の実行なし。
- 既存：`src/app/core/session.mjs`、`src/app/storage/schema.mjs`、`src/app/storage/store.mjs`、`src/app/ui/screens.mjs`
- 固定原本・ライセンス・上流検査：[jwadhams--json-logic-js/logic.js](../../docs/01/third_party/tutorial-challenge-audio-research/jwadhams--json-logic-js/logic.js)、[jwadhams--json-logic-js/LICENSE](../../docs/01/third_party/tutorial-challenge-audio-research/jwadhams--json-logic-js/LICENSE)、[tests/tests.js](../../docs/01/third_party/tutorial-challenge-audio-research/jwadhams--json-logic-js/tests/tests.js)、[comparison/greaterThanEquals.json](../../docs/01/third_party/tutorial-challenge-audio-research/json-logic--compat-tables/suites/comparison/greaterThanEquals.json)、[comparison/strictEquals.json](../../docs/01/third_party/tutorial-challenge-audio-research/json-logic--compat-tables/suites/comparison/strictEquals.json)、[control/and.json](../../docs/01/third_party/tutorial-challenge-audio-research/json-logic--compat-tables/suites/control/and.json)、[json-logic--compat-tables/LICENSE](../../docs/01/third_party/tutorial-challenge-audio-research/json-logic--compat-tables/LICENSE)

### AUDIO
- 適用：既存Howlerとevent routingを維持、キャラvoice独立、WebAudio 1ch explicit/speakers（L/R平均）と字幕独立イベント。HTML5 fallbackで同等モノラルと断定しない。
- 採否：新規音声エンジンなし。WPTは期待値。mono指定時のHTML5経路の扱いと実音は02合格条件。
- 既存：`src/app/audio/manager.mjs`、`src/app/audio/bgm.mjs`、`src/app/audio/se.mjs`、`src/app/storage/schema.mjs`
- 固定原本・ライセンス・上流検査：[dist/howler.core.min.js](../../docs/01/third_party/howler-2.2.4/dist/howler.core.min.js)、[howler-2.2.4/LICENSE.md](../../docs/01/third_party/howler-2.2.4/LICENSE.md)、[resources/mixing-rules.js](../../docs/01/third_party/tutorial-challenge-audio-research/web-platform-tests--wpt/webaudio/resources/mixing-rules.js)、[the-audionode-interface/audionode-channel-rules.html](../../docs/01/third_party/tutorial-challenge-audio-research/web-platform-tests--wpt/webaudio/the-audio-api/the-audionode-interface/audionode-channel-rules.html)、[the-gainnode-interface/gain-basic.html](../../docs/01/third_party/tutorial-challenge-audio-research/web-platform-tests--wpt/webaudio/the-audio-api/the-gainnode-interface/gain-basic.html)

### WIN
- 適用：既存固定Electron 45.8.0/Packager20.3.1、secure chainpuzzle origin・許可パス・CSP・nodeIntegrationなし。構成ファイル/同梱SHA・Windows検査を維持。
- 採否：既存デスクトップ構成採用維持。upstream yarn.lockとCI npm解決は別。CI lock・配布dev依存とライセンス全閉包は未確定。C++/Chromiumをソースビルドしない。
- 既存：`desktop/main.mjs`、`desktop/content.mjs`、`desktop/package.json`、`scripts/build.mjs`、`scripts/package-desktop.mjs`、`.github/workflows/02-l-cross-engine.yml`
- 固定原本・ライセンス・上流検査：[electron--packager/LICENSE](../../docs/01/third_party/runtime-boundary-research/electron--packager/LICENSE)、[electron--packager/package.json](../../docs/01/third_party/runtime-boundary-research/electron--packager/package.json)、[electron--packager/yarn.lock](../../docs/01/third_party/runtime-boundary-research/electron--packager/yarn.lock)、[src/packager.ts](../../docs/01/third_party/runtime-boundary-research/electron--packager/src/packager.ts)、[src/win32.ts](../../docs/01/third_party/runtime-boundary-research/electron--packager/src/win32.ts)、[src/platform.ts](../../docs/01/third_party/runtime-boundary-research/electron--packager/src/platform.ts)、[test/packager.spec.ts](../../docs/01/third_party/runtime-boundary-research/electron--packager/test/packager.spec.ts)、[electron--electron/LICENSE](../../docs/01/third_party/runtime-boundary-research/electron--electron/LICENSE)、[api/protocol.md](../../docs/01/third_party/runtime-boundary-research/electron--electron/docs/api/protocol.md)、[tutorial/security.md](../../docs/01/third_party/runtime-boundary-research/electron--electron/docs/tutorial/security.md)、[api/electron_api_protocol.cc](../../docs/01/third_party/runtime-boundary-research/electron--electron/shell/browser/api/electron_api_protocol.cc)、[spec/api-protocol.spec.ts](../../docs/01/third_party/runtime-boundary-research/electron--electron/spec/api-protocol.spec.ts)


## 全93 IDの対応
| ID | 機能 | 採否・範囲 | 参照する部品（上記）／旧参照群 |
|---|---|---|---|
| RULE-001 | 盤面 | 02必須 | —／旧02-B |
| RULE-002 | 組ぷよ | 02必須 | DAILY／旧02-B |
| RULE-003 | 操作状態 | 02必須 | CPU／旧02-B |
| RULE-004 | 消去 | 02必須 | FUSION／旧02-B |
| RULE-005 | 連鎖 | 02必須 | FUSION／旧02-B |
| RULE-006 | 得点 | 02必須 | ATTACK・FUSION／旧02-B |
| RULE-007 | ゲーム状態 | 02必須 | NAV・REPLAY／旧02-C |
| RULE-008 | 難易度 | 採用 | CPU・TUTOR／旧02-C |
| RULE-009 | モード | 採用 | NAV・TUTOR・DAILY／旧02-D |
| RULE-010 | 対戦 | 部分採用 | CPU・ATTACK・ABILITY・FUSION／旧02-B |
| UI-011 | タイトル | 02必須 | ANIM・NAV・FIT／旧02-D |
| UI-012 | ゲーム画面 | 02必須 | CPU・ANIM・MASK／旧02-E |
| UI-013 | ゲーム結果 | 02必須 | STATS・REPLAY・NAV／旧02-D |
| UI-014 | 設定画面 | 02必須 | SAVE・NAV／旧02-D |
| UI-015 | 説明画面 | 02必須 | TUTOR・NAV／旧02-D |
| UI-016 | エラー画面 | 02必須 | SAVE／旧02-D |
| UI-017 | アクセシビリティ | 02必須 | ANIM・NAV・AUDIO／旧02-D |
| UI-018 | 多言語 | 対象外 | — |
| AUDIO-019 | 連鎖別SE | 02必須 | AUDIO／旧02-F |
| AUDIO-020 | SE管理 | 02必須 | AUDIO／旧02-F |
| AUDIO-021 | SE差し替え | 02必須 | SAVE・AUDIO／旧02-H |
| AUDIO-022 | 高連鎖時 | 02必須 | AUDIO／旧02-F |
| AUDIO-023 | 多重再生 | 02必須 | AUDIO／旧02-F |
| AUDIO-024 | BGM | 02必須 | AUDIO／旧02-G |
| AUDIO-025 | BGM差し替え | 02必須 | AUDIO・SAVE／旧02-G |
| AUDIO-026 | 音量 | 02必須 | AUDIO・SAVE／旧02-G |
| AUDIO-027 | 自動再生制限 | 02必須 | AUDIO／旧02-F |
| AUDIO-028 | ファイル検証 | 02必須 | SAVE・AUDIO／旧02-H |
| AUDIO-029 | ボイス | 採用 | AUDIO／旧02-F |
| IMG-030 | 色別ぷよ | 02必須 | MASK・SAVE／旧02-H |
| IMG-031 | 状態別ぷよ | 02必須 | MASK・FUSION／旧02-E |
| IMG-032 | 画像品質 | 02必須 | FIT／旧02-E |
| IMG-033 | 画像エラー | 02必須 | SAVE・FIT／旧02-H |
| IMG-034 | タイトル素材 | 02必須 | ANIM・FIT・NAV／旧02-D |
| IMG-035 | 演出素材 | 02必須 | ANIM・MASK／旧02-E |
| IMG-036 | 一括テーマ | 採用 | SAVE・FIT／旧02-H |
| IMG-037 | ユーザー背景 | 採用 | FIT・SAVE／旧02-E |
| INPUT-038 | PC操作 | 02必須 | NAV／旧02-C |
| INPUT-039 | キー設定 | 02必須 | NAV・SAVE／旧02-C |
| INPUT-040 | 連続入力 | 02必須 | CPU／旧02-C |
| INPUT-041 | フォーカス | 02必須 | NAV／旧02-D |
| INPUT-042 | スマホ操作 | 対象外 | — |
| INPUT-043 | ゲームパッド | 02必須 | NAV／旧02-J |
| SET-044 | 設定保存 | 02必須 | SAVE・STATS／旧02-I |
| SET-045 | 画像・音声保存 | 02必須 | SAVE／旧02-I |
| SET-046 | 破損時復旧 | 02必須 | SAVE／旧02-I |
| SET-047 | 設定輸出入 | 採用 | SAVE／旧02-I |
| SET-048 | 個人データ | 02必須 | SAVE・WIN／旧02-I |
| TEST-049 | 盤面テスト | 02必須 | CPU・FUSION・ATTACK／旧02-L |
| TEST-050 | 表示テスト | 02必須 | ANIM・FIT・NAV・MASK／旧02-L |
| TEST-051 | 音声テスト | 02必須 | AUDIO／旧02-L |
| TEST-052 | 差し替えテスト | 02必須 | SAVE・FIT／旧02-L |
| TEST-053 | 操作テスト | 02必須 | CPU・NAV／旧02-L |
| TEST-054 | 障害系テスト | 02必須 | SAVE・WIN／旧02-L |
| TEST-055 | 回帰テスト | 02必須 | WIN・CPU・SAVE・ANIM・AUDIO／旧02-L |
| SHIP-056 | 公開方式 | 02必須 | WIN |
| SHIP-057 | 権利 | 02必須 | WIN |
| SHIP-058 | 操作マニュアル | 02必須 | NAV・WIN |
| SHIP-059 | 無料運用 | 02必須 | WIN |
| PLAN-060 | 02詳細ロードマップ | 02必須 | —／資料・後続ゲート |
| PLAN-061 | 01証拠と照合 | 02必須 | —／資料・後続ゲート |
| A-F01 | CPU対戦・対戦用進行 | 必須 | CPU・ATTACK・NAV |
| A-F02 | モード選択・対戦準備 | 必須 | NAV |
| A-F03 | 対戦妨害・攻撃管理 | 必須範囲 | ATTACK・CPU |
| A-F04 | 複数キャラ選択と情報 | 必須 | NAV・ANIM |
| A-F05 | キャラごとの固有表現 | 必須 | ANIM・AUDIO |
| A-F06 | タイトルの動的演出 | 必須 | ANIM・FIT・AUDIO |
| A-F07 | ピース同色接続・動き | 必須 | MASK・ANIM |
| A-F08 | 全画面の背景・デザイン | 必須 | FIT・ANIM・NAV |
| A-F09 | 全イベント演出・プレイヤー対CPU HUD | 必須 | CPU・ANIM・AUDIO・NAV |
| A-F10 | 対戦・キャラ設定とセーブ | 必須範囲 | SAVE・STATS |
| A-F11 | ローカル2人対戦 | 対象外（ユーザー明示削除） | — |
| A-F12 | 連鎖・初心者練習／対話型チュートリアル | 採用（ユーザー承認） | TUTOR・CPU |
| A-F13 | 時間制限・手数制限・スコア競争 | 採用（ユーザー承認） | TUTOR・STATS |
| A-F14 | キャラ別ストーリー・勝ち抜き・ラウンド戦 | 採用（ユーザー承認） | CPU・NAV・TUTOR・SAVE |
| A-F15 | 速度・色数・アシスト切替 | 採用（ユーザー承認） | CPU・FUSION・TUTOR |
| A-F16 | 動的難度調整・キャラ別CPU戦術 | 採用（ユーザー承認） | CPU・ABILITY・TUTOR |
| A-F17 | キャラ固有の特殊能力 | 必須（ユーザー明示） | ABILITY・ATTACK・CPU |
| A-F18 | ボイス、字幕、キャラ別音楽 | 採用（ユーザー承認） | AUDIO・ANIM |
| A-F19 | 背景停止・演出軽減・情報アクセシビリティ | 既存必須拡張 | ANIM・NAV・AUDIO |
| A-F20 | ステージ／背景選択、キャラ・外観テーマ差し替え | 採用（ユーザー承認） | FIT・SAVE・ANIM |
| A-F21 | 問題エディタ・自作問題共有コード | 採用（ユーザー承認） | FUSION・CPU・SAVE |
| A-F22 | 日替わり課題・同一seed挑戦 | 採用（ユーザー承認） | DAILY・REPLAY |
| A-F23 | リプレイ・戦績／統計・記録比較 | 採用（ユーザー承認） | REPLAY・STATS・SAVE |
| A-F24 | オンライン対戦・ルーム・オンラインランキング | 対象外（ユーザー明示） | — |
| A-F25 | 協力・チーム・大会・特殊ルール | 採用（部分除外確定） | FUSION・ABILITY・CPU |
| A-F26 | 保存データ・素材・設定の輸出入/バックアップ | 採用（ユーザー承認） | SAVE・REPLAY |
| A-F27 | サウンドのモノラル／個別音量・字幕細分化 | 採用（ユーザー承認） | AUDIO・SAVE |
| A-F28 | キャラクターランダム/前回選択（お気に入り対象外） | 採用（部分除外確定） | NAV・SAVE・DAILY |
| A-F29 | 多言語・実績・アンロック要素 | 採用（部分除外確定） | STATS・SAVE |
| A-F30 | 失敗後の中途再開／即時再戦・同条件再挑戦 | 採用（部分除外確定） | REPLAY・SAVE・CPU |
| A-F31 | 安全な設定復帰とディスプレイ・入力確認 | 既存必須拡張 | SAVE・NAV・WIN |
| A-F32 | 論理セルの新規合体ルール | 必須（ユーザー明示） | FUSION・ABILITY・ATTACK・MASK |

旧参照群は[旧選択コード原本とライセンス](CODE_DEPENDENCY_FINAL_20261216.md)の固定参照群番号であり、現行02の順番・作業IDを確定したものではない。02-Kの旧モード非採用/02-Mの旧Pages公開の指示は適用しない。

## Windows開発依存の未確定事項（実際の現行コード）
`.github/workflows/02-a-smoke.yml`：`npm install --no-save --no-package-lock typescript@5.8.3`。02-l-cross-engine.yml Windowsジョブ：`npm install --save-exact --save-dev typescript@5.8.3 @electron/packager@20.3.1`、他ジョブ：`npm install --no-save --no-package-lock playwright@1.57.0`。現行mainにはルート/desktopのnpm lock原本なし。上流Packager [v20.3.1](https://github.com/electron/packager/tree/58238ab4de7d15970b221c6a2bc4abfcf112b66a) のpackage.jsonはsemantic-release前の `0.0.0-development`、yarn.lockには17直接依存全ての版指定が存在。次表は**上流Yarn解決**であり、現行CIの実際のnpm解決と同一と主張しない。

| 依存 | upstream指定 | upstream lock版 |
|---|---|---|
| @electron-internal/extract-zip | ^1.0.1 | 1.0.1 |
| @electron/asar | ^4.0.1 | 4.0.1 |
| @electron/get | ^5.0.0 | 5.0.0 |
| @electron/notarize | ^3.1.0 | 3.1.0 |
| @electron/osx-sign | ^2.2.0 | 2.2.0 |
| @electron/universal | ^3.0.1 | 3.0.1 |
| @electron/windows-sign | ^2.0.2 | 2.0.2 |
| @malept/cross-spawn-promise | ^2.0.0 | 2.0.0 |
| debug | ^4.4.1 | 4.4.1 |
| filenamify | ^6.0.0 | 6.0.0 |
| galactus | ^2.0.2 | 2.0.2 |
| graceful-fs | ^4.2.11 | 4.2.11 |
| junk | ^4.0.1 | 4.0.1 |
| plist | ^3.1.0 | 3.1.0 |
| resedit | ^2.0.3 | 2.0.3 |
| semver | ^7.7.2 | 7.7.2 |
| yargs-parser | ^22.0.0 | 22.0.0 |

Electron [v45.8.0](https://github.com/electron/electron/tree/b1dad2fdbb528576588ece01aacefa587c9858b1)のprotocol実装・docs・specを固定。既存の `chainpuzzle://local/puyopuyo/` secure origin・CSP・path allowlist・nodeIntegration無効を維持。WPTのworker構造化メッセージ、終了処理、WebCrypto SHA-256 expected vectorを追加。WPT共通LICENSE/harness 3点は既有同一版を使用。選んだElectron/Packager試験は比較資料、全fixture/テストrunnerを移植せず既存Windows検査を用いる。公開版の利用権利はソースMIT/BSD-2-Clause及び実行ファイルに同梱されるChromium通知の別管理。上流ソースの全開発依存を製品依存と扱わない。

## 外部原典の比較
- [Electron security](https://www.electronjs.org/docs/latest/tutorial/security)・[MDN Worker postMessage](https://developer.mozilla.org/en-US/docs/Web/API/Worker/postMessage)・[MDN Web Workers](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API/Using_web_workers)・[MDN digest](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/digest)・[WPTテスト原本](https://github.com/web-platform-tests/wpt/tree/22ab5a1c4d0ae93c95b10c251a0192f6c8930cc8)。Workerは固定展開予算と論理tickの比較用。初期選定は決定的な分割処理、Windows実機でのCPU時間/フレーム予算の受入は02。SHA256は破損検知、署名/真正性保証なし、入力全体がメモリに入る前提に注意。

## 合否と次作業
対応表：93/93（不足行0、存在しないコード・検査パス0）。4 IDは除外確認のみ。15部品の既存/公開原本/検査を結び付け、比較候補の不要なライブラリ・権利疑義・ネット依存を選定外に明示。**01-B未合格**：Windows開発依存の現行CI npm解決と権利台帳の固定が残る。上流Yarn lockは取得済み。新規選定部分は02での限定変換・既存接続の条件を維持し、原本/直接依存を最終照合。製品/既存検査およびロードマップ無変更、01-C以降停止。


## 2026-12-18｜01-B 最終資料判定（旧未合格記録の更新）
[実CI依存・公開原本・権利・適用境界と最終照合](BUILD_DEPENDENCY_CLOSURE_20261218.md)。成功ビルド実lock50/50、配布tarball53/53 SHA512とライセンス一致、Windows Playwright再生成lock必須2/任意非Windows1、両lock dry-run成功。Node・FFmpeg・Electron/Chromium通知を保存。既存577/577、旧66/66、アンカー58/58、選定113/113一致、93 IDの未対応0。01-B資料合格（保存後照合で確定）、製品・CI・既存試験の変更/実行なし。次は01-C。旧ブラウザ配布・非採用CPU等は現行条件ではない。