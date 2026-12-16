# 工程02｜制作・検証の進捗

現在の作業位置：**02-C｜ゲームループ・PC入力・ポーズ・NEXT（TC-R14修正・再検査中）**。

**02-B合格（2026-12-16）**：修正commit a101faf510ddaf368244fbbd9751cb1fc792ac84、CI run 49823997312 成功、212/212（A回帰3を含む）、ビルド/ステージ18/18、HTTP8/8、Chromium起動成功。旧上端fixtureの1不合格を現行仕様で訂正し再検査。証拠：[02-B_FINAL_CI_20261216.md](02-B_FINAL_CI_20261216.md)。時計・入力・READY・画面統合は後続。次は02-Cのみ。

**02-A合格（2026-12-16）**：固定版tsc呼出修正commit f3233eb4630e0872ed8d129ba9c20dae04586b9b。GitHub Actions run 49820487106 / job 153501210719 成功。固定原本5/5、dist/stage各10/10、unit 3/3、再現性一致、HTTP8/8、Chromium起動PASS、errors 0。実ログを[証拠](02-A_SMOKE_EVIDENCE_20261216.md)に保存・再取得一致。次は02-Bのみ。

開始前提：工程01の16/16設計・依存監査合格を docs/01/STATUS.md と ROADMAP_01.md、最終commit db3124b229e26b73622e770f9d24ca6d9fa4d948 で確認済み。

02-Aでは固定原本・権利・TypeScript変換・静的dist・HTTPスモーク・再現性と実ブラウザ検査が必須。合格・BLOCKED・未実施は下記証拠の実測だけで判定し、成功と推定しない。当時、後続02-B以降は未着手。

成果物：固定原本・Apache-2.0全文を含む通知とステージングを用意。src/index.html、src/app/main.mjs、src/app/contracts.mjs、src/app/vendor/README.md、src/THIRD_PARTY_NOTICES.md、scripts/build.mjs、tests/unit/smoke.test.mjs、tests/browser/run.py、README.md。

**最終判定：02-A合格（PASS）**。実環境のビルド、HTTP、Playwrightの証拠を上記に記録。FFmpegの参照n7.1.4に対し確認環境7.1.5、Node 22.16.0、TypeScript 5.8.3。過去の研究記録を02の製品テスト合格として流用しない。

## 02-B実装履歴（上記最新判定を優先）
盤面、得点、乱数、組ぷよ、連鎖解決の5モジュールと既存正解盤面を使う2テスト、MIT通知3件を追加。CI実行結果未取得。02-C以降未着手。時計統合は02-C。02-B全条件の合格は未判定。

02-B 初回CI 33/33、18ファイルビルド・ステージ、HTTP8/8、Chromium起動成功。[証拠](02-B_INITIAL_CI_20261216.md)。追加境界検査・LOCK重複要求防止・敗北時NEXT更新禁止を実装。追加分CI未確認。02-B継続。

## 02-C 初期実装
時計、セッション、入力バッファ、PCキーアダプタ、検査用表示、ユニット・ブラウザ検査を追加。最終画面・保存・パッドは後続担当。CI未取得、全入力再生・境界検査の残件は02-C内で解消する。

02-C追加：通常seedの確定操作列と指定38組×7盤面の再生を5描画周期で比較する検査を追加。指定配ぷよはテスト内注入のみ。実行結果未確認。

02-C 初回223/223とブラウザ入力PASS。[実ログ](02-C_INITIAL_CI_20261216.md)。追加：8経路×5周期の停止復帰、通常seed敗北5周期、合成入力20seed×5周期の外部参照値比較、ブラウザ保持回転/ポーズ、重力対象のリセットを実装。追加分は未検査。

TC-R14失敗 run 49827852951: 234/251、17不合格。seed1 tick167で反対回転保持中の新規回転が相殺されないことを特定。旧integrated-clockモデルは最深到達段加点修正前であるため、原本を保存したまま最終upper-row-drop-bonusモデルとGridの固定SHAを使用し、全tick比較へ強化。修正候補のV8直接実行20seed×960tickで一致。CI再検査待ち。
