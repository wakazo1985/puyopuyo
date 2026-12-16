# 工程02｜制作・検証の進捗

現在の作業位置：**02-A｜01引継ぎ・技術/素材基盤の固定**。

開始前提：工程01の16/16設計・依存監査合格を docs/01/STATUS.md と ROADMAP_01.md、最終commit db3124b229e26b73622e770f9d24ca6d9fa4d948 で確認済み。

02-Aでは固定原本・権利・TypeScript変換・静的dist・HTTPスモーク・再現性と実ブラウザ検査が必須。合格・BLOCKED・未実施は下記証拠の実測だけで判定し、成功と推定しない。後続02-B以降は未着手。

成果物：固定原本・Apache-2.0全文を含む通知とステージングを用意。src/index.html、src/app/main.mjs、src/app/contracts.mjs、src/app/vendor/README.md、src/THIRD_PARTY_NOTICES.md、scripts/build.mjs、tests/unit/smoke.test.mjs、tests/browser/run.py、README.md。

**暫定判定：未検査（NOT_RUN）**。実環境でのビルド、HTTP、Playwrightの証拠を記録してから更新する。FFmpegの参照n7.1.4に対し確認環境7.1.5、Node 22.16.0、TypeScript 5.8.3。過去の研究記録を02の製品テスト合格として流用しない。
