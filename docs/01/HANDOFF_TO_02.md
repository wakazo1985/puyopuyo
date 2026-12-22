# 01-F｜照合・未決定の解消・02へ引き継ぐ（2026-12-22 JST）

**現行の引継ぎ。旧一人用範囲の完了判定を引き継がない。** 基準コミット `ffc8453da824f1765e60b7f67c3a9a7af3375717`。01-Gで現行02詳細ロードマップを作成し、01全体再合格後に02へ移行する。ここでは製品・CI・既存試験・工程表を変更しない。

## 作業対象
- Windows PCローカルの独自落ち物連鎖パズル、キーボード／ゲームパッド。人対CPU、6キャラ固有能力、論理合体、練習／教程、時間・手数・スコア、ストーリー5章×6人、問題編集、日替わり、リプレイ・統計・実績、ローカル素材/保存データの輸出入。背景・タイトル・効果音・BGM・キャラ反応・声・字幕を含む。
- 01-D承認B「紙とインクの絵本庭園」。独自原画・楽曲候補・名称／表示・演出。特定既存ゲームのキャラクター・画像・音楽・画面・レベルは再制作しない。
- オンライン、ローカル2人、ローカル大会、お気に入り、その他明示除外（01-A最新記録）を追加しない。

## 参照先（02で必ず使用）
| 範囲 | 確定資料 | 02への適用 |
|---|---|---|
| 要件・論理境界 | [01-A](APPROVED_SCOPE_RULE_TRACE_20261218.md) | 旧通常モード互換、新規モード独立、CPU/攻撃/能力/合体/各モードを同一規則で検査 |
| 実コード | [01-B選定台帳](FEATURE_CODE_APPLICATION_TRACE_20261218.json)、[build依存](BUILD_DEPENDENCY_CLOSURE_20261218.md) | 旧79＋追加113参照の固定原本を部品適用。比較・参照と配布を区別、権利通知維持 |
| 素材 | [C素材原本](assets/research-20261218/SOURCE_MANIFEST.json)、[素材・権利・担当](handoff-20261222/ASSET_RIGHTS_WORK_INDEX.json) | 491素材/画面仕様ID、92置換ID、制作元/許諾/書出SHAを02で記録 |
| UI・操作 | [D確定デザイン](UI_FINAL_DESIGN_20261218.md)、[D状態図](design-20261218/README.md) | Bの30画面・193状態・720遷移、16入力、10保存分類の実制作 |
| テスト | [E検査](qa-20261222/README.md)、[旧54](test_data/EXECUTION_CASE_CATALOG.json)、[32追加](qa-20261222/case-extension.json) | 86検査群の現行期待値・fixture・環境・ログを使用。旧6期待値のみEの上書き |
| 横断追跡 | [93要件](HANDOFF_TRACE_CURRENT_20261222.json) | IDごとに既存の02-A〜M、コードパケット、実ファイルSHA、画面、素材、操作・保存、検査IDを明示 |
| 独立照合 | [11資料・31候補](handoff-20261222/INDEPENDENT_COMPLETENESS_AUDIT.json) | 未対応候補0（25対応、4明示除外、2対象外参考）・旧仕様差7分類。実ゲームの不具合報告は再現検査候補 |
| 検証 | [静的照合](handoff-20261222/REFERENCE_AUDIT.json)、[再検査スクリプト](handoff-20261222/verify_handoff.py) | GitHub保存後にSHAと旧資料保持を再取得する |

## 02での適用差分・回帰
既存Sessionは1盤面。既存画面は単独Canvas、保存schemaはv1。CPU戦、キャラ選択、固有ルール、モード/進行/記録拡張、絵本庭園原画・音声/画面演出は現行範囲では未実装扱い。既存の盤面、得点、固定tick、操作、音声、素材管理、保存・デスクトップ包装を捨てず差分適用する。
過去Windows CI [成功](https://github.com/wakazo1985/puyopuyo/actions/runs/49999138188) と [失敗](https://github.com/wakazo1985/puyopuyo/actions/runs/50000413474) の両方を保持。旧試験結果は現在の93要件に流用して合格としない。
01-Gでは既存02-A〜Mを維持し全行の実作業・出力・合格・責任・診断・修正/回帰を具体化する。03の完成判定や製品公開を今は行わない。

## 未制作・未実測
現行製品試験0、Win11物理パッド／音／起動・性能・配布検査0。素材491IDは制作/仕様/原本の索引であって完成画像491枚ではない。正式名・美術細部・初期バランス値は仮称/設計値として保持、02の実制作/検査で確定する。B方向だけはユーザー承認済み。

---

## 旧引継ぎ履歴（現行採否より優先しない）

# 01-F → 02 制作引継ぎ確定資料（2026-12-16）

**現行対象の変更（2026-12-17・ユーザー確認済み）：Windows 11 x64用デスクトップ `.exe`。外部ブラウザ（Safari/WebKit・Chrome/Edge/Firefox）とMacは製品対応・必須検証対象外。既存のゲーム本体と固定素材・保存・操作をElectron同梱Chromiumで利用する。旧PCブラウザ/GitHub Pagesの採用記録・実行証拠は履歴として保持し、現行配布/検査の指示として使用しない。現行仕様は [WINDOWS_DESKTOP_TARGET](../02/WINDOWS_DESKTOP_TARGET.md) を優先。**
以下の2026-12-16ブラウザ/Pages関連表・旧実績は歴史資料。現行Windows exeの検査・配布条件は上記仕様を使用し、旧基準の機能・数値・試験回数は維持する。
**01-G最終ロードマップ独立検査と16ゲート完了まで02開始禁止。** 01-Fの制作入力を確定した。ゲーム実装・候補コード改変・実機試験・公開は未実施。PC専用、キーボードとマウス＋ゲームパッド必須、追加課金禁止。
## 制作正本・優先順位
1. AGENTS.mdとユーザー明示・ROADMAP_01.mdを最優先。01-GでROADMAP_02.mdを最終化（確定版・ゲート判定はROADMAP_01を参照）。
2. RULE_SPEC.md・MODE_SCOPE.md：一人用とことん、6×12＋隠し1段、5色・初手3色集合、固定60tick、NEXT1、確定回転・接地・得点・全消し・ゴースト。公式の完全再現ではない。
3. TECH_RESELECTION_FINAL_20261216.json（選択元、固定版、実ファイル、ライセンス、部品と制約）、TECH_DEPENDENCIES.md。採用は選択部品だけ、全ゲーム・比較候補を無断導入しない。
4. ASSET_MANIFEST、ASSET_REPLACEMENT_SPEC、AUDIO_AND_CHAIN_SPEC、IMAGE_AND_SKIN_SPEC、ASSET_PRODUCTION_REFERENCE：差し替え38枠、UI15制作仕様。PNG、WAV/MP3/Ogg、元素材→変換先、同梱条件・例外・権利を確定。標準素材の聴感・実変換は02-F/G。
5. SCREEN_FLOW、CONTROL_SPEC、SETTINGS_AND_STORAGE_SPEC、UI_WIREFRAMES、UI_PC_SUPPLEMENT：90状態251経路、10キー・10パッド操作、保存6分類/パッド、音声許可4状態、PC寸法と焦点。矛盾時は最新PC補足を優先。
6. TEST_CASES、QUALITY_CRITERIA、COMPATIBILITY_MATRIX、DEPLOY_PLAN、TEST_AND_RELEASE_TEMPLATES、EXECUTION_CASE_CATALOG：全54 ID・入力/前提/手順/環境/期待/基準、実測閾値と無料公開方式。対象4実PC、Gamepad実機必須。未実施・不足環境はBLOCKED。
## 02の技術・責務（既存作業IDは変更しない）
| 作業 | 選択方式 | 既知制約・適合箇所 |
|---|---|---|
| 02-A | Howler 2.2.4 + idb-keyval 6.3.0 | 固定版の通知を保持。実起動・変換は02。 |
| 02-B | PuyoW連結、PuyoSim重力・得点、puyoai移動・回転・接地 | 既存18盤面・係数32一致、PuyoW回転3/6不一致。C++をJSに移植、座標・隠し段・接地を02で検証。 |
| 02-C | Canvas Arcade入力部品 + 01-A固定整数時計 | 既存入力研究1009/1009、上流単独の時刻割当て不可。停止・実ブラウザ統合は02。 |
| 02-D | DOM画面状態・メニュー、ネイティブdialog | NEON-RUSH固有importは使用しない。dialog基礎4/5の記録、Tab循環・状態統合は02。 |
| 02-E | sergiss Canvas描画 + FilePond fitToBounds + Jeweled Tween/粒子 | 負dt/乱数分離/停止・縦横比は02。上流演出未実行。 |
| 02-F | Howler 2.2.4 + PuyoW音声仕様参照 | 既存非再生契約7/7。実音と連鎖同期は02。上流音声資産を使わない。 |
| 02-G | Howler 2.2.4 | 実ブラウザ再生・画面遷移は02。NEON-RUSH音生成は比較のみ。 |
| 02-H | 標準File/Blob/URL + PNG・WAV・MP3・Oggの選択部品 | 既存MP3厳格試作11/11・Ogg18/18は履歴。完全検証・URL解放・rollbackは02。file-preview権利通知未確認、codec-parser LGPL、WASM依存未解決、music-metadata部分取得は非採用。 |
| 02-I | idb-keyval 6.3.0 + IndexedDB + idb-migrate移行部品 | 既存模擬4/4。実DB未成功。blocked遅延・quota・移行は02。 |
| 02-J | Gamepad API + gamepad-manager軸、web-gamepad-starter入力、bind-manager割当、gamepad-rumble-kit中立待ち | 全Manager無変更導入不可。例外拒否、切断中立、実機、閾値は01-D/02既存条件維持。API標準mappingはMDN原典。 |
| 02-K | 追加モード非採用 | 非採用機能混入防止。 |
| 02-L | 既存期待データ・node:test・Playwright + 上流テスト参照 | 実行は02。WPTは既存参照、権利通知保持。 |
| 02-M | 静的GitHub Pages手動公開 | 既存HTTP試験6/6の記録。公開・実製品distは02/03。 |
各選択部品の正本は[確定採否台帳](TECH_RESELECTION_FINAL_20261216.json)。02-F/Gは[FFmpeg固定版・変換手順](ASSET_PRODUCTION_REFERENCE_20261216.md)、02-D/Eは同資料のJeweled画面/描画原本、02-J/Lは[WPT Gamepad](WPT_GAMEPAD_TEST_REFERENCE_20261216.json)も参照。外部CLIは配布に含めず、研究用原本・未採用素材もdistへ混入させない。
## 重複実装の排除・インターフェース契約
- 盤面は一つの論理13行×6列、色IDと画像ID分離。PuyoW連結、PuyoSim重力・得点、puyoai回転接地を同一盤面に接続。sergiss Grid/他ゲームのルールは二重導入しない。既存60tickの時計を唯一の進行時計とし、描画・音声は論理イベントを消費、乱数や得点を変えない。
- キー・パッドは同一論理操作に集約し入力元ごとのOR、同一tick規則、フォーカス/切断時解除。画面状態はSCREEN_FLOW/UI_PC_SUPPLEMENTで一本化。Canvas描画・DOM操作を分離し、仮想タッチパッドなし。
- 38のasset:<id>を唯一の差し替え単位。色別5、連鎖19、通常11、BGM3（タイトル/結果の標準原本共有・設定独立）。標準/カスタム/共通(chain)/無音(audio)の既存契約。プレビュー候補と確定値分離、検査後の原子的保存、完了後だけ反映。Howler単一音声責務（4SE/1BGM）、Blob URLの参照寿命、古いコールバック無効。別の音声エンジン・テーマ管理・個別背景機能は追加しない。
- 既存専用IndexedDBの単一store、assetレコードv1、settings+metaとrevision/epoch、記録max、gamepad profileを維持。idb-keyvalを中心にidb-migrateの処理を参考。二重保存方式・サーバ送信・自動同期なし。
- フォルダ設計はDEPLOY_PLANのmain src/、tests/、docs/01/（研究のみ）、dist/（検査済み製品候補）、dist index.html・.nojekyll・404.html・app/・assets/・licenses/・通知/説明。標準素材予定pathはASSET_MANIFEST。01-GのROADMAP_02で既存作業順・成果物・入出力を確定。03のみgh-pages rootを作成し公開、ローカル/実HTTPSを分離。
## 検証・非採用・残件
[61行の対応表](HANDOFF_TRACE_CURRENT_20261216.json)に仕様・画面・素材・02作業・テストを登録。必須52、採用2、非採用7、未決定0。90画面状態・38素材枠・UI15・全54 IDが対応。非採用機能は混入防止テスト。既存ルール、画面、権利、性能・入力応答、同期、保存・実機条件を緩和しない。不合格→原因→修正→再検査→回帰、未合格で次へ進まない。
未実施：製品コード、実DB、対応4実PCとコントローラー、全音源実試聴/変換、公開。これらは02/03の合格条件で、現行01の未決定とは別。既知実環境制約：ローカル遷移管理者制限、実DB未成功、物理端末・Firefox/WebKit実機未確保。制限回避・有料購入なし。利用可能環境で検査し確保不能ならBLOCKED。01-G最終ロードマップ検査の完了前に02を開始しない。
## 証拠
[収集/照合監査](HANDOFF_EVIDENCE_CURRENT_20261216.json)、[採否ログ](DECISIONS.md)、[現行機能台帳](FEATURE_MATRIX.md)、[テスト実行カタログ](test_data/EXECUTION_CASE_CATALOG.json)。過去の暫定・不合格の記録はGit履歴に保持。


## 01-G 制作・検証の実行対応
[02確定ロードマップ](../../ROADMAP_02.md)・[13作業の実行台帳](ROADMAP_02_EXECUTION_20261216.json)に全61行の制作作業と54テストの最終責任工程を登録。部分検査と最終検査を分離し、前工程未実装の後続機能を合格扱いしない。01-Gの判定は[独立照合](ROADMAP_02_INDEPENDENT_AUDIT_20261216.json)・ROADMAP_01のゲートを正本とする。全製品テスト未実施。


## 01-G 依存関係の最終補強
[選択部品の具体的参照](CODE_DEPENDENCY_FINAL_20261216.md)・[参照台帳](CODE_DEPENDENCY_FINAL_20261216.json)を追加入力とする。13作業・66固有ファイル・59直接依存辺、追加114原本。上流全アプリ/追加runtimeを採用しない。製品試験未実施。
