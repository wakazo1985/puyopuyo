# 工程02｜制作・検証の進捗

現在の作業位置：**02-B｜盤面・組ぷよ・消去・連鎖・得点のロジック（実装済み・CI未検査）**。

**02-A合格（2026-12-16）**：固定版tsc呼出修正commit f3233eb4630e0872ed8d129ba9c20dae04586b9b。GitHub Actions run 49820487106 / job 153501210719 成功。固定原本5/5、dist/stage各10/10、unit 3/3、再現性一致、HTTP8/8、Chromium起動PASS、errors 0。実ログを[証拠](02-A_SMOKE_EVIDENCE_20261216.md)に保存・再取得一致。次は02-Bのみ。

開始前提：工程01の16/16設計・依存監査合格を docs/01/STATUS.md と ROADMAP_01.md、最終commit db3124b229e26b73622e770f9d24ca6d9fa4d948 で確認済み。

02-Aでは固定原本・権利・TypeScript変換・静的dist・HTTPスモーク・再現性と実ブラウザ検査が必須。合格・BLOCKED・未実施は下記証拠の実測だけで判定し、成功と推定しない。後続02-B以降は未着手。

成果物：固定原本・Apache-2.0全文を含む通知とステージングを用意。src/index.html、src/app/main.mjs、src/app/contracts.mjs、src/app/vendor/README.md、src/THIRD_PARTY_NOTICES.md、scripts/build.mjs、tests/unit/smoke.test.mjs、tests/browser/run.py、README.md。

**最終判定：02-A合格（PASS）**。実環境のビルド、HTTP、Playwrightの証拠を上記に記録。FFmpegの参照n7.1.4に対し確認環境7.1.5、Node 22.16.0、TypeScript 5.8.3。過去の研究記録を02の製品テスト合格として流用しない。

## 02-B今回の追加
盤面、得点、乱数、組ぷよ、連鎖解決の5モジュールと既存正解盤面を使う2テスト、MIT通知3件を追加。CI実行結果未取得。02-C以降未着手。時計統合は02-C。02-B全条件の合格は未判定。

02-B 初回CI 33/33、18ファイルビルド・ステージ、HTTP8/8、Chromium起動成功。[証拠](02-B_INITIAL_CI_20261216.md)。追加境界検査・LOCK重複要求防止・敗北時NEXT更新禁止を実装。追加分CI未確認。02-B継続。
