# 01-B 公開実装と技術の実コード調査（第1回）

**2026-12-18 最新ユーザー指示（以前の承認より優先）：「ローカル大会　キャラのお気に入り　ローカル2人対戦　削除」。** A-F11ローカル2人対戦は全体対象外、A-F25ローカル大会・対戦表/参加者交代は対象外（必須A-F17特殊能力・A-F32論理合体は維持）、A-F28お気に入り登録/表示/保存は対象外（ランダム選択・前回キャラ・全員初期使用可は維持）。対戦はプレイヤー対CPUのみ、従来の一人用・CPUストーリー/勝ち抜き/単戦/2先/再戦、CPUとプレイヤーの二盤面、PCゲームパッド操作、リプレイ/戦績/実績/バックアップ等の残存採用機能は維持する。以前のオンライン/LAN/協力/チーム/同時3人以上/多言語/解放条件/対戦途中終了後復元の除外も維持。追加32ID＝必須14＋残存採用16（部分除外4ID、8機能）＋全体対象外2（A-F11/A-F24）、合計93追跡ID・旧61ID維持。採否未決定0。削除対象の実装、UI、保存項目、素材、追加コード収集・製品としての肯定検査を行わない。非採用確認のみ行う。既存公開原本・履歴・検査IDは削除せず対象外として管理。01-Aの承認範囲の差分を反映、01-Bの残存採用機能調査を継続。


**2026-12-17 現行再監査：この本文の01-B合格、02-K追加モード非採用、02-M Pages公開等は旧範囲の履歴。現行はWindows 11 x64 .exe、CPU対戦・固有能力・新規論理合体・キャラ選択/個性・タイトル動的演出・全背景を含む。01-A未合格のため01-Bは正式未着手。更新済み[ロードマップ](../../ROADMAP_01.md)と[STATUS](STATUS.md)を優先。**

**現行対象（2026-12-16 ユーザー明示）：PCゲームのみ。スマホ・タブレット・タッチ専用操作は非採用。従来のPCブラウザ、キーボード・マウスによる設定、PC表示・アクセシビリティを維持。過去のスマホ関連の記述・研究結果は履歴であり現行の採用・合格条件ではない。**

調査日：2026-12-16。取得手段：GitHub接続経由でルート一覧・README・LICENSE・実ソースを取得。コードの動作検証は**未実施**。サイト上の紹介と実ファイルを分けて記録。

## 候補比較

| 候補 / 検査した基準コミット | 取得した実物 | 権利確認 | 確認できた機能 | 未確認・制約 | 現在の採否 |
|---|---|---|---|---|---|
| [sergiss/puyo-puyo](https://github.com/sergiss/puyo-puyo) / `443137de379cb29f46b3c10c69c7d9f4b0a989e8` | LICENSE、index.html、resources/js/grid.js, game.js, pair.js、README | ルートLICENSEにMIT（Copyright 2021 Sergio S.）。再利用時は著作権とライセンス表示が必要。**ゲーム名・付属グラフィック・その他素材の権利は別途確認** | Canvas描画、組移動・回転、盤面、接続消去、スコア、CPUチェック。game.js で `grid.clearList` ・ `score += list.length` を確認 | ユーザー音源/ぷよ画像の差し替え、連鎖別SE、タイトル、設定永続化は確認できず。現状の点数計算では要件未充足 | **有力比較候補／採用未確定** |
| [shjang1007/puyo-puyo](https://github.com/shjang1007/puyo-puyo) / `6814ab86f156e4a7bba46442b924e02c56288f9e` | README、lib/board.js、lib/game.js、libファイル一覧 | 取得したルート一覧にLICENSEなし。**権利付与を確認できないためコードを複製・流用しない** | 6×12盤、BFS連結、Canvas描画、音楽再生、キーボード移動回転・落下を実コードで確認 | board.js の `clearPuyos()` が `forEach` 中の配列を削除する実装。動的ループとゲーム状態の安全性は要検証。画像/音の自由な差し替え未確認 | **構造比較のみ・流用不可（現時点）** |
| [kamoi-kenichi/lumapuyo](https://github.com/kamoi-kenichi/lumapuyo) / `7dff27531424d9a6cdf8f474783f7183b9134044` | README、src/stage.js、game.js、image.js、effects.js、config.js、src一覧 | 取得したルート一覧にLICENSEなし。**コード・付属画像/音の流用は保留** | 状態機械、連鎖表示・得点、多色、NEXT、タッチ対応、ゲームオーバー、色ごと画像、`Sound.playChain` を確認 | `Sound.playChain` は `Math.min(chainCount, 5)` で5段以上を制限。これは今回の「高連鎖の個別差し替え」に未対応。ユーザーファイルの保存/変更UIは未確認 | **方式の参考のみ・流用不可（現時点）** |
| [citrus610/lys](https://github.com/citrus610/lys) / `c44b1eb62db117aaf115a74c0daaec1f098dc12a` | LICENSE、README、test一覧 | ルートMIT（Copyright 2023 citrus610）を確認 | READMEによるとC++のcore/AI、testで連鎖AIを検証 | ブラウザゲームではない。ロジックの検証資料として参考になる可能性。コアソース本文未確認 | **参考候補／採用未確定** |

## 事実に基づく注意点
- **ライセンスのないリポジトリを「OSSだから自由利用可」としない。** 実装のアイデア・アルゴリズムの比較とソースコードの流用は異なる。
- MITでも本プロジェクトへ移植する場合はライセンス通知を保持する。ゲーム原作に由来する名称・音声・キャラ・画像は別の権利を持ち得る。
- 現在の有力候補は `sergiss` だが、必須の画像/音源差し替えを実現するため既存機能がどれほど追加・分離を必要とするか実測できていない。
- 現時点で**「採用済み」「動作確認済み」「コア移植済み」ではない**。

## 技術比較・追加試験（未完）
1. Vanilla JS + Canvas：描画と内部状態が独立しやすく静的配信が可能か実機検証。
2. Phaser：機能、保守性、バンドル・ライセンス、UIファイル選択/IndexedDBとの接続を比較（未取得・未判定）。
3. Web Audio API / `HTMLAudioElement` / howler.js：同時SE、ループ、プレビュー、音量分離、PCブラウザ再生と遅延を比較（未完）。
4. `localStorage`（軽いJSON設定）／`IndexedDB`（Blob候補）：サイズ・失敗時挙動・セキュリティ・バックアップ方法を検証（未完）。
5. GitHub Pages：公式 https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site 。branch / root、docs、GitHub Actions公開を選択可能。**公開設定は未変更**。

**次に行うこと**：候補コードの動作テスト、PCキーボード・フォーカス差分、音声差し替え時の責務分離、依存とライセンスの再確認。採用方式はそれから `TECH_DECISION.md` で確定する。
## 2026-12-16 新たな比較候補：HJOW/puyow
- 取得元： https://github.com/HJOW/puyow 、main基準コミット `c9779394bdf607d4c8c32136b8dda4111fd9e4f6`（2026-12-06）。
- 実際にLICENSE（Apache License 2.0）、README.en.md、package.json（version 0.4.137）、AGENTS.mdを取得して確認。
- READMEには6×12盤、左右回転、ポーズ、タッチ仮想コントローラー、ゲームパッド、2人対戦、AI、GitHub Pagesデモの案内が存在。これはREADMEの記述であり機能の実機証明ではない。
- package.jsonにPlaywrightテストコマンド、ESLint、webpack5等、nodeサーバー、onnxruntime-node/bcryptの依存を確認。静的Pagesでも動作する部分がある一方、全体をそのまま移植すると目的外のサーバー・対戦・ビルド依存が入る懸念がある。
- 結論：**比較候補に追加したが、採用未確定**。必要範囲の実コード・ライセンス通知・静的実行条件をさらに検証して選定。

## 追加技術候補の原典検証（2026-12-16）
| 技術 | 実際に確認した原典 | 使用許可・実装条件 | 判断 |
|---|---|---|---|
| Phaser 4通常版 | [公式Phaserライセンス](https://phaser.io/download/license)、[公式比較](https://phaser.io/news/2026/07/no-you-didn-t-miss-a-3d-update) | MIT・一般Web向け2Dエンジン。Fallerとは別 | 無料の比較候補を継続 |
| Phaser AE + Faller v3.0.0-4 | [公式パック案内](https://phaser.io/packs/faller)と[API](https://phaser.io/packs/faller/api) | **Pro契約必須**。Phaser 4とは別エンジン/別API。2026-10-14公開、10-20更新 | **不採用（追加課金禁止のため）** |
| HJOW/puyow | [Apache-2.0公開コード](https://github.com/HJOW/puyow) | README・package・LICENSE取得。タッチ、パッド、テスト導線がある。依存が大きいため必要部分の実検査前 | 再利用の採否未確定 |
- **重要な切り分け**：有料Pro拡張の存在をもって「無料のPhaser本体にぷよぷよ通のルール実装がある」と報告しない。コード取得・実機評価なしに最適技術を確定しない。

## 01-A確定仕様に対する採否比較（2026-12-16、01-B）
前節の候補表は当時の記録。以下の採否を優先する。既存コードを最大限活用する一方、無許諾コード・素材と仕様不適合部分は移植しない。

| URL・版 | 検査実ファイル | 権利（コード／素材） | 適合・既知問題・再現 | ブラウザ・変更容易性 | 採否 |
|---|---|---|---|---|---|
| https://github.com/sergiss/puyo-puyo / 443137de379cb29f46b3c10c69c7d9f4b0a989e8 | LICENSE、index.html、grid.js、pair.js、cell.js、game.js | MIT、付属素材・名称は採用外 | GridのBFSとclearListを既存14盤面で実行し14/14一致。隠し段参加4対期待3、盤外別セル参照、障害物回転の3不一致を実測。game.jsは消去個数のみ加点、CPU、可変速度、片方向回転 | ネイティブES module、Gridは外部import・DOM・ネットワークなし。独立部品の変更容易 | **Gridのみ採用**。Pair/game/UI/AI/素材は不採用。隠し段分離・範囲検査の研究プローブ7/7 |
| https://github.com/shjang1007/puyo-puyo / 6814ab86f156e4a7bba46442b924e02c56288f9e | README、lib/board.js、lib/game.js | LICENSE未確認、素材許諾も未確認 | BFS、Canvas、音声を確認。配列削除ループの問題候補は未実測 | Web実装だが権利確認不可 | 不採用 |
| https://github.com/kamoi-kenichi/lumapuyo / 7dff27531424d9a6cdf8f474783f7183b9134044 | README、src/stage.js、game.js、image.js、effects.js、config.js | LICENSE未確認、素材許諾も未確認 | 画像・連鎖音・状態遷移を確認。音は5段目へ丸めるコード。未実測 | Web、今回の19段個別音には変更が必要 | 不採用 |
| https://github.com/citrus610/lys / c44b1eb62db117aaf115a74c0daaec1f098dc12a | LICENSE、README、test一覧 | MIT、素材は採用外 | C++/AI・検査資料候補、直接実行なし | ブラウザ移植・ビルドが必要 | 不採用（コード移植しない） |
| https://github.com/HJOW/puyow / c9779394bdf607d4c8c32136b8dda4111fd9e4f6 (0.4.137) | LICENSE、package.json、src/js/puyow.js（blob f5bc31531bf6b895b9a89de2a3e460600e6d378f）、tests/test01_core.spec.js（919b3e8783b870a4c38da38589b766438f8f1fe2） | Apache-2.0、画像・音・外部データは未許諾確認のため採用しない | rotateActive、startGravity、getChainBonus、StorageManager、音声、Canvas、テスト本文を確認。1.22MBソースに対戦/AI/fever/ランキングなどが混在。実行未実施 | ブラウザ機能あり、全体の依存にbcrypt/onnxruntime-node、webpack/Babel等。切り離しの負担大 | 不採用（目的外機能と依存） |

### 技術別の比較と決定
| 方式・対象版 | 確認した実物・権利 | 利点・制約 | 採否 |
|---|---|---|---|
| Native ES modules + Canvas 2D/DOM | 上記MIT Grid、MDN drawImage、Chromium 144実測 | 72表示セルの規模、画像File→Blob URL→decode→drawImageの実測合格。ゲームの実際のFPS未測定 | 採用 |
| Phaser v3.90.0 / Phaser 4通常版 | v3.90.0 package.json（93559b9383a2766256113efa7b8ce2953df808fc）、LICENSE.md（48792fed249c6ac1ef1b491f4b22dc8f30af7c12）、MIT。v3.90.0はeventemitter3依存。4通常版の公式説明 | レンダリング・入力・音声の豊富な機能。採用時にも本ゲーム固有ルールと設定・保存の実装は必要。今回は実機比較なし | 不採用（盤面規模に対し導入・依存が増える）。有料Fallerも従来どおり不採用 |
| Native Web Audio API | MDN decodeAudioData、ChromiumのAudioContext.resume、合成WAV decode、OfflineAudioContext 2音源gainを実測 | デコード・バス別音量・多重再生・ループの設計。BGM長時間のメモリ・端末再生制限は後続で検証 | 採用（SE/BGM、共通音量バス） |
| howler.js v2.2.4 | package.json（82ea2c02f3077bb9a48bbe7b2470c8b7a6dbee3c）、LICENSE.md（29686f511f6fbe01c49365d7cea7469180fe89b3）、src/howler.core.js（5198bdfcd09ee0cf8ae7135c9e455cc493873fc3）、MIT、runtime依存なし | loop・volume・unload・autoUnlockを実コードで確認。Blob等ではformat明示の注意がある。実機比較なし | 不採用（Native方式で必要な基礎機能確認済み）。HTMLAudioElement単独方式も音量バス等が別管理になるため採用外 |
| Native IndexedDB | W3C/MDN、既存の保存検証ログ | Blobと設定を同一DB・同一トランザクションで保持する設計。環境制限で永続化6ケース未実施 | 採用方式の決定（永続化合格ではない）。01-Dで詳細、01-Eで試験条件と実環境確認。localStorage単独方式は容量と不整合のため不採用 |
| idb v8.0.3 | package.json（9a3da22d62fc5ef9f83dfb88643f47aa3b55140d）、LICENSE（f8b22cee1143cb62423718deeddc4ed898d08d8a） **ISC**、READMEのトランザクション説明 | Promiseラッパー、基礎DB機能はNativeと同じ。実DB動作未確認 | 不採用（追加依存なしを選ぶ） |
| File/Blob/URL、Pointer Events、KeyboardEvent、Gamepad API（採否は01-D） | MDN・Chromium 144、既存入力研究 | 画像・音のローカル選択、入力、差替え用のWeb標準。Gamepad APIの存在だけを確認。実コントローラは未検証 | 標準API採用、ゲームパッド機能の採否は後続01-D。輸出入の採否も01-D |
| 静的HTML/CSS/JS + GitHub Pages | https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site | サーバ側PHP等不要、同一オリジンの相対URLで配信。起動時ネットワーク必要、キャッシュ等での完全オフライン起動は未指定機能。公開試験は02/03 | 採用、公開設定は変更しない |

### 実証と保守性
- 原本取得・保存：docs/01/third_party/sergiss-grid/grid.mjs（blob 002bcd3b2206bca21fa71e20d5ca96c12466537f）、LICENSE（1ce519014e671f40a8340886e3cfc7f2fd8196f2）。双方取得元SHAと一致。変更は拡張子のみでバイト不変。
- upstream-grid-audit-20261216.json：既存14盤面14/14一致（上流Gridの連結・消去を実行、重力・群集約は検査用アダプタ。得点・ゲーム本体は検査外）。不適合3/3再現。grid-adaptation-probe-20261216.json：採用する12段Grid＋隠し段分離＋範囲検査の研究プローブ7/7一致。
- grid-benchmark-20261216.json：72個同色の全探索10000回、720000個訪問、407ms（平均0.0407ms/探索、V8隔離実行の一測定。実ブラウザFPSや端末性能の保証ではない）。
- tech-browser-probe-20261216.json：Chromium 144.0.7559.96、実行4件（画像描画、音声コンテキスト復帰、WAV復号、複数音源gain）とAPI存在3件（IndexedDB、PointerEvent、Gamepad）すべて成功。永続化・実聴取・物理入力とは区別。
- 追加実行依存0、Grid原本はimport/外部通信/HTML注入なし、2021年著作権表記の小規模コードを固定。取得元の更新を自動追従しない。公開の脆弱性がないとは断定しない。採用版のコード範囲を限定し、画像/音の不正データ検査やブラウザ更新は後続で扱う。
- コンテナからのraw.githubusercontent.com直接取得はDNS失敗。GitHub接続経由で固定版の原本を取得・実行・保存する代替経路に成功した。ローカルHTTP遷移の管理者制限は既存の保存試験ログどおり、回避しない。
- 原典： https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawImage 、https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData 、https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API/Using_IndexedDB 、https://phaser.io/oss/docs/phaser/getting-started/what-is-phaser 、https://github.com/goldfire/howler.js/tree/v2.2.4 、https://github.com/jakearchibald/idb/tree/v8.0.3 、https://github.com/goldfire/howler.js/issues/1730 。確認日2026-12-16。

## 2026-12-16｜01-B再選定の実行
[追加の比較・取得・検査結果](TECH_RESELECTION_20261216.md) を参照。PuyoSimの重力・得点、PuyoWの連結検出、Howler 2.2.4とidb-keyval 6.3.0の実ソース・ライセンスを収集。12原本＋選択抽出1件を再取得。既存18盤面で連結・消去後重力・得点が18/18一致、係数32/32一致。PuyoW回転の床蹴り・初回即反転・上端の軸制限は3件不一致、無変更移植不可。音声・保存ライブラリの採否は未確定。ローカルHTTP遷移はERR_BLOCKED_BY_ADMINISTRATORで実保存に到達せず。01-B未合格、01ゲート1/16。ゲーム本体は未制作。

## 01-B 最終比較・採用（2026-12-16）
[最終判定](TECH_FINAL_SELECTION_20261216.md)、[固定版・依存・権利一覧](TECH_DEPENDENCIES.md) を優先する。puyoai MIT固定575068dffab021cd42b0178699d480a743ca4e1fのkumipuyo_moving_state.cc/.h、kumipuyo_pos.h、key_set.hの原本4点保存。既存frame.hと16テスト定義を取得確認。回転・接地構造を移植元に採用するが、16tick落下・20tickクイックターン・入力順・即固定は本作と不一致のため仕様適合が必要。C++実行は未実施。sergissのgame.js/pair.js/cell.js/index.htmlの4原本保存、描画・入力部分を再利用する。Howler・idb-keyval採用、11/11非再生・模擬契約合格、Chromium基礎4/4、実DB open失敗。連結検出10000回72万セル一致、1335ms（隔離V8）。元素材を流用せず、採用版・取得位置・依存・権利確定。元ロードマップの01-B選定判定合格、01ゲート2/16。製品実動作未検証。


## 2026-12-16 消去・落下演出の追加原本比較（01-B）

| URL・版 | 確認実ファイル・権利 | 適合・既知制約 | 採否 |
|---|---|---|---|
| [Jeweled 1.0.0](https://github.com/lucasdaddiego/jeweled/tree/3700742246037b1988023c14236042e58985429c) | [原本台帳](ANIMATION_CODE_COLLECTION_20261216.json)、animations.js、particles.js、config.js、上流テスト、MIT LICENSE（Lucas Daddiego 2026）。付属素材は非採用。 | Jeweled 1.0.0、MIT、固定コミット。Tweenの時間補間・遅延・完了通知、粒子プール512個・寿命・描画・clearの原本。製品ロジック・固定tickと演出の分離に利用候補。Tweenは負dt・NaN防御、明示pause/stopなし、粒子はMath.random使用、演出とゲーム乱数を分離する。既存ルール/描画方式は変更しない。上流Vitest/jsdomはNode >=24.21 <25 または >=26 を宣言するため、既存Node22.16の製品環境へ導入しない。テスト定義を02-E/Lの参考にする。上流テスト未実行、上流ロックファイル未収集、製品依存追加なし。 | 部分流用候補、製品組込み・実動作は02 |
| [tween.js](https://github.com/tweenjs/tween.js/tree/09f2a635d7021d4f0c6be50a182ebc5be79ee2ba) | Tween.tsのpause/resume/stop/updateを参照、MIT表示は公開資料で確認。今回原本保存なし。 | 汎用ライブラリ。追加依存採用は現時点で不要。 | 比較のみ、依存追加なし |

既存ゲート・採用基盤は変更しない。原本保存件数は11、試験実行0件。01-Bの選定・収集は継続。


## 2026-12-16 PCゲームパッド軸入力の採否補足（01-B）

| URL・版 | 実ファイル・権利 | 機能一致・制約・適合 | 採否 |
|---|---|---|---|
| [gamepad-manager](https://github.com/gkjohnson/gamepad-manager/tree/f36a0253c5d3e13403000d2b618752936f05ffc3) | [原本台帳](GAMEPAD_HYSTERESIS_COLLECTION_20261216.json)、MIT、付属CC BYモデル非採用 | Controller._setButtonは押下0.5・解除0.4（等号は保持）、GamepadController.updateはradial deadzone 0.1で再スケールして軸をデジタル化、disconnectで全ボタン/軸解除、非標準mappingは番号付き名称。既存01-Aルール・01-D閾値を上書きしない。ControllerManagerはgetGamepads例外処理なし、再接続同フレームにupdateするため中立待ちなし、同型機識別、短いボタン/軸配列、NaN対策は02-J。上流テストファイルは固定treeに見当たらず未実行。タグv0.0.1とpackage.json 0.0.0に版差あり、コミットを正本とする。coreはローカルimportのみ、threeは任意peer、モデル/振動は非採用。 | 二閾値・軸デジタル化の第一部分候補、Manager一括導入不可 |
| [m2-md/unified-input-gamepad](https://github.com/m2-md/unified-input-gamepad/tree/3198a91bfe9b148255122ff87a4aa4efa2962a7d) | MIT | radial deadzoneとスナップショット確認、二閾値なし、タッチ統合対象外。比較のみ。 | 比較のみ・流用しない |
| [hayase-app/interface](https://github.com/hayase-app/interface/tree/58ddd88a11602b347ddf9dc70ca75e5ac5a8bf4d) | BSL-1.1 | 二閾値あり、production利用条件付きのため流用対象外。 | 比較のみ・流用しない |
| [MoHadiShibli/Control4Free](https://github.com/MoHadiShibli/Control4Free/tree/f18f4a80c05bee31a354a5792b47f4aafe71bfdd) | GPL-3.0 | 押下/解除閾値と設定保存を文書で確認、比較のみ。 | 比較のみ・流用しない |


## 2026-12-16 保存移行・巻戻し採否補足（01-B）

| URL・版 | 実ファイル・権利 | 機能一致・既知制約・適合 | 採否 |
|---|---|---|---|
| [idb-migrate 0.1.0](https://github.com/browser-storage-com/idb-migrate/tree/2e584c83923c367e46d4425a287385aeb70c0461) | [原本台帳](STORAGE_MIGRATION_COLLECTION_20261216.json)、MIT、素材同梱なし | idb-migrate 0.1.0 MIT、Node>=18、runtime npm依存なし、TypeScriptソース。versionchange単一transaction、昇順移行、同一transactionのcursor更新、失敗時abort、エラー識別。既存idb-keyvalと38素材ID・revision・epoch・v0/v1仕様を維持。追加ライブラリ・内部log storeの採用なし。onblockedでrejectするが後続onsuccess/upgradeの抑止・closeなし、versionchangeで他接続を閉じる処理なし、任意外部awaitはtransaction終了を招くため一括採用不可。上流rollback/backfillはfake-indexeddbによる模擬試験定義、実行なし。quota/SecurityError/遅延応答・将来版・複数タブ実機は02-I/L。 | 部分参照、既存idb-keyval維持 |
| [原典](https://github.com/jakearchibald/idb) | 文書・仕様の比較 | blocked/blocking/terminated callback設計 | 比較のみ、既存idb-keyval維持 |
| [原典](https://dexie.org/docs/Dexie/Dexie.on.versionchange) | 文書・仕様の比較 | 別タブのversionchangeに対応するclose | 比較のみ |
| [原典](https://www.w3.org/TR/IndexedDB/) | 文書・仕様の比較 | upgrade abortとquota errorの標準仕様 | 標準仕様を参照 |
| [原典](https://github.com/w3c/IndexedDB/issues/486) | 文書・仕様の比較 | abort時の旧version復元に関する仕様修正議論 | 実ブラウザテストを維持 |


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

## 01-Aで取得済みのルール研究原本（01-B合格・採用ではない）
[固有能力・論理合体研究](ABILITY_FUSION_RULE_RESEARCH_20261217.md)・[原本台帳](third_party/ability-fusion-rule-research/MANIFEST.json)。Graphology 15、JavaScript State Machine 10、OctoD Godot 18、連結成分比較Go 7、合計50固定原本をGitHubに収集（上流/保存後のSHA50/50一致）。既存482関連ファイルを保持。01-Bでは全採用機能と実使用箇所に対し原本・ライセンス・依存・上流テストを揃える。特にCPU対戦/キャラ・能力/論理合体/タイトル/接続アニメ/背景の追加不足を第7節の対応表に基づいて解消。作品の固有素材・既存ゲーム全体をコピーしない。01-Aの合格・仕様確定前に正式なB採用を行わない。

### 01-Aの追加取得（01-B採用・合格とは区別）
[実コード原本・仕様比較](VISUAL_INTERACTION_RULE_RESEARCH_20261217.md)・[原本台帳](third_party/visual-interaction-rule-research/MANIFEST.json)。タイトル演出、キャラ選択/反応、同色4方向16mask/変形、背景レイヤーとcover/containの仕様根拠。6固定リポジトリ98原本（コード54、上流テスト/補助/データ19、LICENSE6、その他19）、全98保存後SHA一致。背景fitの上流fixture 2,880件原本取得。既存6キャラ/48反応候補・5色×16接続・背景8群・タイトル時間候補を継承。候補比較と原本取得であり実装/ライブラリ採用/上流テスト実行/素材制作・完成デザインではない。 02での対応先と依存未確定・問題点は台帳に記録。能力/合体の前回原本50点と今回98点で追加148点を保存。CPU対戦等の残る公開原本収集と採用判定は未完了。

### 01-Aの追加取得（2026-12-18、B採用・合格ではない）
[今回のCPU・対戦管理の仕様根拠と公開実コード](CPU_VERSUS_SOURCE_RESEARCH_20261218.md)・[固定原本台帳](third_party/cpu-versus-rule-research/MANIFEST.json)。原本117点（コード55、テスト/補助32、LICENSE/COPYING7、その他23）、SHA117/117一致、既存との原本SHA重複0、7独立リポジトリ（MIT/ISC/zlib）。合法入力の到達探索、MCTS比較、FIFO/PQ、試合管理と攻撃の相殺/時点、決定的な試験、能力/合体判断を候補として対応。新規20期待値を定義、テスト実行・正式採用は未実施。 既存研究の実ソースを維持し、今回までの追加原本265点を取得・検査。Panel AttackとC++別ゲームのソースは参照専用、ネット通信部品・固有素材は収集対象外。新規技術の正式採用と依存の完全確認は01-A合格後の01-Bの範囲。

## 2026-12-18 現行01-B 正式着手（旧01-A停止記述より優先）
01-A承認済み仕様の9/9ファイル再取得・静的資料合格後、[ローカル対戦・大会・保存の公開実コード調査](LOCAL_PLAY_STORAGE_SOURCE_RESEARCH_20261218.md)・[版固定原本台帳](third_party/local-play-storage-research/MANIFEST.json) を追加。55原本照合、新規51・同SHA既存再利用4。MIT/Apache-2.0、3リポジトリ。上流テスト・依存宣言確認、正式採用/完全依存閉包/実行試験未確定。既存コード優先、brackets-managerの依存/権利確認・小規模代替比較と、リプレイ/バックアップ/入力など全採用IDへの技術照合を継続。01-B未合格。

## 2026-12-18 最新の採用範囲縮小
今回の削除により既取得のbrackets-manager.js 29原本・gamecontroller.js 14原本は今回の対象外機能の研究履歴（gamecontrollerの単独パッド共通部品は必要な場合のみ再評価）。追加の大会代替候補や2人割当専用コードを採用/収集しない。リプレイ、バックアップ、保存データ検証など残存機能の調査を優先する。今回新たに検索した大会代替候補は原本未取得・未保存。

## 2026-12-18 01-B リプレイ・バックアップ・データ検証原本の追加
[比較/現行適用](REPLAY_BACKUP_VALIDATION_SOURCE_RESEARCH_20261218.md)・[版固定原本台帳](third_party/replay-backup-validation-research/MANIFEST.json)。96原本照合/94新規/2既存、7リポジトリ。既存論理tick/入力/PRNG/保存を優先。リプレイはm2-md記録方式・検査、バックアップは非圧縮JSON/base64を第一比較候補、明示の型/容量/不正入力検査・SHA256・既存トランザクション。fflateのZIP等テストはTODO、Natrixはライセンス不一致、JTD別fixtureは権利未確認のため直接採用しない。CJS/TS/UMD適用・残存機能の原本/依存正式照合を継続。製品未検証。削除済みの大会/お気に入り/ローカル2人対戦は対象外。

## 2026-12-18 01-B 練習・日替わり・実績・音声原本の追加
- [詳細・適用先](TUTORIAL_CHALLENGE_AUDIO_SOURCE_RESEARCH_20261218.md)・[版固定実コード](third_party/tutorial-challenge-audio-research/MANIFEST.json)。5リポジトリ98原本、新規95・既存再利用3。driver.jsのイベント順・完了ラッチ/取消、taneの時区分と日付妥当性、jsonlogicの条件評価と独立compat fixture、WPTのモノラル混合期待値を確認。各既存Clock/Session/FLOW/PRNG/AudioManager/schemaへの適用条件を記録。外部fixture/ツールの全試験は行っていない。削除機能の追加収集なし、製品変更なし。01-B未合格。

## 2026-12-18 01-B 全機能への適用・依存照合
[全93 IDの対応](FEATURE_CODE_APPLICATION_TRACE_20261218.md)・[機械可読台帳](FEATURE_CODE_APPLICATION_TRACE_20261218.json)・[Windows/Worker/SHA固定原本](third_party/runtime-boundary-research/MANIFEST.json)。15選定部品、旧61＋追加32＝93追跡、全体除外4。既存6台帳514/514 SHA、旧66/66選択ファイル一致。追加63点。ソース・利用範囲・試験原本を対応し、全体導入しない比較候補を分離。Windows CIのnpm lockと推移権利の閉包未完、上流Packager yarn.lockの17/17直接依存版は確認。製品未変更、01-B未合格。


## 2026-12-18｜01-B 最終資料判定（旧未合格記録の更新）
[実CI依存・公開原本・権利・適用境界と最終照合](BUILD_DEPENDENCY_CLOSURE_20261218.md)。成功ビルド実lock50/50、配布tarball53/53 SHA512とライセンス一致、Windows Playwright再生成lock必須2/任意非Windows1、両lock dry-run成功。Node・FFmpeg・Electron/Chromium通知を保存。既存577/577、旧66/66、アンカー58/58、選定113/113一致、93 IDの未対応0。01-B資料合格（保存後照合で確定）、製品・CI・既存試験の変更/実行なし。次は01-C。旧ブラウザ配布・非採用CPU等は現行条件ではない。
