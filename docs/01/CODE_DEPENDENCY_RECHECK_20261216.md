# 01-G 不足公開コードの追加収集（2026-12-16）

01-Gの旧整合性検査では参照パス存在・SHAを確認したが選択関数の依存閉包が不足していた。02開始を保留し、現行ロードマップ・採用方式・工程順・品質基準を変更せず収集を継続する。

| 制作工程 | 追加取得台帳 | 保存パス数 | 使用範囲 |
|---|---|---:|---|
| 02-B | [原本台帳](PUYOAI_DEPENDENCY_COLLECTION_20261216.json) | 39 | key/key_set、plain_field/core_field、色・位置、bit_field等の回転/接地/盤面とテスト参照。追加原本39件の引用includeは保存先で解決。C++全体のビルド・外部glog/gtest依存は採用対象外。JS移植は02。 |
| 02-D/E/L | [原本台帳](JEWELED_DEPENDENCY_COLLECTION_20261216.json) | 19 | floaters/waves/bolts/particles、render補助、テスト・fixture。多言語・別音声・保存・描画アート・タッチ専用動作は参考依存で非採用。Jeweled全ゲームのmain/cascade/grid等は未収集で、選択関数単位の抽出境界をさらに確認する。 |
| 02-J/L | [原本台帳](GAMEPAD_BROWSER_MOCK_COLLECTION_20261216.json) | 3 | Playwright addInitScriptでnavigator.getGamepadsを模擬する実コード。実機代替不可。Viteは導入しない。 |
| 02-I/L | [原本台帳](IDB_TRANSACTION_REFERENCE_COLLECTION_20261216.json) | 11 | ISC idbのtransaction complete/error/abort、blocked/versionchange・実ブラウザテストの参照。idb-keyvalを維持、追加runtimeにしない。 |
| 02-C/D/L/M | [原本台帳](TEST_HELPER_DEPENDENCY_COLLECTION_20261216.json) | 5 | canvas-arcade rngとテストhelper、gh-pages test/helper、Jeweled dragInput参照。既存xorshift32・PC専用・手動公開は維持。 |

追加77パス、上流git blob SHA・サイズ77/77一致（同一原本を別フォルダにも収録した分とLICENSE/README/テスト/設定を含む）。固有blob 77件。新規runtime採用・原本改変・製品制作・上流テスト実行なし。

## 未解決の確認範囲
- 02-B：PuyoWのjson5.jsは生成物の個別権利を未確認、PuyoSimのUI/プリセットJSON・jQuery等は選択した連結・重力・得点部品の全モジュール導入をしないため収集保留。選択関数の実依存の切り分けを要す。
- 02-D/E：Jeweled main/cascade/grid/levels/puzzles/leaderboard等は全ゲーム依存。選択関数が実際に必要とするシンボル単位の依存閉包と上流テストの利用可能範囲を再照合する。sergiss game.jsのGrid/AIは二重エンジン防止のため非採用、描画部品の依存を確認する。
- 02-A/F/G/H/I/J/L/M：採用ファイル79参照全件の関数単位の静的依存・テストヘルパー・権利通知を通した全量検査は未完。idb-migrate distはソースから02で生成する予定、上流テストはfake-indexeddb依存。選択部品と非採用外部依存を区別。

[原本照合記録](CODE_DEPENDENCY_RECHECK_20261216.json)。01-Gの旧20/20検査は履歴として保存。依存調査を終えるまで01-G合格を確定しない。
