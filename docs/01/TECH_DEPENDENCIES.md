# 01-B 採用コード・依存・権利一覧（確定設計、2026-12-16）

**現行対象の変更（2026-12-17・ユーザー確認済み）：Windows 11 x64用デスクトップ `.exe`。外部ブラウザ（Safari/WebKit・Chrome/Edge/Firefox）とMacは製品対応・必須検証対象外。既存のゲーム本体と固定素材・保存・操作をElectron同梱Chromiumで利用する。旧PCブラウザ/GitHub Pagesの採用記録・実行証拠は履歴として保持し、現行配布/検査の指示として使用しない。現行仕様は [WINDOWS_DESKTOP_TARGET](../02/WINDOWS_DESKTOP_TARGET.md) を優先。**
以下の2026-12-16ブラウザ/Pages関連表・旧実績は歴史資料。現行Windows exeの検査・配布条件は上記仕様を使用し、旧基準の機能・数値・試験回数は維持する。

**現行対象（2026-12-16 ユーザー明示）：PCゲームのみ。スマホ・タブレット・タッチ専用操作は非採用。従来のPCブラウザ、キーボード・マウスによる設定、PC表示・アクセシビリティを維持。過去のスマホ関連の記述・研究結果は履歴であり現行の採用・合格条件ではない。**

本表は採用方式の確定。ゲーム実装・ブラウザ永続化の合格証明ではない。全原本は01資料として保持。独自ロジックの新規全面実装を避け、次の上流部品を優先利用する。01-Aの仕様が上流仕様と違う箇所は変更箇所を明記して02の既存テストで検証する。

| 責務 | 採用元と固定版 | 取得位置／利用範囲 | 権利・実行依存 |
|---|---|---|---|
| 盤面・連結・同時消去 | [HJOW/puyow 0.4.137](https://github.com/HJOW/puyow/tree/c9779394bdf607d4c8c32136b8dda4111fd9e4f6) | [selected-functions.js.txt](third_party/puyow-tech-research/selected-functions.js.txt)、findExplosionGroupsOnBoard（原本6310–6340行）、色と方向定数。13行×6列の唯一の盤面、下向き座標と上流の上下反転を接続。元の25行設定を製品へ移さない。 | Apache-2.0 [LICENSE](third_party/puyow-tech-research/LICENSE)、Copyright 2026 HJOW・変更告知保持。原本NOTICEの指定パス404、既存通知保持。外部依存なし。 |
| 重力・得点 | [puyonexus/puyosim 4.3.0](https://github.com/puyonexus/puyosim/tree/7f009eb6419bb41be5232e016ca3f59081dffe8a) | [simulator.js](third_party/puyosim-tech-research/resources/scripts/simulator.js) のdropPuyo（758–779行）とclearBonus内部関数（622–656行付近、識別子で特定）。Field adapter、消去群単位、純色のみ。付随妨害・特殊得点・UI除外。 | MIT [LICENSE](third_party/puyosim-tech-research/LICENSE)、Nick Woronekin 2017。jQuery・PHP等は不採用、抽出部品にruntime依存なし。 |
| 移動・回転・固定・入力時計 | [puyoai/puyoai](https://github.com/puyoai/puyoai/tree/575068dffab021cd42b0178699d480a743ca4e1f) | [kumipuyo_moving_state.cc](third_party/puyoai-rule-research/src/core/kumipuyo_moving_state.cc)、同.h、[kumipuyo_pos.h](third_party/puyoai-rule-research/src/core/kumipuyo_pos.h)、frame.h、key_set.h、既存16テスト定義。回転の分岐・壁床補正・接地状態の構造をJSへ移植する設計。座標、入力順、待機、固定条件等はRULE_SPECに適合させる。PuyoWの即反転・25行を流用しない。 | MIT [LICENSE](third_party/puyoai-rule-research/LICENSE)。C++/glog/gtestは製品runtimeに導入しない。移植は02、C++原本実行未実施。 |
| ゲーム進行・乱数 | RULE_SPEC.md、puyoai moving state・sergiss updateの比較、01-A既存検査データ | 01-Aの確定状態機械・整数時計・xorshift32の参照実装を利用。入力順、落下加点、安全整数、全消し通知等の固有差だけ制作する。既存参照モデルは完成エンジンではない。 | 既存プロジェクトの参照データ、上流利用部分はMIT通知。 |
| 描画・入力・画面 | [sergiss/puyo-puyo](https://github.com/sergiss/puyo-puyo/tree/443137de379cb29f46b3c10c69c7d9f4b0a989e8) の [game.js](third_party/sergiss-grid/reference/resources/js/game.js) のrender・keydown/keyup・rAF接続、pair.jsの描画部分 | HTML/CSS/DOM、Canvas 2D drawImage、File/Blob/URL、Image.decode、KeyboardEvent/PointerEvent、rAF。セルの色IDと画像を分離。元の楕円描画を画像描画へ適合。元ゲームの可変dt、CPU、回転、Grid実装は製品へ重複導入しない。PCキーボードとマウスによるメニュー/設定を対象とする。タッチゲーム操作は非採用。Gamepad APIによるPCコントローラー対応を必須とし、公開コードと採用版は01-Bで追加選定する。 | MIT [LICENSE](third_party/sergiss-grid/LICENSE)、Sergio S. 2021。ブラウザ標準API。 |
| SE・BGM | [howler.js v2.2.4](https://github.com/goldfire/howler.js/tree/v2.2.4) | [howler.core.js](third_party/howler-2.2.4/src/howler.core.js)、Blob URL＋format明示、19個独立Howl、BGM別Howl、load/play error、stop/unload、音量・ループ。ローカル配布。 | MIT [LICENSE.md](third_party/howler-2.2.4/LICENSE.md)、runtime追加npm依存0、音源同梱なし。 |
| 設定・素材・記録 | [idb-keyval v6.3.0](https://github.com/jakearchibald/idb-keyval/tree/v6.3.0) | [src/index.ts](third_party/idb-keyval-6.3.0/src/index.ts)、createStore/getMany/setMany/update。専用同一DBのstoreにBlobと設定を保存し、atomic max更新。02で固定版ソースをTypeScript 5.8.3でES moduleへ変換、または同版公式distとの一致を検査して利用。容量・例外・再起動は後続検査。 | Apache-2.0 [LICENCE](third_party/idb-keyval-6.3.0/LICENCE)、runtime追加npm依存0。 |
| ファイルプレビュー・輸出入 | 標準File、Blob、URL、Image.decode、JSON.parse/stringify、上記Howler/IndexedDB | ローカル選択→型・容量・復号検査→プレビュー→適用・保存。輸出入機能そのものの採否と形式は01-D。ファイル送信なし、URL寿命は利用中保持し解放。 | 標準Web API。外部サービス不要。 |
| 配信・テスト | GitHub Pages 静的HTML/CSS/JS、Node.js 22.16.0、TypeScript 5.8.3、Playwright 1.57.0（Python版）、Chromium 144.0.7559.96（今回実測） | node:test、既存期待値、Playwright＋対応端末。相対URL、runtime CDN/外部サーバなし。起動済みのゲーム内ファイル読込はローカル、再起動時の完全オフラインPWAは未指定のため採用しない。公開条件・対応端末の確定は01-E、公開設定未変更。 | Node/TypeScript/Playwrightの公開ライセンスに従う。開発用と製品依存を分離。追加契約なし。 |

## 依存の整理
- 製品に同梱する外部JSライブラリ2件：Howler、idb-keyval。いずれもライブラリ自体のruntime npm dependenciesなし。上流から抽出・移植するルール部品・描画部分は別のライセンス通知を保持する。
- Phaser全体、Faller有料拡張、PuyoSim全体、PuyoW全体、sergiss Gridの重複導入、C++実行環境、PHP、SQLite、ONNX、オンライン対戦、AI、外部CDNは不採用。元コードと比較証拠は保持。
- howlerの公開最新版表示2.2.4（2023-09）、idb-keyval 6.3.0。保守上の注意：Howlerの更新間隔が長い、idb-keyvalはSECURITY.md未設置。公開検索で特定の直接脆弱性を発見しなかったことは脆弱性ゼロの証明でない。02で固定版の依存・公開アドバイザリを再確認し、採用外ビルド依存は同梱しない。
- コードと画像・音声・フォント・チェーン集を別扱い。元ゲームの付属素材はすべて採用外。01-Cで独立に権利を確定する。ライセンス通知を保持し、Apache-2.0の変更ファイルには変更告知を付ける。

## 参照資料（2026-12-16確認）
- https://github.com/goldfire/howler.js/releases 、https://www.npmjs.com/package/howler 、https://intel.aikido.dev/packages/npm/howler
- https://github.com/jakearchibald/idb-keyval 、https://www.npmjs.com/package/idb-keyval 、https://security.snyk.io/package/npm/idb-keyval 、https://github.com/jakearchibald/idb-keyval/security
- https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API 、https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API/Using_the_Gamepad_API 、https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawImage 、https://developer.mozilla.org/en-US/docs/Web/API/URL/createObjectURL_static
- https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site
- [比較台帳](CODE_AND_TECH_RESEARCH.md)、[追加実測](test_data/tech-library-contract-probe-20261216.json)、[前回の組合せ検査](test_data/combined-upstream-tech-probe-20261216.json)。

## 実証の境界
採用版・取得位置・利用範囲・変更点・依存・権利を確定した。回転移植・全状態統合・音声実聴取・実機操作・永続化はまだ実装・製品検証していない。原本の不適合を合格扱いしない。01-D/Eと02に対応する既存合格条件を維持する。


**2026-12-16 追記：ユーザー指定によりPCコントローラー対応を必須とする。キーボードを維持、スマホ・タブレット専用操作は非採用。旧ゲームパッド非採用判断は履歴であり現行の合格条件ではない。**


### PCゲームパッド追加部品候補（2026-12-16、最終確定前）
- [gamepad-manager固定版](https://github.com/gkjohnson/gamepad-manager/tree/f36a0253c5d3e13403000d2b618752936f05ffc3)：[MIT LICENSE](third_party/gamepad-manager-research/LICENSE)、[Controller.js](third_party/gamepad-manager-research/src/core/Controller.js)、[GamepadController.js](third_party/gamepad-manager-research/src/core/GamepadController.js)、[EventDispatcher.js](third_party/gamepad-manager-research/src/core/EventDispatcher.js)。Controller._setButtonは押下0.5・解除0.4（等号は保持）、GamepadController.updateはradial deadzone 0.1で再スケールして軸をデジタル化、disconnectで全ボタン/軸解除、非標準mappingは番号付き名称。既存01-Aルール・01-D閾値を上書きしない。ControllerManagerはgetGamepads例外処理なし、再接続同フレームにupdateするため中立待ちなし、同型機識別、短いボタン/軸配列、NaN対策は02-J。上流テストファイルは固定treeに見当たらず未実行。タグv0.0.1とpackage.json 0.0.0に版差あり、コミットを正本とする。coreはローカルimportのみ、threeは任意peer、モデル/振動は非採用。 新規runtimeパッケージ導入なし。既存のゲームパッド研究・採用基盤を維持。


### 保存移行追加部品候補（2026-12-16）
- [idb-migrate 0.1.0固定版](https://github.com/browser-storage-com/idb-migrate/tree/2e584c83923c367e46d4425a287385aeb70c0461)：[MIT LICENSE](third_party/idb-migrate-research/LICENSE)、[migrate.ts](third_party/idb-migrate-research/src/migrate.ts)、[context.ts](third_party/idb-migrate-research/src/context.ts)、[rollback.test.mjs](third_party/idb-migrate-research/test/rollback.test.mjs)。idb-migrate 0.1.0 MIT、Node>=18、runtime npm依存なし、TypeScriptソース。versionchange単一transaction、昇順移行、同一transactionのcursor更新、失敗時abort、エラー識別。既存idb-keyvalと38素材ID・revision・epoch・v0/v1仕様を維持。追加ライブラリ・内部log storeの採用なし。onblockedでrejectするが後続onsuccess/upgradeの抑止・closeなし、versionchangeで他接続を閉じる処理なし、任意外部awaitはtransaction終了を招くため一括採用不可。上流rollback/backfillはfake-indexeddbによる模擬試験定義、実行なし。quota/SecurityError/遅延応答・将来版・複数タブ実機は02-I/L。 新規runtimeパッケージ導入なし。


## 01-B再収集後の確定採否（2026-12-16、現行正本）
[確定採否・原本照合台帳](TECH_RESELECTION_FINAL_20261216.json) を最新正本とする。既存の基本構成を維持し、各機能の利用元・固定版・部品範囲・権利・制約を確定した。表に選定されていない原本は比較・履歴のみで製品非採用。既存後続仕様と製品検証条件を変更しない。

| 02対応 | 採用方式 | 利用範囲・非採用 | 02への制約 |
|---|---|---|---|
| 02-A | Howler 2.2.4 + idb-keyval 6.3.0 | ローカル同梱。ES modules、Canvas、DOM。Phaser全体・有料Faller・CDN非採用。 | 固定版の通知を保持。実起動・変換は02。 |
| 02-B | PuyoW連結、PuyoSim重力・得点、puyoai移動・回転・接地 | 既存確定ルールの差分のみ適合。sergiss Gridと重複導入しない。 | 既存18盤面・係数32一致、PuyoW回転3/6不一致。C++をJSに移植、座標・隠し段・接地を02で検証。 |
| 02-C | Canvas Arcade入力部品 + 01-A固定整数時計 | input.tsの押下/解放/clearを優先参照、既存01-A時刻割当てを維持。Natrix時計は比較のみ。 | 既存入力研究1009/1009、上流単独の時刻割当て不可。停止・実ブラウザ統合は02。 |
| 02-D | DOM画面状態・メニュー、ネイティブdialog | NEON-RUSHのMenu/GameStateの該当分岐のみ参照、focus-trap/tabbableはフォーカス処理の参照、全依存導入なし。 | NEON-RUSH固有importは使用しない。dialog基礎4/5の記録、Tab循環・状態統合は02。 |
| 02-E | sergiss Canvas描画 + FilePond fitToBounds + Jeweled Tween/粒子 | 色ID別画像、描画補間・寿命・プール処理のみ参照。付属画像とゲーム固有ルール非採用。 | 負dt/乱数分離/停止・縦横比は02。上流演出未実行。 |
| 02-F | Howler 2.2.4 + PuyoW音声仕様参照 | 19段別のHowl、標準/無音/カスタム、同時発音・優先順位は01-C仕様に接続。 | 既存非再生契約7/7。実音と連鎖同期は02。上流音声資産を使わない。 |
| 02-G | Howler 2.2.4 | BGM別Howl、ループ・アンロック・停止・音量。Web Audio/HTMLAudioElementの差異はHowlerの既存処理を利用。 | 実ブラウザ再生・画面遷移は02。NEON-RUSH音生成は比較のみ。 |
| 02-H | 標準File/Blob/URL + PNG・WAV・MP3・Oggの選択部品 | png-tools構造/CRC、audiojs WAV、audiobox frame header、ts-audio ogg page、FilePond fitToBoundsを部品参照。最終復号はブラウザ標準、異常時拒否・旧素材維持。 | 既存MP3厳格試作11/11・Ogg18/18は履歴。完全検証・URL解放・rollbackは02。file-preview権利通知未確認、codec-parser LGPL、WASM依存未解決、music-metadata部分取得は非採用。 |
| 02-I | idb-keyval 6.3.0 + IndexedDB + idb-migrate移行部品 | 既存38素材IDとrevision/epoch保持。idb-migrateのabort/cursor処理参照、log store追加・全ライブラリ導入なし。 | 既存模擬4/4。実DB未成功。blocked遅延・quota・移行は02。 |
| 02-J | Gamepad API + gamepad-manager軸、web-gamepad-starter入力、bind-manager割当、gamepad-rumble-kit中立待ち | 既存キーボード維持。Controller._setButton・GamepadController軸、starter OR/edge、bind-manager設定・profile、rumble-kit中立待ちだけを利用。振動・3Dモデル・未知mappingの自動解釈は非採用。 | 全Manager無変更導入不可。例外拒否、切断中立、実機、閾値は01-D/02既存条件維持。API標準mappingはMDN原典。 |
| 02-K | 追加モード非採用 | MODE_SCOPEの既定を維持。 | 非採用機能混入防止。 |
| 02-L | 既存期待データ・node:test・Playwright + 上流テスト参照 | PuyoW、Canvas Arcade、Jeweled、idb-migrate、puyoai等の保存テストを参照。上流テスト環境は製品に導入しない。 | 実行は02。WPTは既存参照、権利通知保持。 |
| 02-M | 静的GitHub Pages手動公開 | gh-pages include/excludeと静的配布テストを参照のみ。npm自動deployは採用しない。 | 既存HTTP試験6/6の記録。公開・実製品distは02/03。 |

01-B調査・選定合格、02未着手。次は01-C。原本台帳283/283と対応参照70/70をtree照合、今回製品試験0件。


## 2026-12-18｜01-B 最終資料判定（旧未合格記録の更新）
[実CI依存・公開原本・権利・適用境界と最終照合](BUILD_DEPENDENCY_CLOSURE_20261218.md)。成功ビルド実lock50/50、配布tarball53/53 SHA512とライセンス一致、Windows Playwright再生成lock必須2/任意非Windows1、両lock dry-run成功。Node・FFmpeg・Electron/Chromium通知を保存。既存577/577、旧66/66、アンカー58/58、選定113/113一致、93 IDの未対応0。01-B資料合格（保存後照合で確定）、製品・CI・既存試験の変更/実行なし。次は01-C。旧ブラウザ配布・非採用CPU等は現行条件ではない。
