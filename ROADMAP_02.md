# オリジナル落ち物連鎖パズル｜工程02「制作・検証」詳細ロードマップ【01-G再確定待ち】

**現行対象の変更（2026-12-17・ユーザー確認済み）：Windows 11 x64用デスクトップ `.exe`。外部ブラウザ（Safari/WebKit・Chrome/Edge/Firefox）とMacは製品対応・必須検証対象外。既存のゲーム本体と固定素材・保存・操作をElectron同梱Chromiumで利用する。旧PCブラウザ/GitHub Pagesの採用記録・実行証拠は履歴として保持し、現行配布/検査の指示として使用しない。現行仕様は [WINDOWS_DESKTOP_TARGET](docs/02/WINDOWS_DESKTOP_TARGET.md) を優先。**
更新：2026-12-17／wakazo1985/puyopuyo。これは制作手順であり実行結果ではない。**ROADMAP_01.md 16/16合格と保存再取得確認前は02開始禁止。** 製品試験の進捗はdocs/02/STATUS.mdを正本とする。Windowsデスクトップ専用、キーボード・マウスによるメニュー/設定・ゲームパッド必須。スマホ・タブレット・タッチ専用ゲーム操作なし。追加課金禁止。
## 2026-12-17 現行範囲の差分制作・検証責務（01-G再確定待ち）

**現在は01-Aを再開し、01の16条件再合格まで02の実装・合否更新と03進行を停止する。** 旧一人用の合格・仕様・テスト根拠は履歴。全採用機能の実コード、素材と権利、画面、期待値を01-A～Gで確定してから実施する。以下は現時点で判明した不足への担当割当てで、既存作業ID・順序・正常機能を維持する。

| 作業 | 追加で制作・検査する範囲（暫定、01-Gで確定） |
| --- | --- |
| 02-A | 追加要件・[全体ビジュアル仕様](docs/01/VISUAL_DESIGN_SCOPE.md)の確定版、採用原本・素材・権利・テスト・変更影響の受入、旧成果との照合。 |
| 02-B | 二盤面、対戦の確定ルール・乱数・攻撃/妨害・勝敗。接続表示の論理セル/得点を変更しない。キャラ能力差が採用される場合の確定ルール。 |
| 02-C | 両Session・同時進行・CPU合法入力/探索/難易度・確定された戦術特性、演出時計と論理時計の分離。 |
| 02-D | 承認された全体デザイン方針・全画面の背景/構図/文字/UI/配色・キャラ/ステージの差分を既存画面と統合。タイトル（ロゴ・動的背景・導入/待機/操作/場面転換・スキップ・軽減）、モード・CPU設定、キャラ選択と全場面の演出状態/入力/キャンセル/復帰。 |
| 02-E | 色別ピースの全16接続形状/合体表示・接地/変形/落下/消去/連鎖・全消し・攻撃/被弾、タイトル/全場面の完成用独自背景・盤面内側・枠・背景レイヤー/アニメーションの制作と描画・エフェクト、各キャラ固有の画像/表情/反応/採用アニメーション、双方盤面・既存差し替えとの統合。 |
| 02-F | 連鎖 SE19段・既存通常SEに加え、採用したタイトル/キャラ別音・選択/反応/対戦/勝敗の音と映像の同期。 |
| 02-G | タイトル/選択/プレイ/結果のBGM・遷移、採用されたキャラ別音楽・画面転換、軽減/無音/中断/復帰検査。 |
| 02-H | 既存38枠の維持、接続状態にも反映される色別画像、採用されたタイトル/キャラ/演出/背景・テーマ素材の差し替え・プレビュー・異常入力。 |
| 02-I | 既存保存と移行、選択キャラ・CPU難易度・採用記録・追加素材/演出設定/承認済み背景設定の実永続化。 |
| 02-J | ゲームパッド/PC操作の全新画面（タイトル、キャラ/CPU設定等）、入力応答、DPI・背景/盤面/文字の視認性・裁ち落とし・安全域・演出軽減。 |
| 02-K | キャラ選択・キャラ個性・CPU対戦の統合、接続表示・全場面の演出と再戦、採用モードの実動作・戦術/能力の採用時バランス検査。 |
| 02-L | 旧＋新要件の横断回帰、Windows exe上の全画面背景デザイン/演出・キャラ・ステージの当てはまり/連結全方向/キャラ個性/CPU対戦・物理パッド/音声/保存・性能。 |
| 02-M | 完成用exe・全機能検査証拠・操作/差し替え/キャラ/対戦方法・権利・配布情報を03へ。 |

旧ROADMAP_02本文内の単独一人用範囲の記述・旧テストの「対戦/AIが存在しない」期待・方向別接続画像なし・静的タイトル・専用ボイス不採用等の採否は現行確定ではない。01の再調査で確認・必要な仕様/テスト改訂を行う。旧テストIDや証拠を削除せず、既存の数値閾値を緩和せず、変更が必要な期待のみ01-E/Gの決定に従い02で更新する。新しい能力差や特定のボイス数量・演出形式は未決定。

## 目的・入力・順序
[AGENTS.md](AGENTS.md)、[ROADMAP_01.md](ROADMAP_01.md)、[01-F引継ぎ](docs/01/HANDOFF_TO_02.md)、[機能台帳](docs/01/FEATURE_MATRIX.md)、[全61行の照合](docs/01/HANDOFF_TRACE_CURRENT_20261216.json)、[採用技術](docs/01/TECH_RESELECTION_FINAL_20261216.json)、[素材正本](docs/01/assets/ASSET_MANIFEST.json)、[54テスト正本](docs/01/test_data/EXECUTION_CASE_CATALOG.json)、[性能](docs/01/QUALITY_CRITERIA.md)、[検証環境](docs/01/COMPATIBILITY_MATRIX.md)を入力とする。既存01確定仕様・採否・合格閾値を変更しない。
**02-A→02-B→02-C→02-D→02-E→02-F→02-G→02-H→02-I→02-J→02-K→02-L→02-M**。飛び越し・並行着手禁止。各作業は先行全合格、成果保存・再取得確認が前提。後続機能が必要な統合検査は責任工程で必須。前工程ではその責務のIF・単体・部分動作を実検査し、未実装の後続機能を成功と報告しない。後続に先送りできるのは元から後続が担当する機能のみ、当該工程の不具合は残さない。
## 検査環境の責務訂正（2026-12-17）
工程01-Gの実行可能性監査の不足を訂正する。製品仕様、13工程の順序、54テストの機能担当、数値・回数・最終品質条件は維持。F/G/Jで製品実装・実ブラウザ/信号・模擬入力の検査を完了し、物理デバイスでしか取得できない証拠の責務を既存の02-L実環境横断検査に限定する。機能の不具合、未実装、実行可能な試験の未実施は中間工程でBLOCKED/FAILのままとし先に進まない。02-Lの物理試験はNOT_RUNのまま記録し、実測合格前にM/03へ進めない。実DBはIで実ブラウザのIndexedDBを用いる（モック不可）。環境ごとの検査判定を混同しない。後続の責務分離を理由に既存テストや実測閾値を削除・緩和しない。

## 共通実行サイクル（13作業すべてに適用）
既存成果・main/AGENTS/STATUS/当作業正本と固定原本SHA・LICENSE確認→選択部品の再利用と必要最小差分→実装→対象入力・環境・期待値・実測値の検査→失敗時はログ/入力/処理/出力/権限/依存/時刻の比較で原因を特定→該当範囲の実修正→再検査と既合格作業/影響先回帰→実ログ・変更差分・コミット・合否を保存→再取得で証拠確認→次へ。FAIL/BLOCKEDをPASSに変更しない。実環境が確保できない場合は当作業BLOCKED、追加課金・管理者制限回避は禁止。未実施のテストはNOT_RUN。過去の参照実験は実製品検査ではない。
全作業の証拠: docs/02/evidence/<commit>/<environment>/<testId>/、TEST_AND_RELEASE_TEMPLATESの必須欄（作業/版/環境/入力/操作/期待/実測/合否/ログ/修正/再検査/回帰）。docs/02/STATUS.md を02-Aで作成し毎回更新。毎回回答の冒頭に現在工程・正式作業ID/名・具体作業、末尾に成果・合否・残件・保存確認。仕様・採否・合格条件・作業順を無断変更しない。
## 追加収集原本・依存関係
[選択部品・依存関係の確定](docs/01/CODE_DEPENDENCY_FINAL_20261216.md)と[参照台帳](docs/01/CODE_DEPENDENCY_FINAL_20261216.json)を各制作作業の追加入力にする。79参照、66ファイル、59直接依存辺、追加114原本の照合。01の16/16再確定・保存確認前は02開始禁止。

## 単一責務・実装境界
Bは論理盤面・ルール・乱数・得点、Cは60tick時計・セッション・論理操作/キー入力、Dは画面状態・DOM/焦点、Eは画像レンダラ・演出、FはSEを含む唯一のHowler管理、Gは同管理へのBGM/許可、Hは38枠候補と検証/UI、Iは唯一のIndexedDB保存と確定反映、Jは同論理入力へのパッドとPC視認性、Kは採用モード・キャラクター選択・CPU対戦の統合検査、Lは統合実測、Mは配布/引継ぎ。共通IFの所有者を変更する場合は元の責務と回帰を記録。盤面/時計/画面状態/音声/素材管理/DBを二重化しない。原本の全アプリ・他ゲームの画像や固有ルール・別ゲームエンジンを導入しない。
フォルダ: src/、tests/、scripts/、docs/01/（研究資料）、docs/02/（実行証拠）、dist/（配布候補）。記載ファイル名は02の制作時に用いる配置設計で、現時点では未作成。既存正常ファイルが存在すれば引継ぎ、同名の重複実装を禁止。配布先pathと素材IDはASSET_MANIFESTが正本。srcからdistへ承認済みファイルだけをコピー・変換。詳細な機械可読入力・原本path・各作業のテスト担当は[作業台帳](docs/01/ROADMAP_02_EXECUTION_20261216.json)。
## 実行環境・コマンド
Node 22.16.0 node:test、TypeScript 5.8.3、Python Playwright 1.57.0、FFmpeg n7.1.4固定参照（実バイナリ版/ビルド/SHAを記録）、既存Howler 2.2.4/idb-keyval 6.3.0。02-Aで実行ファイルを作成する。予定コマンド：`node scripts/build.mjs`、`node --test tests/unit/*.test.mjs`、`python -m http.server 8000 --bind 127.0.0.1 --directory stage`、`python tests/browser/run.py --browser chromium --url http://127.0.0.1:8000/puyopuyo/`（旧ブラウザ向けではなく既存内部Chromium回帰として維持）。stage/puyopuyoへdistを配置。新規 `node scripts/package-desktop.mjs` によりElectron45.8.0・Packager20.3.1固定のWindows x64 exeを生成。Windowsランナーで実exe起動、Windows11 x64実PCの物理パッド・実出力・性能を別途検査。物理PC・実DB・音声・管理者制限は未確認。既存性能/測定条件を維持。出典再確認： https://nodejs.org/download/release/latest-jod/docs/api/test.html 、https://playwright.dev/python/docs/browsers 、https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site （2026-12-16）。
## 02の制作・検証順

### 02-A｜01引継ぎ・技術/素材基盤の固定

- **目的**：固定原本・権利・再現可能な起動環境・単一インターフェースを確立する。
- **前提・依存**：01-16/16合格・保存確認。
- **対象機能**：共通基盤（全作業を支援）。対象画面・素材・期待値は対応台帳の各IDを参照。
- **01仕様・入力**：[HANDOFF_TO_02.md](docs/01/HANDOFF_TO_02.md)、[TECH_DEPENDENCIES.md](docs/01/TECH_DEPENDENCIES.md)、[TECH_RESELECTION_FINAL_20261216.json](docs/01/TECH_RESELECTION_FINAL_20261216.json)、[DEPLOY_PLAN.md](docs/01/DEPLOY_PLAN.md)、[COMPATIBILITY_MATRIX.md](docs/01/COMPATIBILITY_MATRIX.md)、[TEST_CASES.md](docs/01/TEST_CASES.md)。
- **採用コード・版・権利**：Howler 2.2.4 + idb-keyval 6.3.0／goldfire/howler.js@v2.2.4; jakearchibald/idb-keyval@v6.3.0／MIT / Apache-2.0。固定版の通知を保持。実起動・変換は02。 原本path・SHAは作業台帳に固定。
- **使用素材**：全38枠のmanifest・15 UI制作仕様・全原本は読み取り専用。Aでは標準素材の変換/全コピーはしない。
- **実装内容**：Howler固定distとidb-keyval固定TSを正式通知付きでローカル利用、TS5.8.3でESM化。Node22.16.0、Python Playwright1.57.0、FFmpeg n7.1.4制作参照版の確認（実バイナリ差は記録）。src/→dist/の静的ビルド、stage/puyopuyo/で相対URL起動、唯一の論理盤面/時計/入力/音声/素材/保存のIF契約を定義。後続の本体ロジックを先行実装しない。
- **作成・変更ファイル（予定）**：`src/index.html`、`src/app/main.mjs`、`src/app/contracts.mjs`、`src/app/vendor/`、`src/licenses/`、`src/THIRD_PARTY_NOTICES.md`、`scripts/build.mjs`、`tests/unit/smoke.test.mjs`、`tests/browser/run.py`、`README.md`。
- **検証方法・期待結果**：初期スモーク：固定原本SHA・権利・ESM構文・静的ローカル起動・相対URL・外部通信なし・ビルド再現性。TC-P01/P03/P05の基盤部分のみ。
- **担当テスト**：当作業完了時の最終担当 基盤・当作業範囲の部分検査。部分検査 TC-P01、TC-P03、TC-P05。関連機能の横断参照 なし（最終担当は下表。前工程の適用部分は必須）。
- **合格条件**：許可された対象開発環境でビルドと起動成功、初期HTTPリクエスト必要ファイル200、エラー0、固定版/通知/ハッシュ台帳一致、研究資料混入0、契約の重複0。未確保環境はBLOCKED。
- **失敗検知・修正・再検査・回帰**：依存版・import・相対パス・HTTP制限・通知漏れをログと入力SHAで切り分け。基盤の範囲だけ修正しビルド/起動/権利スモークを再実行。 共通サイクルを実行し証拠保存。基盤の修正前に保存した固定原本SHA・依存版・LICENSE一覧と照合し、クリーン再ビルド、静的localhost起動、必要ファイルHTTP200、相対URL、外部送信なし、配布対象外混入0を同じ環境・入力で再検査する。初回の基盤確立時は初期スモーク全項目を基準証拠として保存。
- **次作業へ進む条件**：当作業の適用範囲の必須試験・合格条件すべて成立、未解決の当作業必須不具合0、成果・実ログ・差分をGitHub保存・再取得確認後だけ次へ。後続範囲の最終テストは責任工程で必須。

### 02-B｜盤面・組ぷよ・消去・連鎖・得点のロジック

- **目的**：描画に依存しない唯一の盤面・ルール・得点を完成させる。
- **前提・依存**：02-A合格・保存確認。
- **対象機能**：RULE-001、RULE-002、RULE-003、RULE-004、RULE-005、RULE-006、TEST-049。対象画面・素材・期待値は対応台帳の各IDを参照。
- **01仕様・入力**：[RULE_SPEC.md](docs/01/RULE_SPEC.md)、[MODE_SCOPE.md](docs/01/MODE_SCOPE.md)、[RULE_FINAL_SCOPE_AUDIT_20261216.md](docs/01/RULE_FINAL_SCOPE_AUDIT_20261216.md)、[final-board-fixtures-20261216.json](docs/01/test_data/final-board-fixtures-20261216.json)、[high-chain-reference-20261216.json](docs/01/test_data/high-chain-reference-20261216.json)、[maximum-score-event-vector-20261216.json](docs/01/test_data/maximum-score-event-vector-20261216.json)、[rotation-contact-input-edge-final-20261216.json](docs/01/test_data/rotation-contact-input-edge-final-20261216.json)。
- **採用コード・版・権利**：PuyoW連結、PuyoSim重力・得点、puyoai移動・回転・接地／HJOW/puyow@c9779394bdf607d4c8c32136b8dda4111fd9e4f6; puyonexus/puyosim@7f009eb6419bb41be5232e016ca3f59081dffe8a; puyoai/puyoai@575068dffab021cd42b0178699d480a743ca4e1f／Apache-2.0 / MIT / MIT。既存18盤面・係数32一致、PuyoW回転3/6不一致。C++をJSに移植、座標・隠し段・接地を02で検証。 原本path・SHAは作業台帳に固定。
- **使用素材**：色ID A～E、盤面・係数・シード・正解イベント。画像/SEは論理IDだけ。
- **実装内容**：PuyoW findExplosionGroupsOnBoard、PuyoSim dropPuyo/clearBonus、puyoai moving stateの選択部品を同一6列×13論理段に適合。表示12段、軸y>=-1、子y>=-2・固定時破棄、4上下左右、重力→再評価、連鎖・全消し、通係数・安全整数飽和、3列目敗北。初手3色集合/5色独立生成、READY60tick完了時の初手/NEXT、軸最深到達段ソフト加点、接地30tick/再接地8回、壁床補正・クイックターン。固定シード/盤面/tick入力アダプタを用い、他エンジン二重導入なし。
- **作成・変更ファイル（予定）**：`src/app/core/board.mjs`、`src/app/core/pair.mjs`、`src/app/core/rules.mjs`、`src/app/core/random.mjs`、`src/app/core/score.mjs`、`tests/unit/rules.test.mjs`、`tests/unit/score.test.mjs`。
- **検証方法・期待結果**：node:testで固定盤面、最大得点イベント、19連鎖7盤面、上端・乱数・敗北・回転境界。TC-R01～R09/R11/R12のルール部分。R10/R13/R14の論理境界はCで時計統合。
- **担当テスト**：当作業完了時の最終担当 TC-R01、TC-R02、TC-R03、TC-R04、TC-R05、TC-R06、TC-R07、TC-R08、TC-R09、TC-R11、TC-R12。部分検査 TC-R10、TC-R13、TC-R14。関連機能の横断参照 TC-R08、TC-R12、TC-R11、TC-R07、TC-R14、TC-R10、TC-R13、TC-R01、TC-R02、TC-R03、TC-R04、TC-R05、TC-R06、TC-R09（最終担当は下表。前工程の適用部分は必須）。
- **合格条件**：確定正解の消去数・得点・残盤面・乱数・イベント完全一致、R05=420、R11=1240、19連鎖固定7盤面各175080、盤外/重複LOCKなし。算術上界185500を到達可能盤面としない。
- **失敗検知・修正・再検査・回帰**：盤面座標変換、探索連結、重力順、係数、乱数消費、固定を個別ログ比較して該当部品を修正。Bの全ルールテスト＋Aスモーク回帰。 共通サイクルを実行し証拠保存。全既合格作業の試験＋変更影響先（ルールTC-R01～R14はB/C完了範囲を常時再検査）。
- **次作業へ進む条件**：当作業の適用範囲の必須試験・合格条件すべて成立、未解決の当作業必須不具合0、成果・実ログ・差分をGitHub保存・再取得確認後だけ次へ。後続範囲の最終テストは責任工程で必須。

### 02-C｜ゲームループ・PC入力・ポーズ・NEXT

- **目的**：固定tickとPCキーの実入力をルールへ統合する。
- **前提・依存**：02-B合格・保存確認。
- **対象機能**：RULE-003、RULE-007、RULE-008、RULE-009、INPUT-038、INPUT-039、INPUT-040、INPUT-041、TEST-053。対象画面・素材・期待値は対応台帳の各IDを参照。
- **01仕様・入力**：[RULE_SPEC.md](docs/01/RULE_SPEC.md)、[CONTROL_SPEC.md](docs/01/CONTROL_SPEC.md)、[MODE_SCOPE.md](docs/01/MODE_SCOPE.md)、[integrated-clock-regression-20261216.json](docs/01/test_data/integrated-clock-regression-20261216.json)、[simultaneous-action-reference-20261216.json](docs/01/test_data/simultaneous-action-reference-20261216.json)、[gravity-clock-recheck-20261216.json](docs/01/test_data/gravity-clock-recheck-20261216.json)。
- **採用コード・版・権利**：Canvas Arcade入力部品 + 01-A固定整数時計／FabianoArthur/canvas-arcade@40f3707ba4d6fda420d27ee58cf76a0f6977327f／MIT。既存入力研究1009/1009、上流単独の時刻割当て不可。停止・実ブラウザ統合は02。 原本path・SHAは作業台帳に固定。
- **使用素材**：NEXTと盤面の論理ID、固定seedと操作列。
- **実装内容**：Canvas Arcade input.tsの押下/解放/clearを利用。固定60tick・36/3tick、DAS10/ARR3、入力優先順、同tickの両方向相殺、短押し取りこぼし防止、READY/消去/重力/ポーズ、250ms超安全停止、復帰解放待ち、NEXT1、リトライ新seed、TITLEへの破棄。ゲーム/メニュー10キーの一元マッピング。変更候補・検証契約のみ、確定保存UIはI、パッドの物理取得はJ。
- **作成・変更ファイル（予定）**：`src/app/core/clock.mjs`、`src/app/core/session.mjs`、`src/app/input/actions.mjs`、`src/app/input/keyboard.mjs`、`tests/unit/clock.test.mjs`、`tests/browser/keyboard.py`。
- **検証方法・期待結果**：20/30/60/120/144Hz同一入力再生と停止復帰、実PCキー・フォーカス、TC-R10/R13/R14、TC-C01/C02の入力契約、TC-C03/C05の操作。
- **担当テスト**：当作業完了時の最終担当 TC-R10、TC-R13、TC-R14、TC-C03。部分検査 TC-C01、TC-C02、TC-M01、TC-C05。関連機能の横断参照 TC-R07、TC-R14、TC-R10、TC-R13、TC-U01、TC-U02、TC-M01、TC-C01、TC-C03、TC-C05、TC-C02、TC-C04、TC-G01（最終担当は下表。前工程の適用部分は必須）。
- **合格条件**：全tick/入力/乱数/得点一致、押下0,10,13…、タイマー飛び・保持残留・回転連打暴走0、ポーズ/再開/リトライ仕様一致。保存を伴うC01/C02はIで最終、実機応答はL。
- **失敗検知・修正・再検査・回帰**：タイムスタンプ/イベント配送/保持集合/時刻基準の差をtick単位で追跡、入力・時計だけ修正。A～B全テストとCを再実行。 共通サイクルを実行し証拠保存。全既合格作業の試験＋変更影響先（ルールTC-R01～R14はB/C完了範囲を常時再検査）。
- **次作業へ進む条件**：当作業の適用範囲の必須試験・合格条件すべて成立、未解決の当作業必須不具合0、成果・実ログ・差分をGitHub保存・再取得確認後だけ次へ。後続範囲の最終テストは責任工程で必須。

### 02-D｜タイトル・プレイ・結果・設定画面の導線

- **目的**：全画面のDOM構造・焦点・単一画面状態の基盤を完成させる。
- **前提・依存**：02-C合格・保存確認。
- **対象機能**：RULE-007、RULE-009、UI-011、UI-012、UI-013、UI-014、UI-015、UI-016、UI-017、IMG-034、TEST-050。対象画面・素材・期待値は対応台帳の各IDを参照。
- **01仕様・入力**：[SCREEN_FLOW.md](docs/01/SCREEN_FLOW.md)、[UI_WIREFRAMES.md](docs/01/UI_WIREFRAMES.md)、[UI_FINAL_DESIGN_20261216.md](docs/01/UI_FINAL_DESIGN_20261216.md)、[UI_PC_SUPPLEMENT_20261216.md](docs/01/UI_PC_SUPPLEMENT_20261216.md)、[ui-pc-supplement-20261216.json](docs/01/test_data/ui-pc-supplement-20261216.json)、[MODE_SCOPE.md](docs/01/MODE_SCOPE.md)。
- **採用コード・版・権利**：DOM画面状態・メニュー、ネイティブdialog／ig7ninja/NEON-RUSH@070d0dfda895d0c56467148df1bd877c0f6ac500; focus-trap/focus-trap@5ee8e85ee800d07865e2a882fb7be04516ac091f; focus-trap/tabbable@777538ca3626f972bb29fdc0792d6716992873b0／MIT。NEON-RUSH固有importは使用しない。dialog基礎4/5の記録、Tab循環・状態統合は02。 原本path・SHAは作業台帳に固定。
- **使用素材**：ui.logo/titleBackground/boardFrame/boardBackground/nextFrame/scoreDigits/buttons/settings/pause/result/help/font/faviconの制作仕様。音/画像実素材は後続の責務。
- **実装内容**：NEON-RUSH Menu/GameStateの分岐、focus-trap/tabbable参考とネイティブdialog、Jeweled title/result/sceneCommon原本を用い、BOOT/TITLE/HELP/CREDITS/SETTINGS/PLAY/PAUSE/RESULT・確認/エラーを構成。90状態251経路の構造とコールバック契約を定義、未実装の素材・保存・パッド操作は成功を偽装せず無効/テスト用注入に限定。確定動作はH/I/Jで順次接続。日本語、仮称、公式素材なし。
- **作成・変更ファイル（予定）**：`src/app/ui/screens.mjs`、`src/app/ui/navigation.mjs`、`src/app/ui/dialog.mjs`、`src/app/ui/help.mjs`、`src/app/style.css`、`tests/browser/navigation.py`。
- **検証方法・期待結果**：DOM/キーボード・マウス遷移、確認/取消/戻り/焦点、TC-U01/U02/U03/U04/P04のD範囲。状態グラフを仕様と照合し後続経路は責任工程で実動作検査。
- **担当テスト**：当作業完了時の最終担当 基盤・当作業範囲の部分検査。部分検査 TC-U01、TC-U03、TC-U04、TC-P04、TC-M01、TC-U02。関連機能の横断参照 TC-R10、TC-U01、TC-U02、TC-R14、TC-M01、TC-A05、TC-A06、TC-P03、TC-U03、TC-I04、TC-S02、TC-U04、TC-C01、TC-P04、TC-G01、TC-S01（最終担当は下表。前工程の適用部分は必須）。
- **合格条件**：D対象実画面と遷移全件一致、旧プレイ残留0、フォーカス復帰/取消/タイトル復帰正常、文言と現在キー同期。未実装機能の成功表示0。全90状態の実連携はJ/L。
- **失敗検知・修正・再検査・回帰**：状態/イベント/戻り先/焦点/DOM重複を再現。画面責務内修正、A～CとD遷移回帰。 共通サイクルを実行し証拠保存。全既合格作業の試験＋変更影響先（ルールTC-R01～R14はB/C完了範囲を常時再検査）。
- **次作業へ進む条件**：当作業の適用範囲の必須試験・合格条件すべて成立、未解決の当作業必須不具合0、成果・実ログ・差分をGitHub保存・再取得確認後だけ次へ。後続範囲の最終テストは責任工程で必須。

### 02-E｜ぷよ画像・スキン表示と連鎖・消去演出

- **目的**：色ID画像レンダラと消去・落下等の表示を実装する。
- **前提・依存**：02-D合格・保存確認。
- **対象機能**：IMG-030、IMG-031、IMG-032、IMG-033、IMG-034、IMG-035。対象画面・素材・期待値は対応台帳の各IDを参照。
- **01仕様・入力**：[IMAGE_AND_SKIN_SPEC.md](docs/01/IMAGE_AND_SKIN_SPEC.md)、[ASSET_MANIFEST.json](docs/01/assets/ASSET_MANIFEST.json)、[ASSET_PRODUCTION_REFERENCE_20261216.md](docs/01/ASSET_PRODUCTION_REFERENCE_20261216.md)、[RULE_SPEC.md](docs/01/RULE_SPEC.md)、[UI_PC_SUPPLEMENT_20261216.md](docs/01/UI_PC_SUPPLEMENT_20261216.md)。
- **採用コード・版・権利**：sergiss Canvas描画 + FilePond fitToBounds + Jeweled Tween/粒子／sergiss/puyo-puyo@443137de379cb29f46b3c10c69c7d9f4b0a989e8; pqina/filepond-plugin-image-preview@0c0d97f43385d701253c58864317457abb9a93f4; lucasdaddiego/jeweled@3700742246037b1988023c14236042e58985429c／MIT。負dt/乱数分離/停止・縦横比は02。上流演出未実行。 原本path・SHAは作業台帳に固定。
- **使用素材**：5色PNG（128×128）、UI15制作仕様の描画部分、同一画像を落下/固定/NEXT/消去/影で共用。
- **実装内容**：sergiss render、FilePond fitToBounds、Jeweled animations/render選択部品。色IDの解決、標準画像・欠損時Canvas丸、90%contain、平滑化、記号、影alpha0.25とちぎり後位置、READY中NEXT空、12tick消去/6tick重力補間、連鎖/全消し表示、軽減時論理時間不変。候補画像を差し替えられる単一描画IF、ファイル選択/保存はH/I。テーマ機能は非採用。
- **作成・変更ファイル（予定）**：`src/app/render/board.mjs`、`src/app/render/effects.mjs`、`src/app/assets/resolve.mjs`、`src/assets/puyo/`、`tests/browser/render.py`。
- **検証方法・期待結果**：実ブラウザで標準5色/欠損/縦横比/透過/論理ID不変・NEXT/影/演出、TC-I04、I01/I03の描画部分、TC-U03。
- **担当テスト**：当作業完了時の最終担当 基盤・当作業範囲の部分検査。部分検査 TC-I01、TC-I03、TC-U03、TC-I04。関連機能の横断参照 TC-I01、TC-I02、TC-I03、TC-S02、TC-I04、TC-U01、TC-U03、TC-P03（最終担当は下表。前工程の適用部分は必須）。
- **合格条件**：5色ID一致、画像切れ/盤面外描画0、論理得点/消去時刻/乱数不変、READY/影/全消しの表示期待値一致。
- **失敗検知・修正・再検査・回帰**：画像デコード・fit・座標/DPR・演出時計・URL参照の差をログ/画像で切り分け、A～D＋R01～R14回帰。 共通サイクルを実行し証拠保存。全既合格作業の試験＋変更影響先（ルールTC-R01～R14はB/C完了範囲を常時再検査）。
- **次作業へ進む条件**：当作業の適用範囲の必須試験・合格条件すべて成立、未解決の当作業必須不具合0、成果・実ログ・差分をGitHub保存・再取得確認後だけ次へ。後続範囲の最終テストは責任工程で必須。

### 02-F｜連鎖段階別SEと効果音マッピング

- **目的**：19段階と11通常SEを単一音声管理に接続する。
- **前提・依存**：02-E合格・保存確認。
- **対象機能**：AUDIO-019、AUDIO-020、AUDIO-022、AUDIO-023、AUDIO-026、AUDIO-028、TEST-051。対象画面・素材・期待値は対応台帳の各IDを参照。
- **01仕様・入力**：[AUDIO_AND_CHAIN_SPEC.md](docs/01/AUDIO_AND_CHAIN_SPEC.md)、[ASSET_REPLACEMENT_SPEC.md](docs/01/ASSET_REPLACEMENT_SPEC.md)、[ASSET_MANIFEST.json](docs/01/assets/ASSET_MANIFEST.json)、[ASSET_PRODUCTION_REFERENCE_20261216.md](docs/01/ASSET_PRODUCTION_REFERENCE_20261216.md)、[QUALITY_CRITERIA.md](docs/01/QUALITY_CRITERIA.md)。
- **採用コード・版・権利**：Howler 2.2.4 + PuyoW音声仕様参照／goldfire/howler.js@v2.2.4; HJOW/puyow@c9779394bdf607d4c8c32136b8dda4111fd9e4f6／MIT / Apache-2.0。既存非再生契約7/7。実音と連鎖同期は02。上流音声資産を使わない。 原本path・SHAは作業台帳に固定。
- **使用素材**：連鎖19＋通常11、30原本→30 WAV予定パス、FFmpeg固定参照とCC0通知。
- **実装内容**：Howler固定版とPuyoW音声仕様参照、30 WAV PCM16/44100変換・全復号/峰値、連鎖ERASE1段1要求、通常11イベント、標準/共通/無音/破損代替、最大4SE優先、前段停止、セッション/イベントID重複拒否。Master/SE係数と音声許可の共通IF、BGMはG、差し替えUIはH。
- **作成・変更ファイル（予定）**：`src/app/audio/manager.mjs`、`src/app/audio/se.mjs`、`src/assets/audio/se/`、`tests/browser/se.py`。
- **検証方法・期待結果**：全19段の実デジタル出力・隣接18組の波形比較・実時間同期19×5回以上、30音源復号。物理出力同期と人間の隣接試聴は02-Lで同一条件を実測、TC-A01/A02/A03/A08/A09/A10、A04/A07/A11/S01の音声部分。
- **担当テスト**：当作業完了時の最終担当 TC-A01、TC-A02、TC-A03、TC-A08、TC-A10。部分検査 TC-A04、TC-A07、TC-A09、TC-A11、TC-S01。関連機能の横断参照 TC-A01、TC-A02、TC-A08、TC-A04、TC-A10、TC-A09、TC-A07、TC-S02、TC-A11、TC-S01、TC-A05、TC-A03、TC-A06（最終担当は下表。前工程の適用部分は必須）。
- **合格条件**：各段1要求・全30枠、同期p95<=80ms/max<=150ms、SE<=4、音源破損/無音でも論理時間不変、峰値<=1、隣接18組のデジタル信号差を記録。物理同期・聴感・段階識別の実測記録は02-Lの必須最終判定。音の選定変更は権利・ID維持。
- **失敗検知・修正・再検査・回帰**：イベント時刻、Howlロード/停止、優先キュー、変換ログと波形を比較。SE責務内修正、A～Eと音声/ルール回帰。 共通サイクルを実行し証拠保存。全既合格作業の試験＋変更影響先（ルールTC-R01～R14はB/C完了範囲を常時再検査）。
- **次作業へ進む条件**：当作業の適用範囲の必須試験・合格条件すべて成立、未解決の当作業必須不具合0、成果・実ログ・差分をGitHub保存・再取得確認後だけ次へ。後続範囲の最終テストは責任工程で必須。

### 02-G｜タイトル・プレイ・結果BGMと音声状態管理

- **目的**：画面別BGMと音声許可・音量の統合を完成する。
- **前提・依存**：02-F合格・保存確認。
- **対象機能**：AUDIO-024、AUDIO-025、AUDIO-026、AUDIO-027、TEST-051。対象画面・素材・期待値は対応台帳の各IDを参照。
- **01仕様・入力**：[AUDIO_AND_CHAIN_SPEC.md](docs/01/AUDIO_AND_CHAIN_SPEC.md)、[ASSET_MANIFEST.json](docs/01/assets/ASSET_MANIFEST.json)、[ASSET_PRODUCTION_REFERENCE_20261216.md](docs/01/ASSET_PRODUCTION_REFERENCE_20261216.md)、[UI_PC_SUPPLEMENT_20261216.md](docs/01/UI_PC_SUPPLEMENT_20261216.md)、[QUALITY_CRITERIA.md](docs/01/QUALITY_CRITERIA.md)。
- **採用コード・版・権利**：Howler 2.2.4／goldfire/howler.js@v2.2.4／MIT。実ブラウザ再生・画面遷移は02。NEON-RUSH音生成は比較のみ。 原本path・SHAは作業台帳に固定。
- **使用素材**：BGM3枠・標準2曲OGG＋2 WAV fallback、title/result標準共有だが保存ID独立。
- **実装内容**：HowlerのWebAudio/HTML5経路を使用、単一BGM・画面別切替、PAUSE位置保持、GAME_OVER停止、RESULT開始、全体ミュート/3音量、0.35BGM/各0.15SE×Master、4SE+BGM理論0.95。LOCKED/REQUEST/UNLOCKED/SUSPENDED、信頼されたクリック/キー、拒否・遅延・復帰・古いコールバック拒否。パッド許可IFを定義し実物はJ。試聴IFはH。フェード不採用。
- **作成・変更ファイル（予定）**：`src/app/audio/bgm.mjs`、`src/app/audio/activation.mjs`、`src/app/audio/manager.mjs`、`src/assets/audio/bgm/`、`tests/browser/bgm.py`。
- **検証方法・期待結果**：TC-A05/A06/A07/A09のBGM/許可/係数部分、2曲各2周の実時間デジタル波形（聴感・物理出力は02-Lで必須）、4SE+BGM実ピーク、WebAudio/HTML5フォールバック。保存と実パッド許可はI/J。
- **担当テスト**：当作業完了時の最終担当 基盤・当作業範囲の部分検査。部分検査 TC-A05、TC-A06、TC-A07、TC-A09。関連機能の横断参照 TC-A05、TC-A11、TC-S02、TC-A07、TC-A06、TC-G01、TC-A01、TC-A08、TC-A09、TC-A02、TC-A03、TC-A10（最終担当は下表。前工程の適用部分は必須）。
- **合格条件**：同時BGM<=1・SE<=4、峰値<=1、ループ異常・二重再生0、未許可でもプレイ、現在画面BGMのみ復帰。音量/許可の既存期待値一致。
- **失敗検知・修正・再検査・回帰**：画面状態、許可Promise/AudioContext、Howlerの停止/再生順・ループ/ゲインを切り分け、F音声とA～E全回帰。 共通サイクルを実行し証拠保存。全既合格作業の試験＋変更影響先（ルールTC-R01～R14はB/C完了範囲を常時再検査）。
- **次作業へ進む条件**：当作業の適用範囲の必須試験・合格条件すべて成立、未解決の当作業必須不具合0、成果・実ログ・差分をGitHub保存・再取得確認後だけ次へ。後続範囲の最終テストは責任工程で必須。

### 02-H｜画像・連鎖SE・BGMの差し替え設定UI

- **目的**：全38素材枠の選択・検証・プレビュー・割当てUIを実装する。
- **前提・依存**：02-G合格・保存確認。
- **対象機能**：UI-014、UI-016、AUDIO-019、AUDIO-021、AUDIO-025、AUDIO-028、IMG-030、IMG-033、SET-044、TEST-052、TEST-054。対象画面・素材・期待値は対応台帳の各IDを参照。
- **01仕様・入力**：[ASSET_REPLACEMENT_SPEC.md](docs/01/ASSET_REPLACEMENT_SPEC.md)、[IMAGE_AND_SKIN_SPEC.md](docs/01/IMAGE_AND_SKIN_SPEC.md)、[AUDIO_AND_CHAIN_SPEC.md](docs/01/AUDIO_AND_CHAIN_SPEC.md)、[ASSET_MANIFEST.json](docs/01/assets/ASSET_MANIFEST.json)、[SCREEN_FLOW.md](docs/01/SCREEN_FLOW.md)、[EXECUTION_CASE_CATALOG.json](docs/01/test_data/EXECUTION_CASE_CATALOG.json)。
- **採用コード・版・権利**：標準File/Blob/URL + PNG・WAV・MP3・Oggの選択部品／mattdesl/png-tools@65f34255f7a0ad6afa9be1b5e66394ea9aea0cbd; audiojs/decode@58c36d894fb2f59e0d943d61f1b584d2777db7a2; jmsansan/audiobox@6f89fca7eefb7367738454d64b329c96f4fd81bc; stacksjs/ts-audio@cc4e670c6e92cda56ab2df078d1e304781f6f59d; pqina/filepond-plugin-image-preview@0c0d97f43385d701253c58864317457abb9a93f4／MIT。既存MP3厳格試作11/11・Ogg18/18は履歴。完全検証・URL解放・rollbackは02。file-preview権利通知未確認、codec-parser LGPL、WASM依存未解決、music-metadata部分取得は非採用。 原本path・SHAは作業台帳に固定。
- **使用素材**：38枠、標準48サンプルから採用原本、権利確認済み生成fixtureと境界データ。
- **実装内容**：png-tools、audiojs WAV、audiobox MP3 frame、ts-audio Ogg page、FilePond fitToBoundsの選択部品＋ブラウザ完全復号。PNG1～1024px/2MiB、SE5秒/2MiB、BGM180秒/16MiB、1～2ch、合計64MiB。破損/無音/APNG/完全透明/非対応形式拒否、プレビュー/試聴1件、世代token、個別・一括明示ID、重複・未割当て・取消・初期化、候補と確定分離。保存IFに接続、Hのテスト用注入でcommit/abortを検証し実DBはI。製品に模擬成功を残さない。
- **作成・変更ファイル（予定）**：`src/app/assets/validate.mjs`、`src/app/assets/draft.mjs`、`src/app/ui/asset-editor.mjs`、`src/app/ui/asset-batch.mjs`、`tests/browser/assets.py`。
- **検証方法・期待結果**：TC-A04/A11/I01/I02/I03/S01/U04の選択/表示/内容検証部分、11実復号＋14境界の参考fixture、38ID個別/一括・取消・標準代替、64MiBと超過。 TC-C05の最終検査：フォーム入力・編集実画面がHで揃う。Cでは入力解除と短押下、Dでは画面焦点を検査。 TC-A09の最終検査：試聴連打の実UIはHで完成。F/Gでは同時再生・優先順位・ゲイン・停止を検査。
- **担当テスト**：当作業完了時の最終担当 TC-C05、TC-A09。部分検査 TC-A04、TC-A11、TC-I01、TC-I02、TC-S01、TC-U04、TC-I03。関連機能の横断参照 TC-U01、TC-U04、TC-S01、TC-S02、TC-A01、TC-A02、TC-A08、TC-A04、TC-A11、TC-A05、TC-I01、TC-I02、TC-I03、TC-A07、TC-C01、TC-G01、TC-S03、TC-P01（最終担当は下表。前工程の適用部分は必須）。
- **合格条件**：全38枠の候補/プレビュー・明示割当て・異常拒否、旧値維持、画像/音声が対象IDのみ、URL寿命・後着拒否。実永続化をHで合格扱いしない。
- **失敗検知・修正・再検査・回帰**：header/decoder/ファイル制限/候補世代/Blob参照/対象IDの差を記録、H限定修正、A～G全回帰。 共通サイクルを実行し証拠保存。全既合格作業の試験＋変更影響先（ルールTC-R01～R14はB/C完了範囲を常時再検査）。
- **次作業へ進む条件**：当作業の適用範囲の必須試験・合格条件すべて成立、未解決の当作業必須不具合0、成果・実ログ・差分をGitHub保存・再取得確認後だけ次へ。後続範囲の最終テストは責任工程で必須。

### 02-I｜ブラウザ設定・カスタム素材の永続保存

- **目的**：単一IndexedDBで全設定・素材・記録を原子的に永続化する。
- **前提・依存**：02-H合格・保存確認。
- **対象機能**：INPUT-039、SET-044、SET-045、SET-046、SET-047、SET-048、TEST-054。対象画面・素材・期待値は対応台帳の各IDを参照。
- **01仕様・入力**：[SETTINGS_AND_STORAGE_SPEC.md](docs/01/SETTINGS_AND_STORAGE_SPEC.md)、[ASSET_REPLACEMENT_SPEC.md](docs/01/ASSET_REPLACEMENT_SPEC.md)、[CONTROL_SPEC.md](docs/01/CONTROL_SPEC.md)、[UI_PC_SUPPLEMENT_20261216.md](docs/01/UI_PC_SUPPLEMENT_20261216.md)、[QUALITY_CRITERIA.md](docs/01/QUALITY_CRITERIA.md)。
- **採用コード・版・権利**：idb-keyval 6.3.0 + IndexedDB + idb-migrate移行部品／jakearchibald/idb-keyval@v6.3.0; browser-storage-com/idb-migrate@2e584c83923c367e46d4425a287385aeb70c0461／Apache-2.0 / MIT。既存模擬4/4。実DB未成功。blocked遅延・quota・移行は02。 原本path・SHAは作業台帳に固定。
- **使用素材**：38 asset:<id>、settings/meta/record、gamepad profileスキーマ。実保存fixture/容量境界。
- **実装内容**：idb-keyval6.3.0、idb-migrate abort/cursor参照、DB wakazo1985-puyopuyo-v1/store records/version1、revision/epoch・合計64MiB・atomic max、v0既知移行・未知版拒否。復号をtransaction外、complete後のみ反映、2タブ競合、quota/abort/blocked/10秒状態不明、初期化3分類・設定/音量/キー/素材を接続、パッドprofile永続化契約をJへ。Blob URL保存禁止、外部送信なし。
- **作成・変更ファイル（予定）**：`src/app/storage/store.mjs`、`src/app/storage/schema.mjs`、`src/app/storage/migration.mjs`、`src/app/ui/settings-save.mjs`、`tests/browser/storage.py`。
- **検証方法・期待結果**：許可されたlocalhostの実IndexedDBで再起動・全38枠・音量/キー・記録・初期化・旧版/将来版・破損・競合・容量・拒否。TC-A04/A07/A11/I01/I02/S01/S02/S03/S04/C01/C02/U04のI範囲。 TC-U02の最終検査：記録1回と実保存をIで照合。Dでは画面・新規初期化を検査。 TC-I03の最終検査：異常時に実保存旧データ維持までIで検査。Hで内容検証と候補拒否は必須。
- **担当テスト**：当作業完了時の最終担当 TC-A04、TC-A07、TC-A11、TC-I01、TC-I02、TC-S01、TC-S04、TC-C02、TC-U02、TC-I03。部分検査 TC-S02、TC-S03、TC-U04、TC-C01。関連機能の横断参照 TC-C01、TC-C02、TC-I02、TC-S02、TC-A04、TC-A07、TC-G01、TC-U04、TC-S01、TC-S03、TC-S04、TC-P01（最終担当は下表。前工程の適用部分は必須）。
- **合格条件**：実DB成功と再読込一致、原子性・旧値保持・revision/epoch/最高点max一致、確定前成功表示0、容量・時限・性能閾値維持、外部送信0。パッド実機と統合導線はJ/L。
- **失敗検知・修正・再検査・回帰**：IDB request/transaction complete/abort、DB版・キー・実Blobサイズ・revisionと競合再現を採取。制限回避なし。I修正後A～H回帰、実ブラウザIndexedDB未確保はBLOCKED（モック不可。物理端末上の横断実測は02-L）。 共通サイクルを実行し証拠保存。全既合格作業の試験＋変更影響先（ルールTC-R01～R14はB/C完了範囲を常時再検査）。
- **次作業へ進む条件**：当作業の適用範囲の必須試験・合格条件すべて成立、未解決の当作業必須不具合0、成果・実ログ・差分をGitHub保存・再取得確認後だけ次へ。後続範囲の最終テストは責任工程で必須。

### 02-J｜PC表示・アクセシビリティとゲームパッド

- **目的**：PCコントローラー必須・全画面のアクセシビリティと実機連携を完成する。
- **前提・依存**：02-I合格・保存確認。
- **対象機能**：UI-015、UI-017、INPUT-041、INPUT-042、INPUT-043、TEST-053。対象画面・素材・期待値は対応台帳の各IDを参照。
- **01仕様・入力**：[CONTROL_SPEC.md](docs/01/CONTROL_SPEC.md)、[UI_PC_SUPPLEMENT_20261216.md](docs/01/UI_PC_SUPPLEMENT_20261216.md)、[SETTINGS_AND_STORAGE_SPEC.md](docs/01/SETTINGS_AND_STORAGE_SPEC.md)、[COMPATIBILITY_MATRIX.md](docs/01/COMPATIBILITY_MATRIX.md)、[QUALITY_CRITERIA.md](docs/01/QUALITY_CRITERIA.md)、[WPT_GAMEPAD_TEST_REFERENCE_20261216.json](docs/01/WPT_GAMEPAD_TEST_REFERENCE_20261216.json)。
- **採用コード・版・権利**：Gamepad API + gamepad-manager軸、web-gamepad-starter入力、bind-manager割当、gamepad-rumble-kit中立待ち／gkjohnson/gamepad-manager@f36a0253c5d3e13403000d2b618752936f05ffc3; htlin222/web-gamepad-starter@9a7e7c54da2e4c3004ee979b0fa3fb31e2fcfcc4; materia79/bind-manager@9a7f83522ec683267d915c0fb394b118e9e21972; SpaceChakra/gamepad-rumble-kit@814f9e572eaa38c55c0e67873ac38de8a1e6c505／MIT。全Manager無変更導入不可。例外拒否、切断中立、実機、閾値は01-D/02既存条件維持。API標準mappingはMDN原典。 原本path・SHAは作業台帳に固定。
- **使用素材**：10操作、標準mapping、profile、全画面UI、90状態251辺。物理パッドとWPT原本（ハーネス参照のみ）。
- **実装内容**：gamepad-manager _setButton/軸、starter OR/edge、bind-manager割当て、rumble-kit中立待ち。0.1 radial deadzone/0.5押下/<0.4解除、標準初期10操作、1～2 token・重複拒否、非標準手動、複数台選択、切断/再接続/中立・明示再開、同型profile/永続indexなし、キー併用、許可成立/拒否をGのIFへ接続。全画面遷移、フォーカス、PC寸法120～240盤面・48px・8px・320設定・ズーム/文字/コントラスト/軽減、説明の動的同期。仮想タッチパッドなし。
- **作成・変更ファイル（予定）**：`src/app/input/gamepad.mjs`、`src/app/input/actions.mjs`、`src/app/ui/gamepad-settings.mjs`、`src/app/ui/help.mjs`、`src/app/style.css`、`tests/browser/gamepad.py`、`tests/browser/accessibility.py`。
- **検証方法・期待結果**：TC-G01実物（対象4実PC）、C04非採用、U01/U03/U04全導線・9サイズ×3倍率/200%/DPR、A06パッド音声許可、S02/S03パッド復元・P04説明、C03/C05再確認。 TC-I04の最終検査：実画像差替え・軽減設定とPC画面の統合がJで揃う。Eでは描画の実動作を検査。 TC-C01の最終検査：キー初期化とパッドprofileの独立確認がJで揃う。Iは実キーの保存/復元を必須検査。
- **担当テスト**：当作業完了時の最終担当 TC-G01、TC-C04、TC-U01、TC-U03、TC-U04、TC-A05、TC-A06、TC-S02、TC-S03、TC-I04、TC-C01。部分検査 TC-P04。関連機能の横断参照 TC-C01、TC-P04、TC-G01、TC-U03、TC-U04、TC-C05、TC-C04、TC-A06、TC-S03、TC-C02、TC-C03（最終担当は下表。前工程の適用部分は必須）。
- **合格条件**：全10操作・設定・再接続、ブラウザ上の入力・切断・再接続試験で誤入力/保持残留/自動再開0（物理パッドでの同一検査は02-L）、90状態251経路の適用可能な全経路、視認性・入力応答・保存/音声拒否回復の基準合格。実ブラウザ試験または実DBなしはBLOCKED。物理パッドの実機合格は02-L。
- **失敗検知・修正・再検査・回帰**：mapping/軸値/配列/選択index/保持入力/許可状態/viewport/焦点を実測で特定し、J責務内修正、A～Iの入力/ルール/音声/保存/UI回帰。 共通サイクルを実行し証拠保存。全既合格作業の試験＋変更影響先（ルールTC-R01～R14はB/C完了範囲を常時再検査）。
- **次作業へ進む条件**：当作業の適用範囲の必須試験・合格条件すべて成立、未解決の当作業必須不具合0、成果・実ログ・差分をGitHub保存・再取得確認後だけ次へ。後続範囲の最終テストは責任工程で必須。

### 02-K｜採用した追加モード・ルールの制作と検証（採否による）

- **目的**：必須のCPU対戦、キャラクター選択と01で採用した追加モード・ルールが開始から勝敗、再戦まで成立すること。既存一人用を維持する。
- **前提**：01-A～G再合格・全入力確定・02-A～Jの再評価と差分制作/検査合格。
- **対象機能**：旧RULE-009、RULE-010、UI-018、AUDIO-029、IMG-036、IMG-037および01で追加する全関連機能。採否・責任・詳細テストIDは01-G確定。
- **採用コード・版・権利／使用素材**：01-B/Cの固定版原本・依存・ライセンス、独自キャラクター、対戦用画像・音源、UI・保存資料・期待値。未収集/権利未確認・仕様未確定のまま02に入らない。
- **実装**：02-B～Jの単一所有部品を組み合わせ、モード・CPU・キャラ選択、決定、対戦、攻撃/勝敗、結果、再戦、中断・復帰を接続。採用追加モードも同じ契約で接続する。38枠、通常/連鎖SE・BGM、PC入力・保存を維持し、不要な全体作り直しを行わない。
- **検証**：CPUの合法入力・難易度・負荷・両者盤面と勝敗、キャラ選択／取消／変更／表示／復元、例外・対戦再開、既存一人用回帰を実行。TC-M01/M02/U05/A12/I05、C04/S03/P05および01-Eの追加試験を採用条件に対応付けて検査する。旧TC-M02の不存在期待は現行では使わない。
- **合格**：必須CPU対戦・キャラ選択・全採用追加モードの機能検査100%合格、既存製品機能/テストの欠落なし、未解決の当作業不具合0。非採用は現行で承認された範囲のみ検査。
- **失敗時**：該当責務のコード/素材/画面/入力/保存を修正し、影響テスト・A～J回帰を再実行。実検査証拠をGitHubへ保存・再取得してからLへ。旧02-K合格のログは履歴。

### 02-L｜横断テスト・不具合修正・回帰検証

- **目的**：全機能を横断し実環境・性能・障害・回帰の合格を確定する。
- **前提・依存**：02-K合格・保存確認。
- **対象機能**：TEST-049、TEST-050、TEST-051、TEST-052、TEST-053、TEST-054、TEST-055。対象画面・素材・期待値は対応台帳の各IDを参照。
- **01仕様・入力**：[TEST_CASES.md](docs/01/TEST_CASES.md)、[QUALITY_CRITERIA.md](docs/01/QUALITY_CRITERIA.md)、[COMPATIBILITY_MATRIX.md](docs/01/COMPATIBILITY_MATRIX.md)、[EXECUTION_CASE_CATALOG.json](docs/01/test_data/EXECUTION_CASE_CATALOG.json)、[TEST_AND_RELEASE_TEMPLATES.md](docs/01/TEST_AND_RELEASE_TEMPLATES.md)、[QA_PC_CURRENT_20261216.md](docs/01/QA_PC_CURRENT_20261216.md)。
- **採用コード・版・権利**：既存期待データ・node:test・Playwright + 上流テスト参照／上記固定版。Node 22.16.0 / Playwright 1.57.0／Apache-2.0 / MIT。実行は02。WPTは既存参照、権利通知保持。 原本path・SHAは作業台帳に固定。
- **使用素材**：全54ケース・全53素材/UI・実測fixture、WPT/上流テスト原本。
- **実装内容**：Node決定的テストとPlaywright1.57.0、Windows11 x64上の実デスクトップexe（同梱Chromium）、外部ブラウザ不要、物理入力/音声（02-Fの19段×5同期p95<=80ms/max<=150ms、隣接18組の人間試聴・段階識別、02-Gの2曲各2周の聴感・ループ、02-Jの全10操作・物理パッド切断/再接続・誤入力/保持残留/自動再開0）、障害注入、全38差し替え・実DB、90画面導線・アクセシビリティ。品質基準の測定条件・回数・閾値をそのまま使用。実装漏れ/不具合は責務ファイルへ戻って限定修正、先行合格を再検査して維持。
- **作成・変更ファイル（予定）**：`desktop/`、`scripts/package-desktop.mjs`、`tests/desktop/`、`tests/unit/`、`tests/browser/`（内部回帰）、`.github/workflows/02-l-cross-engine.yml`（Windows exe検査）、`docs/02/test-results/`、`docs/02/regression/`、`docs/02/performance/`。
- **検証方法・期待結果**：全54 IDのうち02製品/非採用検査を実行、TC-P01ローカル、TC-P02全回帰、P03～P06の準備を検査。パッケージ実exe起動/永続保存/標準素材・差替え・音声・操作・セキュリティ、物理実機を検査。最終説明/配布物と配布再取得はM/03の条件を区別。
- **担当テスト**：当作業完了時の最終担当 TC-P02。部分検査 TC-P01、TC-P03、TC-P04、TC-P05、TC-P06。関連機能の横断参照 TC-R01、TC-R02、TC-R04、TC-R05、TC-R11、TC-R03、TC-R06、TC-R07、TC-R08、TC-R09、TC-R12、TC-R13、TC-R14、TC-U01、TC-U02、TC-U03、TC-A01、TC-A05、TC-A08、TC-A09、TC-A02、TC-A03、TC-A06、TC-A07、TC-A10、TC-A11、TC-A04、TC-I01、TC-I02、TC-C01、TC-C04、TC-G01、TC-C02、TC-C03、TC-C05、TC-S01、TC-S02、TC-S03、TC-U04、TC-P01、TC-P02（最終担当は下表。前工程の適用部分は必須）。
- **合格条件**：必須機能・性能・実機合格、重大/通常必須仕様不具合0、未実施/BLOCKED0（M/03固有の成果・公開検査を除く）、全実測と回帰ログ保存。品質数値を緩和しない。
- **失敗検知・修正・再検査・回帰**：失敗環境・seed/fixture/時刻・実出力・コミットを照合、責務元へ限定修正、影響全テスト＋R01～R14＋既合格全範囲を再実行、FAIL/BLOCKEDのままMへ進まない。 共通サイクルを実行し証拠保存。全既合格作業の試験＋変更影響先（ルールTC-R01～R14はB/C完了範囲を常時再検査）。
- **次作業へ進む条件**：当作業の適用範囲の必須試験・合格条件すべて成立、未解決の当作業必須不具合0、成果・実ログ・差分をGitHub保存・再取得確認後だけ次へ。後続範囲の最終テストは責任工程で必須。

### 02-M｜03へ渡す公開用成果物と02完了判定

- **目的**：02完了を証拠で確定し03へ検査済みWindowsデスクトップ配布物を渡す。
- **前提・依存**：02-L合格・保存確認。
- **対象機能**：SHIP-056、SHIP-057、SHIP-058、SHIP-059、PLAN-060、PLAN-061。対象画面・素材・期待値は対応台帳の各IDを参照。
- **01仕様・入力**：[DEPLOY_PLAN.md](docs/01/DEPLOY_PLAN.md)、[TEST_AND_RELEASE_TEMPLATES.md](docs/01/TEST_AND_RELEASE_TEMPLATES.md)、[HANDOFF_TO_02.md](docs/01/HANDOFF_TO_02.md)、[HANDOFF_TRACE_CURRENT_20261216.json](docs/01/HANDOFF_TRACE_CURRENT_20261216.json)、[QUALITY_CRITERIA.md](docs/01/QUALITY_CRITERIA.md)。
- **採用コード・版・権利**：Electron v45.8.0（MIT＋Chromium等の同梱通知）、@electron/packager v20.3.1（BSD-2-Clause、ビルド用）。既存静的distはゲームペイロードとして維持し、GitHub Pagesは不採用。
- **使用素材**：採用素材38枠の標準原本・生成WAV・UI15、選択部品と必須ライセンスのみ。
- **実装内容**：検査済みChainPuzzle.exeと必須DLL・resources/app/game・ライセンスをZIPで配布可能にする。ゲーム本体≤32MiBと初期読込≤3MiBの既存内容基準を維持、Electronバイナリの別計測（上限外扱いは形式変更に由来）。全ファイルSHA256・バージョン・操作説明/変更履歴・旧版復帰手順、研究原本・テスト・ユーザーBlob・秘密情報・外部API混入0。公開は03だけ。
- **作成・変更ファイル（予定）**：`desktop-out/`、`dist/`、`docs/02/HANDOFF_TO_03.md`、`docs/02/RELEASE_MANIFEST.json`、`docs/02/TEST_SUMMARY.md`、`docs/02/README.md`。
- **検証方法・期待結果**：TC-P01のローカル配布検査、P03権利、P04説明だけで全操作、P05無料/サーバ依存、P06全引継ぎ照合、P02回帰。03で配布物を再取得してSHA一致・クリーン起動・旧版復帰を別判定。
- **担当テスト**：当作業完了時の最終担当 TC-P01、TC-P03、TC-P04、TC-P05、TC-P06。部分検査 なし。関連機能の横断参照 TC-P01、TC-P03、TC-P04、TC-P05、TC-P06（最終担当は下表。前工程の適用部分は必須）。
- **合格条件**：全54 IDの02該当検査合格・不具合/未決/未実施0、採用環境実機合格、dist内容/権利/容量/パス/説明/版/ログ一致、03実行可能。公開未実施を成功としない。
- **失敗検知・修正・再検査・回帰**：manifest/パス/HAR/権利/再現コマンド/テスト記録で差を特定、該当責務へ限定修正しL全回帰とM再検査。GitHub Release/Pages設定は触らない。 共通サイクルを実行し証拠保存。全既合格作業の試験＋変更影響先（ルールTC-R01～R14はB/C完了範囲を常時再検査）。
- **次作業へ進む条件**：当作業の適用範囲の必須試験・合格条件すべて成立、未解決の当作業必須不具合0、成果・実ログ・差分をGitHub保存・再取得確認後だけ次へ。後続範囲の最終テストは責任工程で必須。

## 全54テストの責任工程（02の適用部分）
TC-P01の03配布再取得・クリーン起動再検査は別。Lは全適用ケースを横断再検査、Mは配布・引継ぎ最終確認。部分検査で最終合格を代替しない。

| テストID | 最終担当 | 期待・合否条件の正本 |
|---|---|---|
| TC-R01 | 02-B | [3個は消去されない](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-R02 | 02-B | [4個は消える](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-R03 | 02-B | [斜めは連結されない](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-R04 | 02-B | [2組同時消去](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-R05 | 02-B | [2連鎖成立](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-R06 | 02-B | [全消し](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-R07 | 02-B | [固定・壁際回転](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-R08 | 02-B | [ゲームオーバー](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-R09 | 02-B | [得点期待値](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-R10 | 02-C | [時間とポーズ](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-R11 | 02-B | [3連鎖（正解盤面あり）](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-A01 | 02-F | [1連鎖SE](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-A02 | 02-F | [2連鎖SE](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-A03 | 02-F | [連鎖音未割当て](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-A04 | 02-I | [連鎖音差し替え](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-A05 | 02-J | [BGM画面遷移](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-A06 | 02-J | [自動再生拒否](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-A07 | 02-I | [音量設定](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-I01 | 02-I | [色別画像差し替え](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-I02 | 02-I | [画像設定永続化](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-I03 | 02-I | [不正画像入力](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-S01 | 02-I | [音源破損・容量不足](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-S02 | 02-J | [ストレージ無効・破損](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-C01 | 02-J | [キー割当て](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-C02 | 02-I | [重複キー](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-C03 | 02-C | [キー長押しと同時](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-C04 | 02-J | [スマホ専用機能の非採用確認](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-U01 | 02-J | [タイトルと設定導線](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-U02 | 02-I | [結果と再挑戦](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-P01 | 02-M | [Windowsデスクトップ配布物](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-P02 | 02-L | [回帰試験](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-R12 | 02-B | [盤面境界・NEXT・乱数](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-R13 | 02-C | [速度・固定猶予](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-R14 | 02-C | [移動・回転・固定中の入力](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-M01 | 02-K | [候補モードの採否と切替（条件付）](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-M02 | 02-K | [CPU対戦・勝敗の旧テスト定義（01-Eで現採用仕様に改訂）](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-U03 | 02-J | [小画面・視認性・演出軽減](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-U04 | 02-J | [設定・エラー導線とフォーカス復旧](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-U05 | 02-K | [日本語以外のUI（採用時のみ）](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-A08 | 02-F | [高連鎖SEの段階割当て](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-A09 | 02-H | [多重再生・優先順位](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-A10 | 02-F | [一般SE全イベント](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-A11 | 02-I | [音声形式・破損・容量・試聴](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-A12 | 02-K | [ボイス機能（採用時のみ）](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-I04 | 02-J | [色別画像と状態別の反映](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-I05 | 02-K | [一括テーマ・ユーザー背景（採用時のみ）](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-C05 | 02-H | [フォーカス喪失・入力暴走](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-G01 | 02-J | [PCゲームパッド（必須）](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-S03 | 02-J | [保存データ旧版・輸出入（採用時）](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-S04 | 02-I | [外部送信・プライバシー](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-P03 | 02-M | [第三者権利とクレジット](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-P04 | 02-M | [操作説明・設定手順の検査](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-P05 | 02-M | [追加費用・サーバ依存の点検](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |
| TC-P06 | 02-M | [01→02ロードマップ照合監査](docs/01/test_data/EXECUTION_CASE_CATALOG.json) |

## 02終了・03「完成」への引継ぎ条件
- [ ] 13作業すべて実装/検査/修正/回帰/保存再取得合格（KはCPU対戦・キャラ選択と全採用モードの実動作確認）。
- [ ] 全54 IDの02適用範囲合格、54必須欄・証拠、FAIL/BLOCKED/NOT_RUNの02必須残り0。全61機能と38差替え枠、15UI制作仕様、90状態を照合。
- [ ] 画像・19段SE・11通常SE・BGM3・保存/復元/初期化・PCキー/パッド・音声許可・全画面・性能・対象4実PCと低性能基準の実測が既存QUALITY_CRITERIA合格。必須不具合0、権利違反0。
- [ ] dist実物・SHA256・依存版/権利・操作説明・変更履歴・ログ・実行コマンド・復帰手順をHANDOFF_TO_03へ記録。研究用原本・ユーザー素材・未採用機能・追加費用なし。
03は検査済みWindows x64 ZIP（exeと同梱ファイル）を承認済みのGitHub Releases等の無料配布先へ、SHA256・配布物再取得・クリーン環境でのWindows11起動、オフライン/全素材/操作/音声/IDB/実PC再検査、権利/説明・版・旧版復帰確認後に完成判定。02では公開設定変更や公開成功宣言をしない。
