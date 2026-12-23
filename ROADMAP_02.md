# オリジナル落ち物連鎖パズル｜工程02「制作・検証」詳細ロードマップ【2026-12-22 現行確定版】

**2026-12-23 ユーザー指定差分（現行優先）：** [クイック開始削除・現行状態遷移/画面/QA/責任](docs/01/title-revision-20261223/README.md)。タイトルは「ぶよぶよ」、ゲーム開始・設定・遊び方・終了の4項目。クイック開始専用ボタン・直接開始・専用状態は対象外、通常開始・前回キャラ・再戦は維持。旧01完了の証拠は変更しない。工程ID・順序・検査群・機能ID・品質条件不変。

**01-Gの成果物。02の実装完了宣言ではない。** 基準コミット `bff176e5baebc469d138859eb1bd2e2934dccf36`。01-A〜Fの資料合格と今回01-Gの独立監査・GitHub保存再取得、01完了16条件の全合格を条件に、02-Aから順に着手。旧02の一人用範囲の合格判定は現範囲に引き継がず、ソース/検査/失敗ログは履歴保持する。03は02-M合格後の別工程として実行する。今回03詳細ロードマップは制作しない。

## 目的・製品範囲
Windows 11 x64 デスクトップ.exe、キーボード・マウス・物理ゲームパッド。独自絵本庭園デザイン（B：紙とインク、植物、切り絵）、全30画面、6キャラの個性/能力/声/CPU戦術、ピース接続・論理合体、CPU対戦・旧とことん・練習・教程・課題・ストーリー・エディタ・日替わり・リプレイ・戦績/実績・背景/テーマ差替え・保存/バックアップを実制作。全89残存要件を対象にする。オンライン/LAN、人対人・ローカル2人、ローカル大会、キャラのお気に入り、協力/チーム/3人以上、多言語、キャラ解放条件、対戦途中の終了後復元、スマホ専用、外部ブラウザ/Macを非採用（承認済み除外の否定検査のみ）。特定既存ゲームの固有キャラ/アセット/演出/画面/レベルは再制作しない。追加費用・契約変更は禁止。

## 実行時に読む正本と責任表（全件機械可読）
| 01成果 | 02適用資料／台帳 |
|---|---|
| A 仕様/承認/ルール | [承認済みルール](docs/01/APPROVED_SCOPE_RULE_TRACE_20261218.md)・[93要件責任表](docs/01/roadmap-20261222/REQUIREMENTS.json) |
| B 公開コード原本/固定版 | [固定依存](docs/01/BUILD_DEPENDENCY_CLOSURE_20261218.md)・[15部品/旧79＋追加113参照/依存/権利/適用先](docs/01/roadmap-20261222/CODE_AND_DEPENDENCIES.json) |
| C 素材 | [491素材/画面仕様・権利](docs/01/handoff-20261222/ASSET_RIGHTS_WORK_INDEX.json)・[全素材の制作担当・104原本・92差し替え](docs/01/roadmap-20261222/ASSET_ASSIGNMENTS.json) |
| D UI/操作/保存 | [Bデザイン正本](docs/01/UI_FINAL_DESIGN_20261218.md)・[全状態遷移](docs/01/title-revision-20261223/state-flow.json)・[16操作](docs/01/design-20261218/control.json)・[10保存分類](docs/01/design-20261218/storage.json) |
| E 検査と品質 | [品質数値](docs/01/QUALITY_CRITERIA.md)・[検査仕様](docs/01/qa-20261222/README.md)・[全86検査の入力/操作/期待/環境/担当/証拠](docs/01/title-revision-20261223/TEST_EXECUTION.json) |
| F 全結合 | [F引継ぎ](docs/01/HANDOFF_TO_02.md)・[93行原本](docs/01/HANDOFF_TRACE_CURRENT_20261222.json) |
| G 工程・最終責任 | [13工程 実作業の全文](docs/01/title-revision-20261223/STAGES.json)・本書 |
| 旧02履歴 | [改訂前02全文](docs/01/roadmap-20261222/ROADMAP_02_LEGACY.md)・[過去STATUS](docs/02/STATUS.md) |

**使用順**：各工程開始時、直前の合格/保存/再取得・現行STATUSを確認。本書の該当作業、STAGESの同じID、REQUIREMENTSの制作/最終検収責任、CODE_AND_DEPENDENCIESのsource/固定版/権利/依存、ASSET_ASSIGNMENTSの該当ID、TEST_EXECUTIONの入力・期待・証拠パスを読み、該当部分を実装・検査する。この資料は本書の一部であり省略不可。最終合格は各テストに1担当のみ。制作担当と製品検収担当の違いを明記する。直接・部分検査は当工程で実施し、後段の実モード/実機を先行実装/合格扱いしない。部分検査は対象部品・実行入力・実際の期待に限り、作業時点で存在しない機能の成功ログは作らない。全統合86群はLで横断再検査（M固有6群はM）。後続で先行部品を修正した場合は該当工程条件と旧TC-R01〜14、影響先を同作業内で再検査し、失敗のまま工程進行しない。

## 固定技術と実行証拠
- Node22.16.0、TS5.8.3、Howler2.2.4、idb-keyval6.3.0、Electron45.8.0、Packager20.3.1、Playwright1.57.0。実CI build lock 50件、Windows必須2件、非Windows任意1、53 npm権利/整合参照は CODE_AND_DEPENDENCIES の固定原本をAで適用。実CI FFmpeg 6.1.1は制作専用、旧n7.1.4研究版と区別、製品同梱なし。Electron実同梱MIT/Chromium通知全文。研究コード/素材/試験fixture/開発ライブラリの無断配布なし。
- 原本の版・権利・保存SHAと上流試験/直接依存。15部品は限定使用、特定他ゲームやエンジン全体を移植しない。既存Canvas/DOM/IDB/AudioManager/Clockの責務維持。採用ソースを実際に使う部位・変換SHA/元SHA・適用しない上流機能・権利記録・回帰結果をA〜Kの担当成果に記録。
- 開発内：既存 `node --test tests/unit/*.test.mjs`、`node scripts/build.mjs`、旧Python内部Chromiumテスト、固定npm lock適用、`scripts/package-desktop.mjs` の既存引数を実ファイルとREADME/CIで照合して実行。既存workflow、Windows CIの実exe起動テストをLで使用。ここではコマンドの実行成功を宣言しない。
- 実機：Win11 x64物理端末・USB/Bluetooth、音声同期とDPI・低性能計測の確保はAで計画、Lで実行。Windows Server CIをWin11実機としない。署名・Smart App Control・OS制限や機器未確保はBLOCKED、セキュリティ無効化や課金で回避しない。
- 実行証拠：各工程 `reports/02/02-X/`、ケース毎 `reports/02/qa/<case>/index.json`。実行コミット/ビルドSHA256/fixture SHA/環境・バージョンと機器/入力・tick/期待・実測/判定/生ログ・画像・録音録画・修正差分・再検査/回帰。01/Fの資料検査と実製品検査を分離。
- 実行→失敗の最初の差異と原因→既存コード・選定原本を利用した修正→同条件再試験→旧R01〜14＋影響先の回帰→保存・再取得。必須FAIL/BLOCKED/NOT_RUNや未確定が残れば現在工程から進まない。合格条件を緩和しない。

## 旧54責任の扱い
現行Eで6旧期待値を更新。TC-M01の最終担当Kを保持。TC-M02・TC-A12・TC-I05（旧K）、TC-S03・TC-G01（旧J）は現行期待が物理実機/複合E検査合格を要求するため、**旧担当を部分検査として維持し、最終判定だけLに移す**。旧54の定義/ID・他49件の最終担当を保持。これ以上の担当変更・合格閾値変更なし。旧02-Kの「追加モードなし／CPU対戦なし」を現行の合格条件から外す。

## 02の制作・検証順（旧13 ID・名称・順序を維持）

### 02-A｜01引継ぎ・技術/素材基盤の固定

- **目的**：既存PC専用版を破壊せず、固定版・採用範囲・素材・契約・検査基盤を再現可能にする。
- **前提・依存**：01 current 16/16 gate合格・保存再取得。後工程を先行実装しない。
- **主制作責任**：PLAN-060、PLAN-061。関連要件 SET-048、TEST-054、TEST-055、SHIP-056、SHIP-057、SHIP-058、SHIP-059、PLAN-060、PLAN-061、A-F31。最終検収担当の要件 なし（後段で製品統合・最終検収）。
- **採用原本・版・直接依存**：旧選定原本 4参照（旧K/Mの選択は廃止記録のみ）。
  - WIN（既存固定Electron 45.8.0/Packager20.3.1、secure chainpuzzle origin・許可パス・CSP・nodeIntegrationなし。構成ファイル/同梱SHA・Windows検査を維持。）／固定上流：electron/packager@58238ab4de7d15970b221c6a2bc4abfcf112b66a MIT、electron/electron@b1dad2fdbb528576588ece01aacefa587c9858b1 MIT。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのWIN行。 
- **使用素材**：0制作仕様ID（新規独立素材制作なし）。実ID、権利、既存素材/代替、後続利用はASSET_ASSIGNMENTSのowner=02-Aと指定要件のassetsを参照。
- **具体的な実作業**：
  - 01-A〜Gの承認済み正本を読み、現行正本の現行93/86/491/92を検査台帳と対応。既存mainの製品ファイルSHAを基準保存し、旧02の成功・失敗・未実施を分類する。
  - 旧Node22.16.0/TS5.8.3/Howler2.2.4/idb-keyval6.3.0/Electron45.8.0/Packager20.3.1/Playwright1.57.0を固定。実CI lock 50件とWindows lock必須2件に基づいて固定生成・再現性を検査。53権利原本、Electron/Chromium通知、FFmpegは制作時のみ。
  - 単一Session/Clock/Input/Audio/Renderer/Store契約を継承し、actorId・ruleVersion・eventId・matchId・assetId・capability/state/digestの受渡しを具体化。未実装機能を成功表示しない。外部ブラウザやネット依存・追加課金・研究用素材の配布なし。
- **既存変更/利用予定ファイル**：`src/index.html`、`src/app/main.mjs`、`src/app/contracts.mjs`、`scripts/build.mjs`、`desktop/package.json`、`desktop/content.mjs`、`desktop/main.mjs`、`scripts/package-desktop.mjs`、`tests/unit/smoke.test.mjs`、`tests/unit/desktop-content.test.mjs`、`tests/browser/run.py`、`.github/workflows/02-a-smoke.yml`。
- **新規予定成果・ファイル**：`docs/02/baseline/current-source-index.json`、`docs/02/baseline/dependency-lock-audit.json`。新規予定は未作成。既存責務に適合する場合は既存モジュールに統合し、理由・実パスを記録。
- **実行検査・期待・環境**：最終テスト 0群（なし（当工程範囲の必須部分検査を最終担当に引継ぎ））。先行部分検査 0群（なし）。TEST_EXECUTION中のcase IDで入力/手順/期待/fixture SHA/環境を取得する。
- **合格条件**：
  - 固定原本・権利・実lockのSHA及び依存閉包一致、クリーンビルド/内部起動成功、初期資産失敗・エラー・外部送信・研究資料混入0、唯一の契約を確認。既存閾値維持。
  - Windows CI/実機の予約・必要な検査環境を台帳に記録。Aの実行可能部分がBLOCKEDなら停止。Windows製品最終はL。
- **失敗・修正・再検査**：ビルド/パス/依存/権利/旧基盤の差をログ・SHAで限定して修正、全スモークと旧状態回帰を再実行。
- **証拠保存**：`reports/02/02-A/`・ケース毎証拠・変更コミット・生ログ・再試験・旧回帰。GitHub保存と再取得一致。
- **次への条件**：当工程の必須実装・適用可能部分検査・割当最終試験・数値閾値・未解決0と保存確認の上でのみ 02-B。

### 02-B｜盤面・組ぷよ・消去・連鎖・得点のロジック

- **目的**：旧通常ルールを完全保持し、CPUと論理能力・合体・対戦処理の唯一の純粋ルール部品を作成する。
- **前提・依存**：02-A合格・保存再取得。後工程を先行実装しない。
- **主制作責任**：RULE-001、RULE-002、RULE-003、RULE-004、RULE-005、RULE-006。関連要件 RULE-001、RULE-002、RULE-003、RULE-004、RULE-005、RULE-006、RULE-008、RULE-009、RULE-010、UI-012、IMG-031、INPUT-040、TEST-049、TEST-053、TEST-055、A-F01、A-F03、A-F09、A-F12、A-F14、A-F15、A-F16、A-F17、A-F21、A-F22、A-F25、A-F28、A-F30、A-F32。最終検収担当の要件 なし（後段で製品統合・最終検収）。
- **採用原本・版・直接依存**：旧選定原本 7参照（旧K/Mの選択は廃止記録のみ）。
  - CPU（既存Session/Pair/InputBuffer/Clockを二者で独立、CPUは合法BFS→固定予算の有限先読み。FIFOはyocto、評価優先度はtinyqueue、同点は固定キー。現行規定512/1024/2048総展開・64/128/256 per tick。探索状態を論理と分離し分割実行を第一選択（決定性）。専用Workerは測定の比較、非同期結果で勝敗を変えない。）／固定上流：sindresorhus/yocto-queue@72a8fa96a9d389765cdf2bb9c6daba8302fc375d MIT、mourner/tinyqueue@6f4349d466d79c6ccd3d243f26356efd65ac5b05 ISC、trekhleb/javascript-algorithms@85293e3e2b88f4d2ce330d956b139cf628aa1e82 MIT、web-platform-tests/wpt@22ab5a1c4d0ae93c95b10c251a0192f6c8930cc8 BSD-3-Clause。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのCPU行。
  - ATTACK（両者の解決イベント→同tick集約、旧受信FIFO→相互相殺→新受信登録→次tick以降安全境界、最大12個/波。送受状態はシリアライズ可能な配列と列カーソル、結果一回。）／固定上流：sindresorhus/yocto-queue@72a8fa96a9d389765cdf2bb9c6daba8302fc375d MIT、mourner/tinyqueue@6f4349d466d79c6ccd3d243f26356efd65ac5b05 ISC。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのATTACK行。
  - ABILITY（6能力のゲージ／発動／効果期限・無効・解除を既存Session状態とイベントに追加。同期tick・一回処理を優先。ソース参照の遷移ガード・lifecycleを利用、任意Promiseやタイマーを論理へ導入しない。）／固定上流：jakesgordon/javascript-state-machine@2ae84bbbaad13103be43b3e0a24c077002e2301a MIT。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのABILITY行。
  - FUSION（既存盤面4近傍走査を小群取得に適合し、別ruleVersionで可視2/3質量群・予約アンカー・核エンコード・重力・消去質量を適用。通常セルと得点は保持。）／固定上流：trekhleb/javascript-algorithms@85293e3e2b88f4d2ce330d956b139cf628aa1e82 MIT、syropian/autotile@dfaa49e1947cffb48abd1ee5b39b8d0d64dd5404 MIT。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのFUSION行。
  - DAILY（Windowsローカル日付YYYY-MM-DDに固定版を加えた既定seed式、既存xorshift維持。taneのdayKey/日付境界の検証を参照。）／固定上流：johnmorrisdotca/tane@4916f3b5333d8d65e2af2e52ee94e05cd06092c1 MIT。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのDAILY行。 
- **使用素材**：0制作仕様ID（新規独立素材制作なし）。実ID、権利、既存素材/代替、後続利用はASSET_ASSIGNMENTSのowner=02-Bと指定要件のassetsを参照。
- **具体的な実作業**：
  - 6×12＋隠し段78セル、5色、4近傍、旧連鎖/固定/回転/得点/PRNG/NEXTを維持。通常とM2別ruleVersionで判定し、質量1/2/3、予約アンカー/色/物理群、重力安定後再検証、合体後の消去>=質量4かつ物理2以上、無効無消費。
  - 旧盤面関数を利用して合法手BFS用の衝突・回転/落下/固定と決定的同点キーを分離。yocto/TinyQueueの固定原本を限定適用。禁止手/未来NEXT参照/API直接配置0。能力6人の純粋効果境界、攻撃式/相殺FIFO/配送1波12、同tick確定結果を部品化。
  - Kで二盤面/実CPU統合するため、純粋入力/出力とデータ契約のみ作成。未接続のCPU製品成功を宣言しない。
- **既存変更/利用予定ファイル**：`src/app/core/board.mjs`、`src/app/core/pair.mjs`、`src/app/core/rules.mjs`、`src/app/core/random.mjs`、`src/app/core/score.mjs`、`tests/unit/rules.test.mjs`、`tests/unit/rules-boundaries.test.mjs`、`tests/unit/score.test.mjs`。
- **新規予定成果・ファイル**：`src/app/core/ability.mjs`、`src/app/core/fusion.mjs`、`src/app/core/attack.mjs`、`src/app/core/cpu-search.mjs`、`tests/unit/ability-fusion-attack.test.mjs`、`tests/unit/cpu-search.test.mjs`。新規予定は未作成。既存責務に適合する場合は既存モジュールに統合し、理由・実パスを記録。
- **実行検査・期待・環境**：最終テスト 11群（TC-R01 3個は消去されない、TC-R02 4個は消える、TC-R03 斜めは連結されない、TC-R04 2組同時消去、TC-R05 2連鎖成立、TC-R06 全消し、TC-R07 固定・壁際回転、TC-R08 ゲームオーバー、TC-R09 得点期待値、TC-R11 3連鎖（正解盤面あり）、TC-R12 盤面境界・NEXT・乱数）。先行部分検査 41群（TC-R10、TC-C01、TC-C02、TC-C03、TC-C04、TC-P02、TC-R13、TC-R14、TC-M01、TC-M02、TC-U03、TC-I04、TC-C05、TC-G01、E-CPU-LEGAL、E-CPU-BUDGET、E-VS-ATTACK、E-VS-RESULT、E-VS-PAUSE、E-ABILITY-6、E-FUSION-RESERVE、E-FUSION-RESOLVE、E-MODE-TRAIN、E-MODE-LIMIT、E-MODE-STORY、E-MODE-PROBLEM、E-MODE-DAILY、E-REPLAY、E-UI-ROUTES、E-UI-SELECTION、E-VIS-SCREEN、E-VIS-PIECE、E-VIS-TITLE、E-VIS-EVENT、E-AUDIO-CHAIN、E-INPUT-ALL、E-STORE-SCHEMA、E-STORE-BACKUP、E-WIN-PERF、E-EXCLUDE、E-PLAN-TRACE）。TEST_EXECUTION中のcase IDで入力/手順/期待/fixture SHA/環境を取得する。
- **合格条件**：
  - 旧R05=420/R11=1240/19連鎖7盤面各175080、19段算術上界185500は到達盤面としない。盤面・tick・乱数・得点全一致、盤外/重複LOCK0。
  - 全新純粋fixture（能力・攻撃・合体/消去）合格、旧ルール回帰。M2質量保存、予約失敗無消費、相殺/同tick順序許容誤差0。探索部品合法性はB部分検査、CPU実戦K/L。
- **失敗・修正・再検査**：差異最初のtick/セル/入力/イベントから衝突・重力・質量・攻撃・得点・PRNGを特定し同盤面を再現、修正後に全ルール＋通常/M2境界回帰。
- **証拠保存**：`reports/02/02-B/`・ケース毎証拠・変更コミット・生ログ・再試験・旧回帰。GitHub保存と再取得一致。
- **次への条件**：当工程の必須実装・適用可能部分検査・割当最終試験・数値閾値・未解決0と保存確認の上でのみ 02-C。

### 02-C｜ゲームループ・PC入力・ポーズ・NEXT

- **目的**：固定時計・PC入力・二者の統合に必要なSessionと再現用tick/操作契約を整える。
- **前提・依存**：02-B合格・保存再取得。後工程を先行実装しない。
- **主制作責任**：RULE-007、INPUT-038、INPUT-039、INPUT-040。関連要件 RULE-003、RULE-007、RULE-008、RULE-010、UI-012、INPUT-038、INPUT-039、INPUT-040、TEST-049、TEST-053、TEST-055、A-F01、A-F03、A-F09、A-F12、A-F14、A-F15、A-F16、A-F17、A-F21、A-F25、A-F30。最終検収担当の要件 なし（後段で製品統合・最終検収）。
- **採用原本・版・直接依存**：旧選定原本 3参照（旧K/Mの選択は廃止記録のみ）。
  - CPU（既存Session/Pair/InputBuffer/Clockを二者で独立、CPUは合法BFS→固定予算の有限先読み。FIFOはyocto、評価優先度はtinyqueue、同点は固定キー。現行規定512/1024/2048総展開・64/128/256 per tick。探索状態を論理と分離し分割実行を第一選択（決定性）。専用Workerは測定の比較、非同期結果で勝敗を変えない。）／固定上流：sindresorhus/yocto-queue@72a8fa96a9d389765cdf2bb9c6daba8302fc375d MIT、mourner/tinyqueue@6f4349d466d79c6ccd3d243f26356efd65ac5b05 ISC、trekhleb/javascript-algorithms@85293e3e2b88f4d2ce330d956b139cf628aa1e82 MIT、web-platform-tests/wpt@22ab5a1c4d0ae93c95b10c251a0192f6c8930cc8 BSD-3-Clause。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのCPU行。
  - REPLAY（採用するのは固定版RLE encode/runsLengthの原理、入力を逐次bounded復号、版/seed/tick/両者入力/状態 hash。ファイル完了/再生を記録と分離。）／固定上流：m2-md/input-recording-deterministic-replay@d3a7a44bd72ada089182d22d984df0e59bc0176f MIT、web-platform-tests/wpt@22ab5a1c4d0ae93c95b10c251a0192f6c8930cc8 BSD-3-Clause。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのREPLAY行。 
- **使用素材**：0制作仕様ID（新規独立素材制作なし）。実ID、権利、既存素材/代替、後続利用はASSET_ASSIGNMENTSのowner=02-Cと指定要件のassetsを参照。
- **具体的な実作業**：
  - 既存60tick/秒、超過250ms=15tickで停止、DAS10/ARR3、下降3tick、押下0,10,13…、同時相殺、固定中入力制約を保持。2セッション同tick同期に必要なstep/paused/fence/event接合を追加。
  - 既存Session/Clock/InputBufferを役割別に独立状態で利用できるようにする。人のキーボード/マウス操作文脈、能力C・候補A/D・予約V edgeとメニュー横操作の6追加を定義、旧割当10維持。フォーカス解除・誤入力/再開の安全境界。
  - CPU探索の予算消費ステップと決定性用入力ログ、REPLAYのRLE境界（実CPU統合/実ファイルK）。READY単独60/対戦180tick、停止中は双方の論理時計/能力期限停止。
- **既存変更/利用予定ファイル**：`src/app/core/clock.mjs`、`src/app/core/session.mjs`、`src/app/input/actions.mjs`、`src/app/input/keyboard.mjs`、`src/app/contracts.mjs`、`tests/unit/clock.test.mjs`、`tests/unit/session-replay.test.mjs`、`tests/browser/keyboard.py`。
- **新規予定成果・ファイル**：`src/app/core/replay-input.mjs`、`tests/unit/session-input-fence.test.mjs`。新規予定は未作成。既存責務に適合する場合は既存モジュールに統合し、理由・実パスを記録。
- **実行検査・期待・環境**：最終テスト 4群（TC-R10 時間とポーズ、TC-C03 キー長押しと同時、TC-R13 速度・固定猶予、TC-R14 移動・回転・固定中の入力）。先行部分検査 34群（TC-C01、TC-C02、TC-C04、TC-U01、TC-U02、TC-P02、TC-M02、TC-U03、TC-I04、TC-C05、TC-G01、E-CPU-LEGAL、E-CPU-BUDGET、E-VS-ATTACK、E-VS-RESULT、E-VS-PAUSE、E-ABILITY-6、E-FUSION-RESERVE、E-FUSION-RESOLVE、E-MODE-TRAIN、E-MODE-STORY、E-MODE-PROBLEM、E-REPLAY、E-UI-ROUTES、E-VIS-SCREEN、E-VIS-TITLE、E-VIS-EVENT、E-AUDIO-CHAIN、E-INPUT-ALL、E-STORE-SCHEMA、E-STORE-BACKUP、E-WIN-PERF、E-EXCLUDE、E-PLAN-TRACE）。TEST_EXECUTION中のcase IDで入力/手順/期待/fixture SHA/環境を取得する。
- **合格条件**：
  - 20/30/60/120/144Hz相当同一入力、全tick/入力/PRNG/得点の完全一致、保持残り/自動再開/連打暴走0。既存入出力契約＋新edge操作の部品試験。
  - ポーズ/切断/再開準備、旧入力・回転・固定猶予・NEXT正常。CPU実戦および物理パッドはK/L。
- **失敗・修正・再検査**：生入力→action→tick→描画を分けて最初の食い違いを記録、時計・DAS・焦点解除を修正し全速度・fence・回転・旧操作を再検査。
- **証拠保存**：`reports/02/02-C/`・ケース毎証拠・変更コミット・生ログ・再試験・旧回帰。GitHub保存と再取得一致。
- **次への条件**：当工程の必須実装・適用可能部分検査・割当最終試験・数値閾値・未解決0と保存確認の上でのみ 02-D。

### 02-D｜タイトル・プレイ・結果・設定画面の導線

- **目的**：30画面・192状態709遷移のUI本体と選択・情報・ナビゲーションを設計通り実装する。
- **前提・依存**：02-C合格・保存再取得。後工程を先行実装しない。
- **主制作責任**：UI-011、UI-013、UI-014、UI-015、UI-016、IMG-034、INPUT-041、A-F02、A-F04、A-F28。関連要件 RULE-007、RULE-008、RULE-009、UI-011、UI-012、UI-013、UI-014、UI-015、UI-016、UI-017、IMG-034、IMG-035、INPUT-038、INPUT-039、INPUT-041、INPUT-043、TEST-050、TEST-053、TEST-055、SHIP-058、A-F01、A-F02、A-F04、A-F05、A-F06、A-F07、A-F08、A-F09、A-F12、A-F13、A-F14、A-F15、A-F16、A-F18、A-F19、A-F20、A-F28、A-F31。最終検収担当の要件 なし（後段で製品統合・最終検収）。
- **採用原本・版・直接依存**：旧選定原本 7参照（旧K/Mの選択は廃止記録のみ）。
  - NAV（既存FLOW、navigation、入力マッピングを共通選択状態へ拡張。roving-tabindexの方向・無効項目処理だけ参照、DOM独立イベント二重化禁止。）／固定上流：jakelazaroff/roving-tabindex@d48757107513b8a1f7dc591c9fab07a318941494 MIT。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのNAV行。
  - ANIM（Tween ESMをvisual-only Groupに利用、画面退出/軽減で停止、6人の反応は論理event/sequenceID、背景・人物・HUD層を分離。直接操作可、論理clock/乱数不変。）／固定上流：tweenjs/tween.js@09f2a635d7021d4f0c6be50a182ebc5be79ee2ba MIT; Robert Penner easing copyright retained; metadata NOASSERTION but original LICENSE and package license MIT verified。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのANIM行。
  - TUTOR（既存FLOW/Sessionの操作・終了イベントを14課題の固定目標、完了ラッチ、世代照合、取消、再試行へ接続。時計は論理tick。）／固定上流：nilbuild/driver.js@7c442ae7e2722585de297ffe97b6e3e99e951b45 MIT。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのTUTOR行。 
- **使用素材**：38制作仕様ID（legacyUi 8、screenSpec 30）。実ID、権利、既存素材/代替、後続利用はASSET_ASSIGNMENTSのowner=02-Dと指定要件のassetsを参照。
- **具体的な実作業**：
  - B「紙とインクの絵本庭園」のD30画面配置と全状態定義を採用。起動/タイトル/メニュー/モード/セットアップ/キャラ/舞台/READY/単独/CPU/練習/教程/課題/物語/エディタ/日替わり/リプレイ/記録/実績/ポーズ/終了/設定/エラー/クレジット/バックアップ/復帰等。レイアウト252矩形、文言/選択・取消・フォーカスを定義済み遷移で実装。
  - 6キャラを3×2格子、能力・個性・CPU特性・難度・舞台選択・双方表示、ランダム/前回選択（お気に入りなし）・段階情報/対話UI/チュートリアル図/勝敗・再戦・章間UI。実動作のmode/record接続はK、状態入力として構造/ルートを部品検査。
  - タイトル演出の開始・skip・軽減/退出/再入場、静止代替の制御とフォーカス、Visual-only AnimatorとE素材を接続できるIFを固定。未完成素材や未実装モードを成功状態として見せない。
- **既存変更/利用予定ファイル**：`src/index.html`、`src/app/ui/flow.mjs`、`src/app/ui/screens.mjs`、`src/app/ui/navigation.mjs`、`src/app/ui/dialog.mjs`、`src/app/ui/help.mjs`、`src/app/style.css`、`tests/unit/ui-flow.test.mjs`、`tests/unit/dialog.test.mjs`、`tests/browser/navigation.py`、`tests/browser/route_closure.py`。
- **新規予定成果・ファイル**：`src/app/ui/character-select.mjs`、`src/app/ui/mode-select.mjs`、`src/app/ui/mode-screens.mjs`、`tests/unit/current-flow.test.mjs`。新規予定は未作成。既存責務に適合する場合は既存モジュールに統合し、理由・実パスを記録。
- **実行検査・期待・環境**：最終テスト 0群（なし（当工程範囲の必須部分検査を最終担当に引継ぎ））。先行部分検査 47群（TC-A05、TC-A06、TC-S01、TC-S02、TC-C01、TC-C02、TC-C04、TC-U01、TC-U02、TC-P02、TC-M01、TC-U03、TC-U04、TC-I04、TC-C05、TC-G01、TC-S03、TC-P03、TC-P04、E-CPU-LEGAL、E-CPU-BUDGET、E-VS-ATTACK、E-VS-RESULT、E-VS-PAUSE、E-ABILITY-6、E-MODE-TRAIN、E-MODE-LIMIT、E-MODE-STORY、E-MODE-PROBLEM、E-MODE-DAILY、E-UI-ROUTES、E-UI-SELECTION、E-VIS-SCREEN、E-VIS-STAGE、E-VIS-PIECE、E-VIS-TITLE、E-VIS-EVENT、E-AUDIO-VOICE、E-AUDIO-CHAIN、E-INPUT-ALL、E-STORE-ASSET、E-STORE-SCHEMA、E-WIN-PACK、E-WIN-SECURITY、E-WIN-PERF、E-EXCLUDE、E-PLAN-TRACE）。TEST_EXECUTION中のcase IDで入力/手順/期待/fixture SHA/環境を取得する。
- **合格条件**：
  - 192状態/709辺の実装定義、旧90状態・251辺のうちユーザー削除に伴う旧TITLE.start→READY以外250辺保持、D対象画面の描画/文言/フォーカス/取消/戻り・無効理由・入力二重発火0、旧画面遷移正常。
  - Dの部品・構造検査合格、実モード選択→対戦→勝敗/再戦の製品試験はK/Lで必須。
- **失敗・修正・再検査**：状態/発火元/guard/焦点情報を取得、最初の誤遷移・二重発火・表示差を修正し旧90状態の対象範囲250辺と新192/709静的・部分実動作を再検査。
- **証拠保存**：`reports/02/02-D/`・ケース毎証拠・変更コミット・生ログ・再試験・旧回帰。GitHub保存と再取得一致。
- **次への条件**：当工程の必須実装・適用可能部分検査・割当最終試験・数値閾値・未解決0と保存確認の上でのみ 02-E。

### 02-E｜ぷよ画像・スキン表示と連鎖・消去演出

- **目的**：ユーザー承認B方向の独自美術・背景・キャラ・接続ピース・演出を制作し、実画面に適用。
- **前提・依存**：02-D合格・保存再取得。後工程を先行実装しない。
- **主制作責任**：UI-012、IMG-031、IMG-032、IMG-035、IMG-037、A-F05、A-F06、A-F07、A-F08。関連要件 RULE-004、RULE-005、RULE-006、RULE-010、UI-011、UI-012、UI-017、IMG-030、IMG-031、IMG-032、IMG-033、IMG-034、IMG-035、IMG-036、IMG-037、TEST-049、TEST-050、TEST-052、TEST-055、A-F04、A-F05、A-F06、A-F07、A-F08、A-F09、A-F15、A-F18、A-F19、A-F20、A-F21、A-F25、A-F32。最終検収担当の要件 なし（後段で製品統合・最終検収）。
- **採用原本・版・直接依存**：旧選定原本 8参照（旧K/Mの選択は廃止記録のみ）。
  - FUSION（既存盤面4近傍走査を小群取得に適合し、別ruleVersionで可視2/3質量群・予約アンカー・核エンコード・重力・消去質量を適用。通常セルと得点は保持。）／固定上流：trekhleb/javascript-algorithms@85293e3e2b88f4d2ce330d956b139cf628aa1e82 MIT、syropian/autotile@dfaa49e1947cffb48abd1ee5b39b8d0d64dd5404 MIT。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのFUSION行。
  - ANIM（Tween ESMをvisual-only Groupに利用、画面退出/軽減で停止、6人の反応は論理event/sequenceID、背景・人物・HUD層を分離。直接操作可、論理clock/乱数不変。）／固定上流：tweenjs/tween.js@09f2a635d7021d4f0c6be50a182ebc5be79ee2ba MIT; Robert Penner easing copyright retained; metadata NOASSERTION but original LICENSE and package license MIT verified。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのANIM行。
  - MASK（AutotileのcomputeMaskと上下左右4ビット・色groupを固定可視セルへ適合、16形状の描画レイヤーとピース画像・記号保持。）／固定上流：syropian/autotile@dfaa49e1947cffb48abd1ee5b39b8d0d64dd5404 MIT。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのMASK行。
  - FIT（object-fit-mathのfitAndPositionから背景 cover/anchor の式を適合、立ち絵/ピースの既存contain維持。背景差替えは既存プレビュー・保存。）／固定上流：nrkn/object-fit-math@e334ec3576e0c2a54b7826c4990454576aa93dbb MIT。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのFIT行。 
- **使用素材**：324制作仕様ID（legacySlot 5、legacyUi 7、effect 18、stageBackground 7、stageLayer 21、characterArt 72、abilityArt 6、mask 80、core 10、tutorialDiagram 14、storyPanel 60、achievementIcon 7、screenBackground 16、replacement 1）。実ID、権利、既存素材/代替、後続利用はASSET_ASSIGNMENTSのowner=02-Eと指定要件のassetsを参照。
- **具体的な実作業**：
  - Cカタログ＋D絵本庭園を使用、原画/編集元/書出SHA/権利/制作者保存。30画面仕様・16個別背景/共通舞台7×3層/7合成背景/盤面背景・6キャラのベースとportrait、60反応・6能力アイコン・7実績図・14教程図・30章前後60会話パネル。全画面に具体的な役割別画像/背景と静止代替、タイトルロゴは独自仮称で後の名称確定に追随。
  - 色別5×16マスク80＋核10を元画像から作り、4近傍方向のC/D変換表適用。異色/斜め/NEXT/妨害非接続、質量数字と色以外記号維持、90ms接地/120ms回復。描画onlyで論理セル/得点/tick不変。
  - タイトル0–2秒導入、8秒待機、光粒接続・弾み、18イベント、人物反応/カメラではなくレイヤー分離、背景停止・演出軽減・スキップ。Tween Group・mask/fitの固定コードを既存Rendererへ限定適用。既存画像素材置換はID維持。
- **既存変更/利用予定ファイル**：`src/app/render/board.mjs`、`src/app/render/effects.mjs`、`src/app/render/fitToBounds.mjs`、`src/app/assets/resolve.mjs`、`src/app/ui/screens.mjs`、`src/app/style.css`、`tests/unit/render.test.mjs`、`tests/browser/render.py`、`tests/browser/image_display_integration.py`。
- **新規予定成果・ファイル**：`art/characters/`、`art/stages/`、`art/screens/`、`art/pieces/`、`art/effects/`、`art/tutorials/`、`art/story/`、`art/achievements/`、`src/assets/visual/`、`docs/02/assets/visual-production-manifest.json`。新規予定は未作成。既存責務に適合する場合は既存モジュールに統合し、理由・実パスを記録。
- **実行検査・期待・環境**：最終テスト 0群（なし（当工程範囲の必須部分検査を最終担当に引継ぎ））。先行部分検査 41群（TC-A04、TC-A05、TC-A06、TC-I01、TC-I02、TC-I03、TC-S02、TC-U01、TC-U02、TC-P02、TC-M02、TC-U03、TC-U04、TC-A11、TC-I04、TC-I05、TC-P03、E-CPU-LEGAL、E-VS-ATTACK、E-VS-RESULT、E-VS-PAUSE、E-ABILITY-6、E-FUSION-RESERVE、E-FUSION-RESOLVE、E-MODE-TRAIN、E-MODE-STORY、E-MODE-PROBLEM、E-UI-ROUTES、E-UI-SELECTION、E-VIS-SCREEN、E-VIS-STAGE、E-VIS-PIECE、E-VIS-TITLE、E-VIS-EVENT、E-AUDIO-VOICE、E-AUDIO-CHAIN、E-INPUT-ALL、E-STORE-ASSET、E-WIN-PERF、E-EXCLUDE、E-PLAN-TRACE）。TEST_EXECUTION中のcase IDで入力/手順/期待/fixture SHA/環境を取得する。
- **合格条件**：
  - 全素材/仕様IDの実作業対応、5色80+10/6キャラ60反応/7舞台21層/18演出/30画面のE適用範囲、標準画像・代替・原画/権利確認、欠損/論理干渉/切れ0。
  - 30画面の表示144条件最終L。Eで画面キャプチャ/個別部品の静止・動作・配色・fallback実測。既存の20dip/48dip/4.5:1/3:1を適用。
- **失敗・修正・再検査**：原画・背景層・事件ID・方向mask・fit・フォーカス/時間の差を分離、同素材/盤面/表示条件で再描画し軽減・旧色別・破損代替を回帰。
- **証拠保存**：`reports/02/02-E/`・ケース毎証拠・変更コミット・生ログ・再試験・旧回帰。GitHub保存と再取得一致。
- **次への条件**：当工程の必須実装・適用可能部分検査・割当最終試験・数値閾値・未解決0と保存確認の上でのみ 02-F。

### 02-F｜連鎖段階別SEと効果音マッピング

- **目的**：連鎖19段・通常11SEを継承し、固有イベントSEと72ボイスを制作・実装。
- **前提・依存**：02-E合格・保存再取得。後工程を先行実装しない。
- **主制作責任**：AUDIO-019、AUDIO-020、AUDIO-022、AUDIO-023、AUDIO-027、AUDIO-029。関連要件 UI-017、AUDIO-019、AUDIO-020、AUDIO-021、AUDIO-022、AUDIO-023、AUDIO-024、AUDIO-025、AUDIO-026、AUDIO-027、AUDIO-028、AUDIO-029、TEST-051、TEST-055、A-F05、A-F06、A-F09、A-F18、A-F19、A-F27。最終検収担当の要件 なし（後段で製品統合・最終検収）。
- **採用原本・版・直接依存**：旧選定原本 4参照（旧K/Mの選択は廃止記録のみ）。
  - AUDIO（既存Howlerとevent routingを維持、キャラvoice独立、WebAudio 1ch explicit/speakers（L/R平均）と字幕独立イベント。HTML5 fallbackで同等モノラルと断定しない。）／固定上流：goldfire/howler.js@v2.2.4 MIT、web-platform-tests/wpt@22ab5a1c4d0ae93c95b10c251a0192f6c8930cc8 BSD-3-Clause。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのAUDIO行。 
- **使用素材**：120制作仕様ID（legacySlot 30、voice 72、abilitySE 6、extraSE 12）。実ID、権利、既存素材/代替、後続利用はASSET_ASSIGNMENTSのowner=02-Fと指定要件のassetsを参照。
- **具体的な実作業**：
  - 既存連鎖1〜19段と通常11、20〜39は19段フォールバック（発生検査と実到達を区別）。12追加SE＋6能力SEをIDで管理、6人72声は取得済規約固定のVOICEVOX Nemo候補による生成・権利/原本/クレジット/字幕の対応記録。
  - Howler固定版と既存AudioManagerを使い、イベントactor/sequenceを一回、一声・SE前景4枠・BGM1/試聴1、音源失敗→文字/標準無音代替。攻撃・受信・相殺・能力/予約/合体・結果・教程SEを明示、タイマー/乱数不変。
  - 旧連鎖音の同時再生・音量・音源欠落・高連鎖・イベント多重・旧全枠試聴を部品検査、デジタル波形と段階別の違い。
- **既存変更/利用予定ファイル**：`src/app/audio/manager.mjs`、`src/app/audio/se.mjs`、`scripts/produce-se.mjs`、`tests/unit/se.test.mjs`、`tests/browser/se.py`、`tests/browser/se_integration.py`、`tests/browser/se_realtime.py`、`tests/browser/se_signal.py`。
- **新規予定成果・ファイル**：`src/app/audio/voice.mjs`、`src/assets/audio/voice/`、`src/assets/audio/se/`、`docs/02/assets/audio-se-voice-manifest.json`。新規予定は未作成。既存責務に適合する場合は既存モジュールに統合し、理由・実パスを記録。
- **実行検査・期待・環境**：最終テスト 5群（TC-A01 1連鎖SE、TC-A02 2連鎖SE、TC-A03 連鎖音未割当て、TC-A08 高連鎖SEの段階割当て、TC-A10 一般SE全イベント）。先行部分検査 28群（TC-A04、TC-A05、TC-A06、TC-A07、TC-S01、TC-S02、TC-P02、TC-U03、TC-U04、TC-A09、TC-A11、TC-A12、TC-G01、E-VS-RESULT、E-VS-PAUSE、E-ABILITY-6、E-MODE-STORY、E-UI-ROUTES、E-UI-SELECTION、E-VIS-SCREEN、E-VIS-STAGE、E-VIS-TITLE、E-VIS-EVENT、E-AUDIO-VOICE、E-AUDIO-CHAIN、E-STORE-ASSET、E-WIN-PERF、E-PLAN-TRACE）。TEST_EXECUTION中のcase IDで入力/手順/期待/fixture SHA/環境を取得する。
- **合格条件**：
  - 19+11既存枠・12+6追加SE・72声/字幕 全ID対応、1段1回、声1・SE≤4、峰値≤1/ゲイン≤0.95、破損/無音論理不変、旧18隣接デジタル信号差。
  - 19×5物理同期p95≤80ms/max≤150msの閾値維持、F内部計測とL物理を区別。
- **失敗・修正・再検査**：論理イベント→音割当→デコード→実波形/再生開始のログを照合、誤タイミング・重複・ゲインを直し全段・全SE/声・欠損/無音を再検査。
- **証拠保存**：`reports/02/02-F/`・ケース毎証拠・変更コミット・生ログ・再試験・旧回帰。GitHub保存と再取得一致。
- **次への条件**：当工程の必須実装・適用可能部分検査・割当最終試験・数値閾値・未解決0と保存確認の上でのみ 02-G。

### 02-G｜タイトル・プレイ・結果BGMと音声状態管理

- **目的**：タイトル・対戦/プレイ・結果BGMとキャラ別音楽、音量/許可/音声状態統合。
- **前提・依存**：02-F合格・保存再取得。後工程を先行実装しない。
- **主制作責任**：AUDIO-024、AUDIO-025、AUDIO-026、A-F18、A-F27。関連要件 UI-017、AUDIO-019、AUDIO-020、AUDIO-021、AUDIO-022、AUDIO-023、AUDIO-024、AUDIO-025、AUDIO-026、AUDIO-027、AUDIO-028、AUDIO-029、TEST-051、TEST-055、A-F05、A-F06、A-F09、A-F18、A-F19、A-F27。最終検収担当の要件 なし（後段で製品統合・最終検収）。
- **採用原本・版・直接依存**：旧選定原本 4参照（旧K/Mの選択は廃止記録のみ）。
  - AUDIO（既存Howlerとevent routingを維持、キャラvoice独立、WebAudio 1ch explicit/speakers（L/R平均）と字幕独立イベント。HTML5 fallbackで同等モノラルと断定しない。）／固定上流：goldfire/howler.js@v2.2.4 MIT、web-platform-tests/wpt@22ab5a1c4d0ae93c95b10c251a0192f6c8930cc8 BSD-3-Clause。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのAUDIO行。 
- **使用素材**：9制作仕様ID（legacySlot 3、characterBgm 6）。実ID、権利、既存素材/代替、後続利用はASSET_ASSIGNMENTSのowner=02-Gと指定要件のassetsを参照。
- **具体的な実作業**：
  - 旧3曲と6キャラ曲候補（Sparklin Labs原本等）を権利/試聴・波形/加工SHAで登録。画面別・キャラ別BGM切替、0〜2秒タイトル導入と開始、対戦・章・結果・ポーズ、再戦、試聴/復帰で旧音残り0。
  - master/BGM/SE/voice個別音量、mute/mono/字幕倍率・軽減、1BGM＋4foreground（声1枠内）＋1試聴。WebAudio explicit/speakersのモノラル化、HTML5フォールバックは同等と断言せず表示/再生検査。自動再生拒否の解除・復帰・音なし可読。
  - 各標準BGM復号・ループ2周以上、無音/音量変化/切替・警告の実アプリ内部試験。設定永続はI。
- **既存変更/利用予定ファイル**：`src/app/audio/bgm.mjs`、`src/app/audio/activation.mjs`、`src/app/audio/manager.mjs`、`scripts/produce-bgm.mjs`、`tests/unit/bgm.test.mjs`、`tests/browser/bgm.py`、`tests/browser/bgm_fallback.py`、`tests/browser/pulse_output.py`。
- **新規予定成果・ファイル**：`src/assets/audio/bgm/`、`docs/02/assets/bgm-production-manifest.json`。新規予定は未作成。既存責務に適合する場合は既存モジュールに統合し、理由・実パスを記録。
- **実行検査・期待・環境**：最終テスト 0群（なし（当工程範囲の必須部分検査を最終担当に引継ぎ））。先行部分検査 28群（TC-A04、TC-A05、TC-A06、TC-A07、TC-S01、TC-S02、TC-P02、TC-U03、TC-U04、TC-A09、TC-A11、TC-A12、TC-G01、E-VS-RESULT、E-VS-PAUSE、E-ABILITY-6、E-MODE-STORY、E-UI-ROUTES、E-UI-SELECTION、E-VIS-SCREEN、E-VIS-STAGE、E-VIS-TITLE、E-VIS-EVENT、E-AUDIO-VOICE、E-AUDIO-CHAIN、E-STORE-ASSET、E-WIN-PERF、E-PLAN-TRACE）。TEST_EXECUTION中のcase IDで入力/手順/期待/fixture SHA/環境を取得する。
- **合格条件**：
  - 旧3＋6曲の全ID・権利・波形/聴感、2周以上ループ、峰値≤1、0.95ゲイン、水増し再生/クリック/意図しない空白0、無音でも操作可。
  - 画面移行/試聴/復帰時1曲のみ、許可拒否時以前音の残留0。物理音と聞き分け最終L。
- **失敗・修正・再検査**：開始/停止sequence・出力波形・ループ境界・許可状態を比較し、旧再生管理と新曲の切替/モノラル/字幕/ポーズ回帰。
- **証拠保存**：`reports/02/02-G/`・ケース毎証拠・変更コミット・生ログ・再試験・旧回帰。GitHub保存と再取得一致。
- **次への条件**：当工程の必須実装・適用可能部分検査・割当最終試験・数値閾値・未解決0と保存確認の上でのみ 02-H。

### 02-H｜画像・連鎖SE・BGMの差し替え設定UI

- **目的**：92差し替え枠を安全にプレビュー・置換/初期化する設定UIと検証器を実装。
- **前提・依存**：02-G合格・保存再取得。後工程を先行実装しない。
- **主制作責任**：AUDIO-021、AUDIO-028、IMG-030、IMG-033、IMG-036、A-F20。関連要件 UI-011、UI-014、UI-016、AUDIO-021、AUDIO-025、AUDIO-026、AUDIO-028、IMG-030、IMG-032、IMG-033、IMG-034、IMG-036、IMG-037、INPUT-039、SET-044、SET-045、SET-046、SET-047、SET-048、TEST-050、TEST-052、TEST-054、TEST-055、A-F06、A-F08、A-F10、A-F14、A-F20、A-F21、A-F23、A-F26、A-F27、A-F28、A-F29、A-F30、A-F31。最終検収担当の要件 なし（後段で製品統合・最終検収）。
- **採用原本・版・直接依存**：旧選定原本 11参照（旧K/Mの選択は廃止記録のみ）。
  - FIT（object-fit-mathのfitAndPositionから背景 cover/anchor の式を適合、立ち絵/ピースの既存contain維持。背景差替えは既存プレビュー・保存。）／固定上流：nrkn/object-fit-math@e334ec3576e0c2a54b7826c4990454576aa93dbb MIT。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのFIT行。
  - SAVE（既存IDB atomic transaction＋版/schema/ID/容量検査、非圧縮JSON manifest＋Base64バイト。secure-json-parseのproto/constructor拒否・stable-stringifyの順序・base64の厳密境界・SHA256。外部送信なし、失敗時旧状態、ZIP未採用。）／固定上流：fastify/secure-json-parse@17b0c46516eb333de3627cd3a28f61a63ed51106 BSD-3-Clause、epoberezkin/fast-json-stable-stringify@49e230da2c84247b29ad4de02c9395793caefd15 MIT、feross/base64-js@cc3e1718a8868aa0bb0d9832fb345ed5ff51c939 MIT、web-platform-tests/wpt@22ab5a1c4d0ae93c95b10c251a0192f6c8930cc8 BSD-3-Clause。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのSAVE行。 
- **使用素材**：0制作仕様ID（新規独立素材制作なし）。実ID、権利、既存素材/代替、後続利用はASSET_ASSIGNMENTSのowner=02-Hと指定要件のassetsを参照。
- **具体的な実作業**：
  - 旧38＋追加54=92IDを固定、色・連鎖/SE/BGM・キャラベース/曲/能力SE・舞台背景7・画面背景16・盤面背景を個別/一括テーマで扱う。画像fit/anchor・文字/色記号維持、同キャラの全反応に同一ユーザー素材fallback。
  - 採用原本と既存draft/asset validationを継承。PNG等許可形式、サイズ/寸法/実デコード・音時間/波形、未知ID/破損/失敗の拒否、選択→検証→preview→取消または確定要求、assetId限定、試聴切替・URL破棄、旧値維持。
  - SAVE限定参照・検証を使う。バックアップ選択/プレビューの導線をDとIのIFへ結ぶ、外部通信なし。HはUI/候補検証、永続化完了はI。
- **既存変更/利用予定ファイル**：`src/app/assets/validate.mjs`、`src/app/assets/draft.mjs`、`src/app/ui/asset-editor.mjs`、`src/app/ui/asset-batch.mjs`、`tests/browser/assets.py`、`tests/browser/asset_ui.py`、`tests/browser/asset_acceptance.py`。
- **新規予定成果・ファイル**：`src/app/assets/catalog.mjs`、`src/app/ui/theme-editor.mjs`、`tests/unit/asset-catalog.test.mjs`。新規予定は未作成。既存責務に適合する場合は既存モジュールに統合し、理由・実パスを記録。
- **実行検査・期待・環境**：最終テスト 2群（TC-A09 多重再生・優先順位、TC-C05 フォーカス喪失・入力暴走）。先行部分検査 47群（TC-A04、TC-A05、TC-A06、TC-A07、TC-I01、TC-I02、TC-I03、TC-S01、TC-S02、TC-C01、TC-C02、TC-U01、TC-U02、TC-P01、TC-P02、TC-U03、TC-U04、TC-A11、TC-I04、TC-I05、TC-G01、TC-S03、TC-S04、TC-P03、E-VS-RESULT、E-VS-PAUSE、E-MODE-STORY、E-MODE-PROBLEM、E-MODE-DAILY、E-REPLAY、E-UI-ROUTES、E-UI-SELECTION、E-VIS-SCREEN、E-VIS-STAGE、E-VIS-PIECE、E-VIS-TITLE、E-VIS-EVENT、E-AUDIO-VOICE、E-INPUT-ALL、E-STORE-ASSET、E-STORE-SCHEMA、E-STORE-BACKUP、E-WIN-PACK、E-WIN-SECURITY、E-WIN-PERF、E-EXCLUDE、E-PLAN-TRACE）。TEST_EXECUTION中のcase IDで入力/手順/期待/fixture SHA/環境を取得する。
- **合格条件**：
  - 92ID全候補の個別置換/一括/取消/初期化、明示割当・プレビュー、無効/異常拒否、旧設定/他ID不変、URL/後着破棄、既存38全回帰。
  - 単品プレビューp95≤2秒/BGM≤5秒、実測未実施は未合格。永続/実機最終I/L。
- **失敗・修正・再検査**：ファイル形式/ヘッダ/実デコード/競合revision/画面状態を隔離し有効・無効・上下1byte境界と92ID対応、旧38回帰を再試験。
- **証拠保存**：`reports/02/02-H/`・ケース毎証拠・変更コミット・生ログ・再試験・旧回帰。GitHub保存と再取得一致。
- **次への条件**：当工程の必須実装・適用可能部分検査・割当最終試験・数値閾値・未解決0と保存確認の上でのみ 02-I。

### 02-I｜ブラウザ設定・カスタム素材の永続保存

- **目的**：実アプリのIndexedDB保存schemaをv2に移行し、10分類・92素材・復帰・安全なバックアップを実装。
- **前提・依存**：02-H合格・保存再取得。後工程を先行実装しない。
- **主制作責任**：SET-044、SET-045、SET-046、SET-047、SET-048、A-F26。関連要件 RULE-007、UI-013、UI-014、UI-016、AUDIO-021、AUDIO-025、AUDIO-026、AUDIO-028、IMG-030、IMG-033、IMG-036、IMG-037、INPUT-039、SET-044、SET-045、SET-046、SET-047、SET-048、TEST-052、TEST-054、TEST-055、A-F10、A-F13、A-F14、A-F20、A-F21、A-F22、A-F23、A-F26、A-F27、A-F28、A-F29、A-F30、A-F31。最終検収担当の要件 なし（後段で製品統合・最終検収）。
- **採用原本・版・直接依存**：旧選定原本 6参照（旧K/Mの選択は廃止記録のみ）。
  - REPLAY（採用するのは固定版RLE encode/runsLengthの原理、入力を逐次bounded復号、版/seed/tick/両者入力/状態 hash。ファイル完了/再生を記録と分離。）／固定上流：m2-md/input-recording-deterministic-replay@d3a7a44bd72ada089182d22d984df0e59bc0176f MIT、web-platform-tests/wpt@22ab5a1c4d0ae93c95b10c251a0192f6c8930cc8 BSD-3-Clause。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのREPLAY行。
  - SAVE（既存IDB atomic transaction＋版/schema/ID/容量検査、非圧縮JSON manifest＋Base64バイト。secure-json-parseのproto/constructor拒否・stable-stringifyの順序・base64の厳密境界・SHA256。外部送信なし、失敗時旧状態、ZIP未採用。）／固定上流：fastify/secure-json-parse@17b0c46516eb333de3627cd3a28f61a63ed51106 BSD-3-Clause、epoberezkin/fast-json-stable-stringify@49e230da2c84247b29ad4de02c9395793caefd15 MIT、feross/base64-js@cc3e1718a8868aa0bb0d9832fb345ed5ff51c939 MIT、web-platform-tests/wpt@22ab5a1c4d0ae93c95b10c251a0192f6c8930cc8 BSD-3-Clause。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのSAVE行。
  - STATS（固定の実績判定・既存結果イベント・一意recordID、再生や重複イベントは非加算。ネット順位・解放条件なし。）／固定上流：jwadhams/json-logic-js@c5c73601c90b11e98f6846609bac4dec203d1c18 MIT、json-logic/compat-tables@f8fffc3e7e4d1d40c73667a67cda342cea7d68ae Apache-2.0。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのSTATS行。 
- **使用素材**：0制作仕様ID（新規独立素材制作なし）。実ID、権利、既存素材/代替、後続利用はASSET_ASSIGNMENTSのowner=02-Iと指定要件のassetsを参照。
- **具体的な実作業**：
  - 旧schema1正常値、最高点epoch/max、旧10キー割当、旧38 Blobを保持しv2へ原子的移行。meta/settings/record/stats/history/replay/story/resume/problem/asset 10分類と版/epoch/revision/ruleVersion/seed/digest、記録の重複拒否。旧アプリの未知版拒否。
  - 旧IDB store/migration/settings-saveを利用。非圧縮JSON manifest＋厳密Base64、secure-json-parse/stable stringify/base64限定変換、SHA256。record時点のcommit/abort、パス越境・proto/constructor・未知版・破損・容量・競合は旧状態維持。ZIP/JTD別fixture非採用。
  - 素材64MiB、記録16MiB、replay1件2MiB、backup112MiB、全境界±1byte、個別/一括・初期化・再起動、選択復元。単独/練習/課題のみ中断、CPU対戦途中の永続保存なし。実mode recordの統合はK。
- **既存変更/利用予定ファイル**：`src/app/storage/store.mjs`、`src/app/storage/schema.mjs`、`src/app/storage/migration.mjs`、`src/app/ui/settings-save.mjs`、`tests/browser/storage.py`、`tests/browser/storage_acceptance.py`、`tests/browser/storage_capacity.py`、`tests/browser/storage_route_errors.py`、`tests/browser/storage_ui.py`。
- **新規予定成果・ファイル**：`src/app/storage/backup.mjs`、`src/app/storage/record-store.mjs`、`tests/unit/current-schema.test.mjs`、`tests/unit/backup-validation.test.mjs`。新規予定は未作成。既存責務に適合する場合は既存モジュールに統合し、理由・実パスを記録。
- **実行検査・期待・環境**：最終テスト 10群（TC-A04 連鎖音差し替え、TC-A07 音量設定、TC-I01 色別画像差し替え、TC-I02 画像設定永続化、TC-I03 不正画像入力、TC-S01 音源破損・容量不足、TC-C02 重複キー、TC-U02 結果と再挑戦、TC-A11 音声形式・破損・容量・試聴、TC-S04 外部送信・プライバシー）。先行部分検査 31群（TC-A05、TC-S02、TC-C01、TC-U01、TC-P01、TC-P02、TC-U04、TC-I05、TC-G01、TC-S03、E-VS-RESULT、E-VS-PAUSE、E-MODE-LIMIT、E-MODE-STORY、E-MODE-PROBLEM、E-MODE-DAILY、E-REPLAY、E-UI-ROUTES、E-UI-SELECTION、E-VIS-STAGE、E-VIS-PIECE、E-AUDIO-VOICE、E-INPUT-ALL、E-STORE-ASSET、E-STORE-SCHEMA、E-STORE-BACKUP、E-WIN-PACK、E-WIN-SECURITY、E-WIN-PERF、E-EXCLUDE、E-PLAN-TRACE）。TEST_EXECUTION中のcase IDで入力/手順/期待/fixture SHA/環境を取得する。
- **合格条件**：
  - 実DB commit/abort・別プロセス再起動、旧38＋全92・10分類の境界入力/正常/故障復元、旧値保持・外部送信/部分反映/確定前成功0。素材64/記録16/replay2/backup112MiB。
  - 単品保存p95≤2秒/一括64MiB≤10秒、試聴BGM≤5秒、現行の実mode記録経路K・物理環境L。
- **失敗・修正・再検査**：DB request vs transaction complete、旧revision/epoch、hash/容量、二重操作・電源断境界を実ログで特定し修正、原子性・migration/restart・不正backup全回帰。
- **証拠保存**：`reports/02/02-I/`・ケース毎証拠・変更コミット・生ログ・再試験・旧回帰。GitHub保存と再取得一致。
- **次への条件**：当工程の必須実装・適用可能部分検査・割当最終試験・数値閾値・未解決0と保存確認の上でのみ 02-J。

### 02-J｜PC表示・アクセシビリティとゲームパッド

- **目的**：PC表示・アクセシビリティ、物理パッドへの対応部品を完成し、16操作を全画面に統合する。
- **前提・依存**：02-I合格・保存再取得。後工程を先行実装しない。
- **主制作責任**：UI-017、INPUT-043、A-F19、A-F31。関連要件 RULE-007、RULE-009、UI-011、UI-013、UI-014、UI-015、UI-017、IMG-032、IMG-033、IMG-034、IMG-036、IMG-037、INPUT-038、INPUT-039、INPUT-041、INPUT-043、TEST-050、TEST-052、TEST-053、SHIP-058、A-F01、A-F02、A-F04、A-F06、A-F08、A-F09、A-F14、A-F19、A-F20、A-F28、A-F31。最終検収担当の要件 なし（後段で製品統合・最終検収）。
- **採用原本・版・直接依存**：旧選定原本 12参照（旧K/Mの選択は廃止記録のみ）。
  - NAV（既存FLOW、navigation、入力マッピングを共通選択状態へ拡張。roving-tabindexの方向・無効項目処理だけ参照、DOM独立イベント二重化禁止。）／固定上流：jakelazaroff/roving-tabindex@d48757107513b8a1f7dc591c9fab07a318941494 MIT。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのNAV行。
  - FIT（object-fit-mathのfitAndPositionから背景 cover/anchor の式を適合、立ち絵/ピースの既存contain維持。背景差替えは既存プレビュー・保存。）／固定上流：nrkn/object-fit-math@e334ec3576e0c2a54b7826c4990454576aa93dbb MIT。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのFIT行。 
- **使用素材**：0制作仕様ID（新規独立素材制作なし）。実ID、権利、既存素材/代替、後続利用はASSET_ASSIGNMENTSのowner=02-Jと指定要件のassetsを参照。
- **具体的な実作業**：
  - 旧パッド10操作＋能力1・合体候補前後と予約3・横メニュー2（合計16のD定義を厳守）。KeyboardEvent.code、標準bN/軸、deadzone0.1/押下0.5/解除0.4、旧Profile維持、追加衝突を未割当、1～2割当、機器分離・中立/明示再開、USB/Bluetooth。
  - 30画面のD配置、色以外記号/字幕・音なし可読、背景停止・演出軽減、文字拡大、48×48/8間隔、セル20dip、文字4.5:1・境界3:1。フォーカス・設定復旧と解像度不足で安全停止、96dpiと物理DPIは区別。
  - D状態とキーボード/マウス/ゲームパッドの共通Navigationを接続、モーダル/ファイル選択/戻り・入力二重/自動再開なし。キャラ格子全方向、選択器、M2有効入力要件、未割当案内。Jの注入/内部実行試験と物理検査Lを区別。
- **既存変更/利用予定ファイル**：`src/app/input/gamepad.mjs`、`src/app/input/gamepad-profile.mjs`、`src/app/input/actions.mjs`、`src/app/ui/gamepad-settings.mjs`、`src/app/ui/help.mjs`、`src/app/style.css`、`tests/unit/gamepad.test.mjs`、`tests/browser/gamepad.py`、`tests/browser/gamepad_settings.py`、`tests/browser/accessibility.py`、`tests/browser/browser_zoom.py`、`tests/browser/input_latency.py`。
- **新規予定成果・ファイル**：`tests/unit/current-input-profile.test.mjs`。新規予定は未作成。既存責務に適合する場合は既存モジュールに統合し、理由・実パスを記録。
- **実行検査・期待・環境**：最終テスト 9群（TC-A05 BGM画面遷移、TC-A06 自動再生拒否、TC-S02 ストレージ無効・破損、TC-C01 キー割当て、TC-C04 スマホ専用機能の非採用確認、TC-U01 タイトルと設定導線、TC-U03 小画面・視認性・演出軽減、TC-U04 設定・エラー導線とフォーカス復旧、TC-I04 色別画像と状態別の反映）。先行部分検査 33群（TC-M01、TC-I05、TC-G01、TC-S03、TC-P03、TC-P04、E-CPU-LEGAL、E-CPU-BUDGET、E-VS-ATTACK、E-VS-RESULT、E-VS-PAUSE、E-MODE-TRAIN、E-MODE-LIMIT、E-MODE-STORY、E-MODE-PROBLEM、E-MODE-DAILY、E-UI-ROUTES、E-UI-SELECTION、E-VIS-SCREEN、E-VIS-STAGE、E-VIS-PIECE、E-VIS-TITLE、E-VIS-EVENT、E-AUDIO-VOICE、E-AUDIO-CHAIN、E-INPUT-ALL、E-STORE-ASSET、E-STORE-SCHEMA、E-WIN-PACK、E-WIN-SECURITY、E-WIN-PERF、E-EXCLUDE、E-PLAN-TRACE）。TEST_EXECUTION中のcase IDで入力/手順/期待/fixture SHA/環境を取得する。
- **合格条件**：
  - 旧10＋新6、全操作割当/遷移/軸閾値/切断/再接続/誤入力/自動再開0、既存実DBと内部実行、旧10割当維持。模擬入力は実機合格ではない。
  - 全30画面144表示条件/画面（解像度6×OS倍率4×文字3×app zoom2）をJ/K/Lで全数検査。Jの適用部分を実測、物理DPI/USB/Bluetooth・全モードはL。
- **失敗・修正・再検査**：機器token→edge→状態→焦点→描画の同一時刻を確認、誤入力/mapping/解除/表示不足を修正し全16・旧10・表示境界・IDBプロファイルを再試験。
- **証拠保存**：`reports/02/02-J/`・ケース毎証拠・変更コミット・生ログ・再試験・旧回帰。GitHub保存と再取得一致。
- **次への条件**：当工程の必須実装・適用可能部分検査・割当最終試験・数値閾値・未解決0と保存確認の上でのみ 02-K。

### 02-K｜採用した追加モード・ルールの制作と検証（採否による）

- **目的**：CPU対戦・6キャラ・固有能力と論理合体・全採用モードを実製品として統合完成させる。
- **前提・依存**：02-J合格・保存再取得。後工程を先行実装しない。
- **主制作責任**：RULE-008、RULE-009、RULE-010、A-F01、A-F03、A-F09、A-F10、A-F12、A-F13、A-F14、A-F15、A-F16、A-F17、A-F21、A-F22、A-F23、A-F25、A-F29、A-F30、A-F32。関連要件 RULE-001、RULE-002、RULE-003、RULE-004、RULE-005、RULE-006、RULE-007、RULE-008、RULE-009、RULE-010、UI-012、UI-013、UI-015、UI-018、IMG-030、IMG-031、IMG-032、INPUT-040、INPUT-042、SET-044、TEST-049、TEST-053、TEST-055、A-F01、A-F02、A-F03、A-F04、A-F05、A-F06、A-F07、A-F08、A-F09、A-F10、A-F11、A-F12、A-F13、A-F14、A-F15、A-F16、A-F17、A-F18、A-F19、A-F20、A-F21、A-F22、A-F23、A-F24、A-F25、A-F26、A-F27、A-F28、A-F29、A-F30、A-F31、A-F32。最終検収担当の要件 RULE-001、RULE-002、RULE-003、RULE-004、RULE-005、RULE-006、RULE-009、UI-018、IMG-030、IMG-031、IMG-032、INPUT-042、A-F03、A-F11、A-F12、A-F13、A-F14、A-F15、A-F21、A-F22、A-F24、A-F25。
- **否定検査の独立担当**：UI-018、INPUT-042、A-F11、A-F24。製品機能として実装しない。
- **採用原本・版・直接依存**：旧選定原本 0参照（旧K/Mの選択は廃止記録のみ）。
  - CPU（既存Session/Pair/InputBuffer/Clockを二者で独立、CPUは合法BFS→固定予算の有限先読み。FIFOはyocto、評価優先度はtinyqueue、同点は固定キー。現行規定512/1024/2048総展開・64/128/256 per tick。探索状態を論理と分離し分割実行を第一選択（決定性）。専用Workerは測定の比較、非同期結果で勝敗を変えない。）／固定上流：sindresorhus/yocto-queue@72a8fa96a9d389765cdf2bb9c6daba8302fc375d MIT、mourner/tinyqueue@6f4349d466d79c6ccd3d243f26356efd65ac5b05 ISC、trekhleb/javascript-algorithms@85293e3e2b88f4d2ce330d956b139cf628aa1e82 MIT、web-platform-tests/wpt@22ab5a1c4d0ae93c95b10c251a0192f6c8930cc8 BSD-3-Clause。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのCPU行。
  - ATTACK（両者の解決イベント→同tick集約、旧受信FIFO→相互相殺→新受信登録→次tick以降安全境界、最大12個/波。送受状態はシリアライズ可能な配列と列カーソル、結果一回。）／固定上流：sindresorhus/yocto-queue@72a8fa96a9d389765cdf2bb9c6daba8302fc375d MIT、mourner/tinyqueue@6f4349d466d79c6ccd3d243f26356efd65ac5b05 ISC。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのATTACK行。
  - ABILITY（6能力のゲージ／発動／効果期限・無効・解除を既存Session状態とイベントに追加。同期tick・一回処理を優先。ソース参照の遷移ガード・lifecycleを利用、任意Promiseやタイマーを論理へ導入しない。）／固定上流：jakesgordon/javascript-state-machine@2ae84bbbaad13103be43b3e0a24c077002e2301a MIT。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのABILITY行。
  - FUSION（既存盤面4近傍走査を小群取得に適合し、別ruleVersionで可視2/3質量群・予約アンカー・核エンコード・重力・消去質量を適用。通常セルと得点は保持。）／固定上流：trekhleb/javascript-algorithms@85293e3e2b88f4d2ce330d956b139cf628aa1e82 MIT、syropian/autotile@dfaa49e1947cffb48abd1ee5b39b8d0d64dd5404 MIT。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのFUSION行。
  - REPLAY（採用するのは固定版RLE encode/runsLengthの原理、入力を逐次bounded復号、版/seed/tick/両者入力/状態 hash。ファイル完了/再生を記録と分離。）／固定上流：m2-md/input-recording-deterministic-replay@d3a7a44bd72ada089182d22d984df0e59bc0176f MIT、web-platform-tests/wpt@22ab5a1c4d0ae93c95b10c251a0192f6c8930cc8 BSD-3-Clause。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのREPLAY行。
  - TUTOR（既存FLOW/Sessionの操作・終了イベントを14課題の固定目標、完了ラッチ、世代照合、取消、再試行へ接続。時計は論理tick。）／固定上流：nilbuild/driver.js@7c442ae7e2722585de297ffe97b6e3e99e951b45 MIT。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのTUTOR行。
  - DAILY（Windowsローカル日付YYYY-MM-DDに固定版を加えた既定seed式、既存xorshift維持。taneのdayKey/日付境界の検証を参照。）／固定上流：johnmorrisdotca/tane@4916f3b5333d8d65e2af2e52ee94e05cd06092c1 MIT。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのDAILY行。
  - STATS（固定の実績判定・既存結果イベント・一意recordID、再生や重複イベントは非加算。ネット順位・解放条件なし。）／固定上流：jwadhams/json-logic-js@c5c73601c90b11e98f6846609bac4dec203d1c18 MIT、json-logic/compat-tables@f8fffc3e7e4d1d40c73667a67cda342cea7d68ae Apache-2.0。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのSTATS行。 
- **使用素材**：0制作仕様ID（新規独立素材制作なし）。実ID、権利、既存素材/代替、後続利用はASSET_ASSIGNMENTSのowner=02-Kと指定要件のassetsを参照。
- **具体的な実作業**：
  - 人とCPUの独立Session/盤面78セル・同開始seed別PRNG、共通60tick・同tick結果/引分・単戦/2先・再戦。B/Cの合法手BFS・固定予算/先読み、弱中強24/12/6tick・総512/1024/2048・per tick64/128/256、同点の固定キー・未来NEXTなし、失効自然落下。攻撃送受/相殺FIFO/安全配送、能力6人（リノ/セラ/ポム/ミハ/ヴァル/ネウ）・ゲージ/トークン/予約/期限の完全一致。
  - D/E/F/Gのタイトル・キャラ・舞台選択/両盤HUD・固有表情/声・音楽とイベントを実論理へ接続。全6×6組/7舞台、ランダム/前回選択、勝敗・引分・再戦・ポーズ/切断停止、E全36組を用いる。
  - 旧とことん、通常/M2 CPU、練習4/5色・18/36/60tick・アシスト、14教程、時間90/180秒・手数10/20・目標1000/5000/10000の課題、6×5章・章間保存/支援（2敗後次ラウンドだけ1段低下）、エディタ78セル/有限NEXT/合法正解操作/ローカル共有コード、日替わり/任意seed、実績7、ストーリー進捗・記録/統計/リプレイ。
  - Replay RLE/入力tick/CPU入力/Digest/版/seed/初期盤面/結果再現、再生でCPU再探索/記録加算なし。単独/練習/課題中断復元、対戦途中永続復元なし。I方式を実結果に接続、H置換・J操作を全経路で確認。
  - オンライン/LAN/ローカル2人/大会/お気に入り/協力/チーム/3人以上/多言語/解放条件等は実装せず、UI/保存/ネット/素材/導線への混入を否定検査。CPU同士は検査ハーネスのみ。
- **既存変更/利用予定ファイル**：`src/app/main.mjs`、`src/app/contracts.mjs`、`src/app/core/session.mjs`、`src/app/core/clock.mjs`、`src/app/core/board.mjs`、`src/app/ui/screens.mjs`、`src/app/ui/flow.mjs`、`src/app/render/board.mjs`、`src/app/audio/manager.mjs`、`src/app/storage/schema.mjs`、`src/app/storage/store.mjs`、`tests/unit/session-replay.test.mjs`、`tests/unit/scope.test.mjs`。
- **新規予定成果・ファイル**：`src/app/core/versus.mjs`、`src/app/core/modes.mjs`、`src/app/core/tutorial.mjs`、`src/app/core/story.mjs`、`src/app/core/problem.mjs`、`src/app/core/daily.mjs`、`src/app/core/replay.mjs`、`src/app/core/achievements.mjs`、`tests/unit/current-modes.test.mjs`、`tests/unit/versus.test.mjs`、`tests/desktop/current-modes.mjs`。新規予定は未作成。既存責務に適合する場合は既存モジュールに統合し、理由・実パスを記録。
- **実行検査・期待・環境**：最終テスト 16群（TC-M01 候補モードの採否と切替（条件付）、TC-U05 日本語以外のUI（採用時のみ）、E-CPU-LEGAL CPU合法手・BFS・公平性、E-VS-ATTACK 送信・相殺・受信FIFO、E-VS-RESULT 両盤・同時勝敗/再戦、E-ABILITY-6 6種類固有能力、E-FUSION-RESERVE 合体選択・予約・取消/再検証、E-FUSION-RESOLVE 合体後消去・重力・衝突/得点、E-MODE-TRAIN 練習・全モード条件/教程、E-MODE-LIMIT 時間・手数・スコア境界、E-MODE-STORY 6キャラ×5章・会話/支援、E-MODE-PROBLEM 問題エディタ・ローカルコード、E-MODE-DAILY 日替わり・任意seed・記録分離、E-REPLAY リプレイ・戦績/実績、E-VIS-PIECE 5色×16マスク・10核、E-EXCLUDE ユーザー除外・混入防止）。先行部分検査 24群（TC-P02、TC-M02、TC-A12、TC-I05、TC-G01、TC-P04、E-CPU-BUDGET、E-VS-PAUSE、E-UI-ROUTES、E-UI-SELECTION、E-VIS-SCREEN、E-VIS-STAGE、E-VIS-TITLE、E-VIS-EVENT、E-AUDIO-VOICE、E-AUDIO-CHAIN、E-INPUT-ALL、E-STORE-ASSET、E-STORE-SCHEMA、E-STORE-BACKUP、E-WIN-PACK、E-WIN-SECURITY、E-WIN-PERF、E-PLAN-TRACE）。TEST_EXECUTION中のcase IDで入力/手順/期待/fixture SHA/環境を取得する。
- **合格条件**：
  - K担当の全E純粋/Windows CI検査・TC-M01全条件、追加機能製品実行（キャラ選択→実CPU対戦→勝敗、モード毎終了/保存/再戦/リプレイ）、7盤面×3難度×10seed×2再生合法性。新ruleVersionで旧通常回帰、除外混入0。
  - 能力6/合体12/消去7/攻撃11/相殺7/配送3 fixture完全一致。CPU不正・直接配置・未来参照/二重結果/記録二重0。物理計測とUI全経路・性能はL、Kの未実施部品/統合テストを残さない。
- **失敗・修正・再検査**：固定seed/双方入力/tick/盤面/送受queue/ゲージ/質量/描画・記録digestから最初の差異を再現、B〜Jの影響点も同じK作業内で修正・対象工程回帰、全モード/旧通常を再試験。
- **証拠保存**：`reports/02/02-K/`・ケース毎証拠・変更コミット・生ログ・再試験・旧回帰。GitHub保存と再取得一致。
- **次への条件**：当工程の必須実装・適用可能部分検査・割当最終試験・数値閾値・未解決0と保存確認の上でのみ 02-L。

### 02-L｜横断テスト・不具合修正・回帰検証

- **目的**：現行exeをWindows CIとWin11物理端末で全横断検査・計測し、不合格を修正して回帰させる。
- **前提・依存**：02-K合格・保存再取得。後工程を先行実装しない。
- **主制作責任**：TEST-049、TEST-050、TEST-051、TEST-052、TEST-053、TEST-054、TEST-055。関連要件 RULE-001、RULE-002、RULE-003、RULE-004、RULE-005、RULE-006、RULE-007、RULE-008、RULE-009、RULE-010、UI-011、UI-012、UI-013、UI-014、UI-015、UI-016、UI-017、AUDIO-019、AUDIO-020、AUDIO-021、AUDIO-022、AUDIO-023、AUDIO-024、AUDIO-025、AUDIO-026、AUDIO-027、AUDIO-028、AUDIO-029、IMG-030、IMG-031、IMG-032、IMG-033、IMG-034、IMG-035、IMG-036、IMG-037、INPUT-038、INPUT-039、INPUT-040、INPUT-041、INPUT-043、SET-044、SET-045、SET-046、SET-047、SET-048、TEST-049、TEST-050、TEST-051、TEST-052、TEST-053、TEST-054、TEST-055、SHIP-056、SHIP-057、SHIP-058、SHIP-059、PLAN-060、PLAN-061、A-F01、A-F02、A-F03、A-F04、A-F05、A-F06、A-F07、A-F08、A-F09、A-F10、A-F12、A-F13、A-F14、A-F15、A-F16、A-F17、A-F18、A-F19、A-F20、A-F21、A-F22、A-F23、A-F25、A-F26、A-F27、A-F28、A-F29、A-F30、A-F31、A-F32。最終検収担当の要件 RULE-007、RULE-008、RULE-010、UI-012、UI-013、UI-014、UI-016、UI-017、AUDIO-019、AUDIO-020、AUDIO-021、AUDIO-022、AUDIO-023、AUDIO-024、AUDIO-025、AUDIO-026、AUDIO-027、AUDIO-028、AUDIO-029、IMG-033、IMG-035、IMG-036、IMG-037、INPUT-038、INPUT-039、INPUT-040、INPUT-041、SET-044、SET-045、SET-046、SET-047、SET-048、A-F01、A-F02、A-F04、A-F05、A-F06、A-F07、A-F08、A-F09、A-F10、A-F16、A-F17、A-F18、A-F19、A-F20、A-F23、A-F26、A-F27、A-F28、A-F29、A-F30、A-F31、A-F32。
- **採用原本・版・直接依存**：旧選定原本 10参照（旧K/Mの選択は廃止記録のみ）。
  - WIN（既存固定Electron 45.8.0/Packager20.3.1、secure chainpuzzle origin・許可パス・CSP・nodeIntegrationなし。構成ファイル/同梱SHA・Windows検査を維持。）／固定上流：electron/packager@58238ab4de7d15970b221c6a2bc4abfcf112b66a MIT、electron/electron@b1dad2fdbb528576588ece01aacefa587c9858b1 MIT。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのWIN行。 
- **使用素材**：0制作仕様ID（新規独立素材制作なし）。実ID、権利、既存素材/代替、後続利用はASSET_ASSIGNMENTSのowner=02-Lと指定要件のassetsを参照。
- **具体的な実作業**：
  - 固定Electron/Packager構成で実Windows x64 exe＋同梱DLL/権利、Linux内部検査とWindows Server 2025実exe、物理Win11 x64（既存対象4実PC及び低性能基準、USB/Bluetoothパッド、実音・DPI）を別々に記録。現環境未確保ならBLOCKED、模擬/CIで物理PASSを付けない。
  - 全86群の製品適用ケース、93IDと全93の旧61保持、30画面×144条件、192状態709辺29経路、36組、7舞台、60反応72声・80マスク10核、16入力、10保存分類・92素材/故障/再起動・全イベント/全モード。E 6更新期待値、旧不合格・過去CIログを保持し再検査。M固有の配布確認はM。
  - CPU強の両盤・最大素材/音・100差替え：2分warmup/5分×3、通常55fps以上/p95≤25ms、低性能30fps/≤50ms、512MiBピーク/256MiB復元/32MiB増分。100実有効入力・物理視覚応答、19×5物理音 p95≤80/max≤150、6曲/旧曲2周聴感。CPU難度3ペア×300試合・強対弱得点率≥55%/単調傾向、検査内CPU同士のみ。
  - cold p95≤3秒/warm≤1.5秒各10回、game≤32MiB/init≤3MiB、アプリランタイム容量別、権限/CSP/allowlist/contextIsolation/sandbox/Node無効/外部送信0、署名・Smart App Control・実机起動の制約はBLOCKED、セキュリティ弱体化禁止。
- **既存変更/利用予定ファイル**：`desktop/main.mjs`、`desktop/content.mjs`、`desktop/package.json`、`scripts/package-desktop.mjs`、`scripts/build.mjs`、`.github/workflows/02-l-cross-engine.yml`、`tests/desktop/windows-smoke.mjs`、`tests/desktop/windows-acceptance.mjs`、`tests/desktop/windows-realtime.mjs`、`tests/desktop/export-probes.py`。
- **新規予定成果・ファイル**：`docs/02/test-results/`、`docs/02/regression/`、`docs/02/performance/`、`reports/02/qa/`、`docs/02/physical-environments.json`。新規予定は未作成。既存責務に適合する場合は既存モジュールに統合し、理由・実パスを記録。
- **実行検査・期待・環境**：最終テスト 23群（TC-P02 回帰試験、TC-M02 対戦候補の採否・勝敗（条件付）、TC-A12 ボイス機能（採用時のみ）、TC-I05 一括テーマ・ユーザー背景（採用時のみ）、TC-G01 PCゲームパッド（必須）、TC-S03 保存データ旧版・輸出入（採用時）、E-CPU-BUDGET CPU上限・決定再現・難度差、E-VS-PAUSE CPU停止・時刻/切断回復、E-UI-ROUTES 192状態709辺・全29シナリオ、E-UI-SELECTION キャラ双方36組・固有情報、E-VIS-SCREEN 全30画面・表示/配色/焦点、E-VIS-STAGE 7舞台21層・全背景・Bテーマ、E-VIS-TITLE タイトル導入・ロゴ・待機、E-VIS-EVENT 18演出・60固有反応、E-AUDIO-VOICE 声72・キャラBGM6・字幕/モノラル、E-AUDIO-CHAIN 連鎖1〜39・新規SEと同期、E-INPUT-ALL 16アクション・捕捉/切断/再接続、E-STORE-ASSET 92ID個別・一括置換・欠損、E-STORE-SCHEMA 10記録分類・移行/中断/復帰、E-STORE-BACKUP バックアップ輸出入・破損/パス・容量、E-WIN-PACK Windows exe/オフライン/配布監査、E-WIN-SECURITY Electron境界/ローカルデータ/セキュリティ、E-WIN-PERF 双方盤面/CPU/音素材の性能回帰）。先行部分検査 6群（TC-P01、TC-P03、TC-P04、TC-P05、TC-P06、E-PLAN-TRACE）。TEST_EXECUTION中のcase IDで入力/手順/期待/fixture SHA/環境を取得する。
- **合格条件**：
  - 86群のLまでの最終ケース合格・全横断適用検査、未実施/BLOCKED/重大通常必須不具合0（M固有6群/引継ぎを除く）、物理実機/実音/入力/低性能含む既存閾値全合格。旧不合格を隠さず修正前後ログ。
  - CI/物理端末を別分類、最初の不一致の原因と修正・関連全回帰・最終exe再取得SHA、負荷数値と環境/時間/生ログ。
- **失敗・修正・再検査**：再現seed/機器/OS/実ビルド/SHA/実ログから製品・runner・機器・権限を切分け、原因修正して同条件再測定。全旧R01〜14＋影響先＋86の横断適用再試験。物理不足は停止。
- **証拠保存**：`reports/02/02-L/`・ケース毎証拠・変更コミット・生ログ・再試験・旧回帰。GitHub保存と再取得一致。
- **次への条件**：当工程の必須実装・適用可能部分検査・割当最終試験・数値閾値・未解決0と保存確認の上でのみ 02-M。

### 02-M｜03へ渡す公開用成果物と02完了判定

- **目的**：検証済みWindows成果とソース・素材・権利・説明・全検査証拠を03へ引き渡す。
- **前提・依存**：02-L合格・保存再取得。後工程を先行実装しない。
- **主制作責任**：SHIP-056、SHIP-057、SHIP-058、SHIP-059。関連要件 UI-011、UI-015、IMG-034、INPUT-043、SET-048、TEST-049、TEST-050、TEST-051、TEST-052、TEST-053、TEST-054、TEST-055、SHIP-056、SHIP-057、SHIP-058、SHIP-059、PLAN-060、PLAN-061、A-F31。最終検収担当の要件 UI-011、UI-015、IMG-034、INPUT-043、TEST-049、TEST-050、TEST-051、TEST-052、TEST-053、TEST-054、TEST-055、SHIP-056、SHIP-057、SHIP-058、SHIP-059、PLAN-060、PLAN-061。
- **採用原本・版・直接依存**：旧選定原本 3参照（旧K/Mの選択は廃止記録のみ）。
  - WIN（既存固定Electron 45.8.0/Packager20.3.1、secure chainpuzzle origin・許可パス・CSP・nodeIntegrationなし。構成ファイル/同梱SHA・Windows検査を維持。）／固定上流：electron/packager@58238ab4de7d15970b221c6a2bc4abfcf112b66a MIT、electron/electron@b1dad2fdbb528576588ece01aacefa587c9858b1 MIT。直接依存・通知の原本・SHA・上流試験はCODE_AND_DEPENDENCIESのWIN行。 
- **使用素材**：0制作仕様ID（新規独立素材制作なし）。実ID、権利、既存素材/代替、後続利用はASSET_ASSIGNMENTSのowner=02-Mと指定要件のassetsを参照。
- **具体的な実作業**：
  - 02-A〜L全合格と13作業の証拠、89残存/4否定、86群一意最終担当、491制作仕様・92置換枠・30画面全照合、未決定/必須未実施/不具合0。固定原本/ライセンス/配布通知と実生成作品/編集元/書出SHAを束ねる。
  - 検査済みWindows x64 exe＋同梱ファイルZIP、SHA256/版/ビルド再現コマンド/固定lock/ソース一覧/変更履歴/権利・クレジット/日本語マニュアル（全16操作/USB/Bluetooth/キャラ能力/合体/全モード/差替/復帰/バックアップ/オフライン/警告）、旧版回復手順。
  - Mは公開用候補と引継ぎまで。正式配布先公開/公開再取得/クリーン実PC起動/最終03完了判定は03で独立実行。GitHub Release作成・公開成功宣言・費用発生なし。
- **既存変更/利用予定ファイル**：`README.md`、`scripts/build.mjs`、`scripts/package-desktop.mjs`、`desktop/package.json`。
- **新規予定成果・ファイル**：`desktop-out/`、`dist/`、`docs/02/HANDOFF_TO_03.md`、`docs/02/RELEASE_MANIFEST.json`、`docs/02/TEST_SUMMARY.md`、`docs/02/README.md`、`docs/02/CHANGELOG.md`。新規予定は未作成。既存責務に適合する場合は既存モジュールに統合し、理由・実パスを記録。
- **実行検査・期待・環境**：最終テスト 6群（TC-P01 Windowsデスクトップ配布物、TC-P03 第三者権利とクレジット、TC-P04 操作説明・設定手順の検査、TC-P05 追加費用・サーバ依存の点検、TC-P06 01→02ロードマップ照合監査、E-PLAN-TRACE 01-F/Gへの資料・テスト継承）。先行部分検査 0群（なし）。TEST_EXECUTION中のcase IDで入力/手順/期待/fixture SHA/環境を取得する。
- **合格条件**：
  - 13/13作業の保存再取得・86/86適用検査・全実機/性能基準、89採用要件と4除外の非採用検査、491制作仕様/92ID/版・権利・容量/パス/説明一致。未合格/未実施/不明0。
  - 03の無料Windows配布・再取得SHA/クリーン実機起動・全機能回帰・権利/説明/旧版復帰を可能とする候補証拠。公開済み扱いしない。
- **失敗・修正・再検査**：成果物と検査ログのコミット/ビルドSHA/原本/ライセンス差を確認、再ビルドと影響する全検査・権利/説明照合、02-Mに留まる。
- **証拠保存**：`reports/02/02-M/`・ケース毎証拠・変更コミット・生ログ・再試験・旧回帰。GitHub保存と再取得一致。
- **次への条件**：当工程の必須実装・適用可能部分検査・割当最終試験・数値閾値・未解決0と保存確認の上でのみ 03 after full 02 gate。

## 全86テストの一意最終担当（旧54＋新32）

| ID・検査群 | 最終担当 | 元担当（変更時のみ） | 実行環境 |
|---|---|---|---|
| TC-R01 3個は消去されない | 02-B | — | node |
| TC-R02 4個は消える | 02-B | — | node |
| TC-R03 斜めは連結されない | 02-B | — | node |
| TC-R04 2組同時消去 | 02-B | — | node |
| TC-R05 2連鎖成立 | 02-B | — | node |
| TC-R06 全消し | 02-B | — | node |
| TC-R07 固定・壁際回転 | 02-B | — | node |
| TC-R08 ゲームオーバー | 02-B | — | node |
| TC-R09 得点期待値 | 02-B | — | node |
| TC-R10 時間とポーズ | 02-C | — | node+browser |
| TC-R11 3連鎖（正解盤面あり） | 02-B | — | node |
| TC-A01 1連鎖SE | 02-F | — | browser |
| TC-A02 2連鎖SE | 02-F | — | browser |
| TC-A03 連鎖音未割当て | 02-F | — | browser |
| TC-A04 連鎖音差し替え | 02-I | — | browser |
| TC-A05 BGM画面遷移 | 02-J | — | browser+physical |
| TC-A06 自動再生拒否 | 02-J | — | browser+physical |
| TC-A07 音量設定 | 02-I | — | browser |
| TC-I01 色別画像差し替え | 02-I | — | browser |
| TC-I02 画像設定永続化 | 02-I | — | browser+physical |
| TC-I03 不正画像入力 | 02-I | — | browser |
| TC-S01 音源破損・容量不足 | 02-I | — | browser |
| TC-S02 ストレージ無効・破損 | 02-J | — | browser+physical |
| TC-C01 キー割当て | 02-J | — | browser+physical |
| TC-C02 重複キー | 02-I | — | browser |
| TC-C03 キー長押しと同時 | 02-C | — | browser+physical |
| TC-C04 スマホ専用機能の非採用確認 | 02-J | — | scope |
| TC-U01 タイトルと設定導線 | 02-J | — | browser+physical |
| TC-U02 結果と再挑戦 | 02-I | — | browser |
| TC-P01 Windowsデスクトップ配布物 | 02-M | — | browser+physical |
| TC-P02 回帰試験 | 02-L | — | node+browser |
| TC-R12 盤面境界・NEXT・乱数 | 02-B | — | node |
| TC-R13 速度・固定猶予 | 02-C | — | node+browser |
| TC-R14 移動・回転・固定中の入力 | 02-C | — | node |
| TC-M01 候補モードの採否と切替（条件付） | 02-K | — | node+browser |
| TC-M02 対戦候補の採否・勝敗（条件付） | 02-L | 02-K：部分検査 | current linked E groups including Win11 physical; old target internal browser evidence retained |
| TC-U03 小画面・視認性・演出軽減 | 02-J | — | browser+physical |
| TC-U04 設定・エラー導線とフォーカス復旧 | 02-J | — | browser |
| TC-U05 日本語以外のUI（採用時のみ） | 02-K | — | scope |
| TC-A08 高連鎖SEの段階割当て | 02-F | — | browser |
| TC-A09 多重再生・優先順位 | 02-H | — | browser+physical |
| TC-A10 一般SE全イベント | 02-F | — | browser |
| TC-A11 音声形式・破損・容量・試聴 | 02-I | — | browser+physical |
| TC-A12 ボイス機能（採用時のみ） | 02-L | 02-K：部分検査 | current linked E groups including Win11 physical; old target internal browser evidence retained |
| TC-I04 色別画像と状態別の反映 | 02-J | — | browser |
| TC-I05 一括テーマ・ユーザー背景（採用時のみ） | 02-L | 02-K：部分検査 | current linked E groups including Win11 physical; old target internal browser evidence retained |
| TC-C05 フォーカス喪失・入力暴走 | 02-H | — | browser+physical |
| TC-G01 PCゲームパッド（必須） | 02-L | 02-J：部分検査 | Win11 physical + node mocks |
| TC-S03 保存データ旧版・輸出入（採用時） | 02-L | 02-J：部分検査 | current linked E groups including Win11 physical; old target internal browser evidence retained |
| TC-S04 外部送信・プライバシー | 02-I | — | browser |
| TC-P03 第三者権利とクレジット | 02-M | — | scope |
| TC-P04 操作説明・設定手順の検査 | 02-M | — | physical |
| TC-P05 追加費用・サーバ依存の点検 | 02-M | — | scope |
| TC-P06 01→02ロードマップ照合監査 | 02-M | — | scope |
| E-CPU-LEGAL CPU合法手・BFS・公平性 | 02-K | — | node+Windows CI |
| E-CPU-BUDGET CPU上限・決定再現・難度差 | 02-L | — | node+physical |
| E-VS-ATTACK 送信・相殺・受信FIFO | 02-K | — | node |
| E-VS-RESULT 両盤・同時勝敗/再戦 | 02-K | — | node+Windows CI |
| E-VS-PAUSE CPU停止・時刻/切断回復 | 02-L | — | node+Win11 physical |
| E-ABILITY-6 6種類固有能力 | 02-K | — | node+Windows CI |
| E-FUSION-RESERVE 合体選択・予約・取消/再検証 | 02-K | — | node+Windows CI |
| E-FUSION-RESOLVE 合体後消去・重力・衝突/得点 | 02-K | — | node |
| E-MODE-TRAIN 練習・全モード条件/教程 | 02-K | — | node+Windows CI |
| E-MODE-LIMIT 時間・手数・スコア境界 | 02-K | — | node+Windows CI |
| E-MODE-STORY 6キャラ×5章・会話/支援 | 02-K | — | node+Windows CI |
| E-MODE-PROBLEM 問題エディタ・ローカルコード | 02-K | — | node+Windows CI |
| E-MODE-DAILY 日替わり・任意seed・記録分離 | 02-K | — | node+Windows CI |
| E-REPLAY リプレイ・戦績/実績 | 02-K | — | node+Windows CI |
| E-UI-ROUTES 192状態709辺・全29シナリオ | 02-L | — | Windows CI+Win11 physical |
| E-UI-SELECTION キャラ双方36組・固有情報 | 02-L | — | Windows CI+Win11 physical |
| E-VIS-SCREEN 全30画面・表示/配色/焦点 | 02-L | — | Windows CI mock sizes + Win11 physical DPI representative |
| E-VIS-STAGE 7舞台21層・全背景・Bテーマ | 02-L | — | Windows CI+Win11 physical |
| E-VIS-PIECE 5色×16マスク・10核 | 02-K | — | node+Windows CI |
| E-VIS-TITLE タイトル導入・ロゴ・待機 | 02-L | — | Windows CI+Win11 physical |
| E-VIS-EVENT 18演出・60固有反応 | 02-L | — | Windows CI+Win11 physical |
| E-AUDIO-VOICE 声72・キャラBGM6・字幕/モノラル | 02-L | — | Windows CI+Win11 physical |
| E-AUDIO-CHAIN 連鎖1〜39・新規SEと同期 | 02-L | — | node+Windows CI+Win11 physical |
| E-INPUT-ALL 16アクション・捕捉/切断/再接続 | 02-L | — | Win11 physical+node mocks |
| E-STORE-ASSET 92ID個別・一括置換・欠損 | 02-L | — | Windows CI+Win11 physical |
| E-STORE-SCHEMA 10記録分類・移行/中断/復帰 | 02-L | — | Windows CI+Win11 physical |
| E-STORE-BACKUP バックアップ輸出入・破損/パス・容量 | 02-L | — | node+Windows CI+Win11 physical |
| E-WIN-PACK Windows exe/オフライン/配布監査 | 02-L | — | Windows Server 2025+Win11 physical |
| E-WIN-SECURITY Electron境界/ローカルデータ/セキュリティ | 02-L | — | Windows CI+Win11 physical |
| E-WIN-PERF 双方盤面/CPU/音素材の性能回帰 | 02-L | — | Win11 physical |
| E-EXCLUDE ユーザー除外・混入防止 | 02-K | — | scope |
| E-PLAN-TRACE 01-F/Gへの資料・テスト継承 | 02-M | — | scope |

TCの旧外部ブラウザ/Mac/スマホ条件はWindowsデスクトップ確定範囲に読み替える。Eの物理Win11・全数・実機条件を縮小しない。期待・操作・入力・fixtureは[TEST_EXECUTION.json](docs/01/title-revision-20261223/TEST_EXECUTION.json)の各IDに全文記載（旧期待は保存、6件だけ現行期待を優先）。品質基準は[01-E QUALITY_CRITERIA](docs/01/QUALITY_CRITERIA.md)の全既存数値と現行追加値。

## 全93要求の責任（実制作と最終検収を分ける）

| 要件 | 制作主担当 | 最終検収担当 |
|---|---|---|
| RULE-001 盤面 | 02-B | 02-K |
| RULE-002 組ぷよ | 02-B | 02-K |
| RULE-003 操作状態 | 02-B | 02-K |
| RULE-004 消去 | 02-B | 02-K |
| RULE-005 連鎖 | 02-B | 02-K |
| RULE-006 得点 | 02-B | 02-K |
| RULE-007 ゲーム状態 | 02-C | 02-L |
| RULE-008 難易度 | 02-K | 02-L |
| RULE-009 モード | 02-K | 02-K |
| RULE-010 対戦 | 02-K | 02-L |
| UI-011 タイトル | 02-D | 02-M |
| UI-012 ゲーム画面 | 02-E | 02-L |
| UI-013 ゲーム結果 | 02-D | 02-L |
| UI-014 設定画面 | 02-D | 02-L |
| UI-015 説明画面 | 02-D | 02-M |
| UI-016 エラー画面 | 02-D | 02-L |
| UI-017 アクセシビリティ | 02-J | 02-L |
| UI-018 多言語 | 対象外・02-K否定確認 | 02-K |
| AUDIO-019 連鎖別SE | 02-F | 02-L |
| AUDIO-020 SE管理 | 02-F | 02-L |
| AUDIO-021 SE差し替え | 02-H | 02-L |
| AUDIO-022 高連鎖時 | 02-F | 02-L |
| AUDIO-023 多重再生 | 02-F | 02-L |
| AUDIO-024 BGM | 02-G | 02-L |
| AUDIO-025 BGM差し替え | 02-G | 02-L |
| AUDIO-026 音量 | 02-G | 02-L |
| AUDIO-027 自動再生制限 | 02-F | 02-L |
| AUDIO-028 ファイル検証 | 02-H | 02-L |
| AUDIO-029 ボイス | 02-F | 02-L |
| IMG-030 色別ぷよ | 02-H | 02-K |
| IMG-031 状態別ぷよ | 02-E | 02-K |
| IMG-032 画像品質 | 02-E | 02-K |
| IMG-033 画像エラー | 02-H | 02-L |
| IMG-034 タイトル素材 | 02-D | 02-M |
| IMG-035 演出素材 | 02-E | 02-L |
| IMG-036 一括テーマ | 02-H | 02-L |
| IMG-037 ユーザー背景 | 02-E | 02-L |
| INPUT-038 PC操作 | 02-C | 02-L |
| INPUT-039 キー設定 | 02-C | 02-L |
| INPUT-040 連続入力 | 02-C | 02-L |
| INPUT-041 フォーカス | 02-D | 02-L |
| INPUT-042 スマホ操作 | 対象外・02-K否定確認 | 02-K |
| INPUT-043 ゲームパッド | 02-J | 02-M |
| SET-044 設定保存 | 02-I | 02-L |
| SET-045 画像・音声保存 | 02-I | 02-L |
| SET-046 破損時復旧 | 02-I | 02-L |
| SET-047 設定輸出入 | 02-I | 02-L |
| SET-048 個人データ | 02-I | 02-L |
| TEST-049 盤面テスト | 02-L | 02-M |
| TEST-050 表示テスト | 02-L | 02-M |
| TEST-051 音声テスト | 02-L | 02-M |
| TEST-052 差し替えテスト | 02-L | 02-M |
| TEST-053 操作テスト | 02-L | 02-M |
| TEST-054 障害系テスト | 02-L | 02-M |
| TEST-055 回帰テスト | 02-L | 02-M |
| SHIP-056 公開方式 | 02-M | 02-M |
| SHIP-057 権利 | 02-M | 02-M |
| SHIP-058 操作マニュアル | 02-M | 02-M |
| SHIP-059 無料運用 | 02-M | 02-M |
| PLAN-060 02詳細ロードマップ | 02-A | 02-M |
| PLAN-061 01証拠と照合 | 02-A | 02-M |
| A-F01 CPU対戦・対戦用進行 | 02-K | 02-L |
| A-F02 モード選択・対戦準備 | 02-D | 02-L |
| A-F03 対戦妨害・攻撃管理 | 02-K | 02-K |
| A-F04 複数キャラ選択と情報 | 02-D | 02-L |
| A-F05 キャラごとの固有表現 | 02-E | 02-L |
| A-F06 タイトルの動的演出 | 02-E | 02-L |
| A-F07 ピース同色接続・動き | 02-E | 02-L |
| A-F08 全画面の背景・デザイン | 02-E | 02-L |
| A-F09 全イベント演出・プレイヤー対CPU HUD | 02-K | 02-L |
| A-F10 対戦・キャラ設定とセーブ | 02-K | 02-L |
| A-F11 ローカル2人対戦 | 対象外・02-K否定確認 | 02-K |
| A-F12 連鎖・初心者練習／対話型チュートリアル | 02-K | 02-K |
| A-F13 時間制限・手数制限・スコア競争 | 02-K | 02-K |
| A-F14 キャラ別ストーリー・勝ち抜き・ラウンド戦 | 02-K | 02-K |
| A-F15 速度・色数・アシスト切替 | 02-K | 02-K |
| A-F16 動的難度調整・キャラ別CPU戦術 | 02-K | 02-L |
| A-F17 キャラ固有の特殊能力 | 02-K | 02-L |
| A-F18 ボイス、字幕、キャラ別音楽 | 02-G | 02-L |
| A-F19 背景停止・演出軽減・情報アクセシビリティ | 02-J | 02-L |
| A-F20 ステージ／背景選択、キャラ・外観テーマ差し替え | 02-H | 02-L |
| A-F21 問題エディタ・自作問題共有コード | 02-K | 02-K |
| A-F22 日替わり課題・同一seed挑戦 | 02-K | 02-K |
| A-F23 リプレイ・戦績／統計・記録比較 | 02-K | 02-L |
| A-F24 オンライン対戦・ルーム・オンラインランキング | 対象外・02-K否定確認 | 02-K |
| A-F25 協力・チーム・大会・特殊ルール | 02-K | 02-K |
| A-F26 保存データ・素材・設定の輸出入/バックアップ | 02-I | 02-L |
| A-F27 サウンドのモノラル／個別音量・字幕細分化 | 02-G | 02-L |
| A-F28 キャラクターランダム/前回選択（お気に入り対象外） | 02-D | 02-L |
| A-F29 多言語・実績・アンロック要素 | 02-K | 02-L |
| A-F30 失敗後の中途再開／即時再戦・同条件再挑戦 | 02-K | 02-L |
| A-F31 安全な設定復帰とディスプレイ・入力確認 | 02-J | 02-L |
| A-F32 論理セルの新規合体ルール | 02-K | 02-L |

## 02終了・03「完成」への引継ぎ条件

- [ ] 02-A〜Mの13すべてで実作業・必須合格・再取得。89残存機能と4全体除外/部分除外を確認、86検査群の全実施・未実施/BLOCKED/FAIL/不明0、全491素材/画面制作仕様・92置換・全状態の実動作照合。
- [ ] 原画・背景・演出/タイトル・キャラ選択・固有能力・論理合体・全モード・CPU対戦の実ゲーム制作と実音/物理パッド/Windows11 x64・低性能環境の実測全合格。既存の全通常ルール・得点/操作/音・保存の回帰合格。静的01資料、模擬入力、Windows CIは物理実機PASSの代替不可。
- [ ] Windows配布候補ZIP、exeと同梱品SHA、ソース/素材/編集元/版/全ライセンス、検査ログ・日本語操作マニュアル・差替・バックアップ・復帰手順・無料配布手順、03への引継ぎをMで完成。研究資料/未許諾/追加費用/ユーザー個人データ混入0。
- 03は別工程。正式な無料Windows配布先（GitHub Releases等）で実配布、ダウンロード再取得SHA、クリーンWin11実起動、オフライン/全機能/物理パッド/音/保存/説明/権利/版・旧版復元の検査。公開していないものを完成としない。
