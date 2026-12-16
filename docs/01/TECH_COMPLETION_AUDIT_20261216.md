# 01-B 完了判定（2026-12-16）【撤回済み】
対象：公開コード・技術・ライブラリの調査。既存合格条件「公開コード・技術の複数候補の実物・ライセンス・テスト内容を確認し、採用方式確定」に対する判定。

## 再取得照合
15/15一致：
1. 5公開実装の固定版・実ファイル・権利・採否比較
2. 描画・エンジン比較
3. 音声方式比較
4. 差し替え・保存方式
5. 入力APIと採否境界
6. 依存・静的配信・権利一覧
7. 採用Grid原本・MIT LICENSEのSHA一致
8. 既存14盤面の実行結果14/14一致
9. 上流不適合3件再現と採用範囲限定
10. Grid適合研究7/7一致
11. 10000探索の性能研究測定
12. Chromium基礎動作4/4、API存在3/3
13. 検証コード保存・ブラウザ実行原本SHA一致
14. 永続化・実端末未検証の明示
15. 01-A合格・既存01-Bゲート維持

## 証拠
- CODE_AND_TECH_RESEARCH.md: eddbb22ee5ac6033e022bae198d5f695b2341af9
- TECH_DECISION.md: ca00271131073e5c40235dc480f367b7978b75d3
- TECH_DEPENDENCIES_AND_LICENSES.md: 24f2eff9673d135b1693621d14b5e1a2e797c131
- test_data/upstream-grid-audit-20261216.json: d360080760bbc7ba1d5b2aa72ec9268086b90a9e
- test_data/grid-adaptation-probe-20261216.json: 6d622f6876dce4be56a97b20b6eda1dcdae7c546
- test_data/grid-benchmark-20261216.json: fecccde8dff9a11255e62f47e5e0124068cde11a
- test_data/tech-browser-probe-20261216.json: c7d64f7ab36d4a2cd12c9e7455833ec359a4d89b
- test_data/puyo-tech-probe.py: d516d9a875f1894e3e61ff143565bfbd7317c770
- test_data/verify-upstream-grid.mjs: 4e676eeb5110605bd42273937468bc5c0bd04891
- test_data/run-upstream-grid.mjs: b0606845f159d3d94faf84cbbdefa5a0b9d3bf28（再現用。Node CLIの実機実行は未実施）
- third_party/sergiss-grid/grid.mjs: 002bcd3b2206bca21fa71e20d5ca96c12466537f
- third_party/sergiss-grid/LICENSE: 1ce519014e671f40a8340886e3cfc7f2fd8196f2
- 比較専用Pair/Cellも取得元SHAと一致。

判定：01-Bの調査・採用方式確定ゲート合格。ゲーム本体の動作合格ではない。盤外参照・隠し段・回転の上流不適合は採用範囲を限定し、研究段階で適合方式を確認した。Gridのみ採用し、他候補のコード・画像・音声はゲームに組み込まない。
未検証の保存・復元、実端末、ゲーム全体の動作・速度・音響、素材権利は後続の既存ゲートで検査する。01-C以降の合格を先取りしない。追加課金なし。

## 訂正
01-B合格判定を撤回する。主要機能を既存コードで制作するための収集範囲が不足し、Chromium試験は実行証拠を確認できないため未検証へ戻す。保存済みJSONの存在は実行証拠ではない。JSによるGrid等の実測結果は区別して保持。後続作業への進行許可なし。
