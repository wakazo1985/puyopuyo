# 01-B｜ローカル2人・大会・保存/バックアップの公開実コード収集（2026-12-18 JST）

**2026-12-18 最新ユーザー指示（以前の承認より優先）：「ローカル大会　キャラのお気に入り　ローカル2人対戦　削除」。** A-F11ローカル2人対戦は全体対象外、A-F25ローカル大会・対戦表/参加者交代は対象外（必須A-F17特殊能力・A-F32論理合体は維持）、A-F28お気に入り登録/表示/保存は対象外（ランダム選択・前回キャラ・全員初期使用可は維持）。対戦はプレイヤー対CPUのみ、従来の一人用・CPUストーリー/勝ち抜き/単戦/2先/再戦、CPUとプレイヤーの二盤面、PCゲームパッド操作、リプレイ/戦績/実績/バックアップ等の残存採用機能は維持する。以前のオンライン/LAN/協力/チーム/同時3人以上/多言語/解放条件/対戦途中終了後復元の除外も維持。追加32ID＝必須14＋残存採用16（部分除外4ID、8機能）＋全体対象外2（A-F11/A-F24）、合計93追跡ID・旧61ID維持。採否未決定0。削除対象の実装、UI、保存項目、素材、追加コード収集・製品としての肯定検査を行わない。非採用確認のみ行う。既存公開原本・履歴・検査IDは削除せず対象外として管理。01-Aの承認範囲の差分を反映、01-Bの残存採用機能調査を継続。


01-A承認済み仕様確定・保存/再取得9/9の後に着手。 [現行要件](APPROVED_SCOPE_RULE_TRACE_20261218.md)。外部3リポジトリの版固定55点の原本を照合、うち既存取得4点は同一SHAで再利用し新規51点を保存。新規の内訳：metadata/documentation=13、license=2、source=19、upstream-test-or-support=17。[固定原本台帳](third_party/local-play-storage-research/MANIFEST.json)。既存追加265原本＋新規51点＝316追加原本。元コードとテストの改変・実行/採用最終決定は未実施。

| 上流 | 固定版/権利 | 原本の具体内容・適用 |
|---|---|---|
| [brackets-manager.js](https://github.com/Drarig29/brackets-manager.js/tree/02027cff5d687068719bebbc765072f382e81390) | 1.11.1 MIT、29新規 | src/base/stage/creator.ts、ordering.ts、helpers.ts、manager.ts、update.ts等全14 src TS、single-elimination.spec.js 等のテスト及びpackage/LICENCE関連。採用A-F14/25の勝ち抜き表・BYE・ステージ/試合進捗の比較。シングルエリミネーションのみ使用候補、協力/チーム/複数同時やオンラインは採用しない。アップストリームはチームという表記でも本作の同時最大2人の席と勝ち抜きへ適用。依存brackets-model ^1.7.0とuuid ^9.0.0未確定。テストのstorage等依存とTypeScriptビルドも未確定。brackets-modelの既定ブランチで独立LICENSEを発見できていないため利用権利確認を先に行う。本体直接採用未決定。 |
| [gamecontroller.js](https://github.com/alvaromontoro/gamecontroller.js/tree/a97889aeb587ee7954b46ef7c6dd1a73cf8e7e7a) | 1.5.0 MIT、14新規 | src/gamecontrol.js、gamepad.js、constants.js、tools.js、index.js、mock.gamepads.jsと3テスト。複数device index/接続管理。既存src/app/input/gamepad.mjs・gamepad-profile.mjs・keyboard.mjs（既存機器割当）を優先し差分参考。npm runtime dependency宣言なし、Jest/Babel開発依存あり。フォーカス/両者中立/再割当て・2台の実機動作を保証しない。 |
| [idb-keyval](https://github.com/jakearchibald/idb-keyval/tree/17a69a1165bef486d88950cb47d3913744f038ac) | 6.3.0 Apache-2.0、8新規＋4再利用 | src/index.tsのcreateStore/transaction完了/setMany/update/get、test/index.tsのsetMany等、LICENCE/packageは既存同一SHA。今回不足していたtest/index.html/test/tsconfig.json/ビルド・設定/説明を追加取得。旧src/app/storage/store.mjs・schema.mjs・migration.mjsに整合するバックアップ候補。ストレージとファイル出力/スキーマ検証/atomic復元の製品コードは別。Apache原文・NOTICEの完全確認を正式採用前に行う。 |

## 既存ソースとの対応と次の不足
- A-F11/31：現行の機器別入力/フォーカス/切断処理からP1/P2別入力を拡張。上流モックと接続管理は参考、同じパッド二重割当・切断両盤停止/中立再開の試験資料は01-Eへ。
- A-F14/25：既存CPU対戦の試合管理とラウンドの上位に勝ち抜き表。BYE・引分・次試合/2先の既存部品候補。依存版/権利が未確定のため、より小さな依存なしの代替ライブラリも比較する。
- A-F10/21/23/26/30：既存IndexedDBのトランザクション、バージョン/破損/旧状態維持。idb-keyval実コードを再利用。バックアップファイルのmanifest/データ型・容量/パス・リプレイ入力tick/整合値は専用公開コードを追加収集する。JSON検証・ファイル入出力をライブラリ選定前に確認。
- A-F01/03/04–09/16/17/19/20/32は既存AのCPU・能力/合体・表示の固定原本があるがBの依存/採用/既存部品との照合が残る。A-F12/13/15/18/22/27/28/29も既存原本・新規資料との対応を精査する。01-B未合格。01-C/02/03停止。追加課金なし。

調査根拠： [上流の勝ち抜きseeding/BYE文書](https://drarig29.github.io/brackets-docs/user-guide/seeding/)、[MDN Gamepad API利用例](https://github.com/mdn/content/blob/main/files/en-us/games/techniques/controls_gamepad_api/index.md)、上記3リポジトリの固定原本・実際のpackage.json及びLICENSE/LICENCE。形式的なURL収集ではなく原本を保持した。上流テストは保存のみ。

## 2026-12-18 最新の採用範囲縮小
今回の削除により既取得のbrackets-manager.js 29原本・gamecontroller.js 14原本は今回の対象外機能の研究履歴（gamecontrollerの単独パッド共通部品は必要な場合のみ再評価）。追加の大会代替候補や2人割当専用コードを採用/収集しない。リプレイ、バックアップ、保存データ検証など残存機能の調査を優先する。今回新たに検索した大会代替候補は原本未取得・未保存。
