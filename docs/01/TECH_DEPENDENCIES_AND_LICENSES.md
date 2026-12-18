# 01-B 技術・依存・権利一覧（確定、2026-12-16）
| 区分 | 名称・版 | 利用条件・配布対象 |
|---|---|---|
| ゲーム実行・外部コード | sergiss/puyo-puyo / 443137de379cb29f46b3c10c69c7d9f4b0a989e8 / resources/js/grid.js | MIT。著作権表示とLICENSE全文保持。採用はGridのみ。 |
| ゲーム実行・標準API | ES modules、Canvas 2D、DOM、File/Blob/URL、Web Audio、IndexedDB、KeyboardEvent、Pointer Events | ブラウザ組込機能。追加npm依存0。Gamepad APIは後続で機能採否を決定。 |
| 研究のみ | 上流Pair、Cell、固定コミットはGridと同一 | MIT。research-only/に保存。ゲーム本体への採用・配布はしない。 |
| 検証環境 | Node.js v22.16.0 | 標準機能のみ、研究実行環境。 |
| 検証環境 | Python 3.13.5、Playwright Python 1.57.0、Chromium 144.0.7559.96 | 実測に用いた環境。ゲーム配布物・runtime依存に含めない。02用の全ブラウザ試験環境は01-Eで確定する。 |
| 不採用 | Phaser v3.90.0 MIT、通常版4、AE/Faller有料版、howler 2.2.4 MIT、idb 8.0.3 ISC、HJOW/puyow 0.4.137 Apache-2.0 | 研究比較のみ。依存に追加しない。 |
| 素材 | 上流の画像・音・favicon等 | 採用しない。01-Cで別途権利・素材を確定。 |
原本SHA: Grid 002bcd3b2206bca21fa71e20d5ca96c12466537f、LICENSE 1ce519014e671f40a8340886e3cfc7f2fd8196f2、研究専用Pair ada21c303dc4e065d01c6741888627f438716870、Cell db55f3ef5a493ad353c5ca3101c81fd8cfeb5488。保存後の全4ファイルと元のGit Blob SHA一致。配布時は採用ソースの由来・変更箇所・ライセンスを明記する。


**上記は旧選定履歴。現行の依存・権利は [TECH_DEPENDENCIES.md](TECH_DEPENDENCIES.md) および [再収集後の確定採否](TECH_RESELECTION_FINAL_20261216.json) を正本とする。**


## 2026-12-18｜01-B 最終資料判定（旧未合格記録の更新）
[実CI依存・公開原本・権利・適用境界と最終照合](BUILD_DEPENDENCY_CLOSURE_20261218.md)。成功ビルド実lock50/50、配布tarball53/53 SHA512とライセンス一致、Windows Playwright再生成lock必須2/任意非Windows1、両lock dry-run成功。Node・FFmpeg・Electron/Chromium通知を保存。既存577/577、旧66/66、アンカー58/58、選定113/113一致、93 IDの未対応0。01-B資料合格（保存後照合で確定）、製品・CI・既存試験の変更/実行なし。次は01-C。旧ブラウザ配布・非採用CPU等は現行条件ではない。
