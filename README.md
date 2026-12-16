# ぷよぷよ型PCゲーム（制作中）

現在工程02-A「01引継ぎ・技術/素材基盤の固定」。ゲームプレイは未実装です。工程01の収集・判定資料は docs/01/ に保持します。工程・進捗の正本は ROADMAP_02.md と docs/02/STATUS.md です。

PCブラウザ専用。キーボードとゲームパッドを必須とし、スマートフォン向けゲーム操作は採用しません。

## 固定開発環境
Node.js 22.16.0、TypeScript 5.8.3、Python Playwright 1.57.0。FFmpeg参照 n7.1.4（実環境差は証拠に記録）。外部CDN・課金なし。ランタイムは固定のHowler 2.2.4（MIT）、idb-keyval 6.3.0（Apache-2.0）のみ。二次配布用の権利表記は src/THIRD_PARTY_NOTICES.md にあります。

## 02-A ローカル検査
1. node scripts/build.mjs
2. node --test tests/unit/*.test.mjs
3. python -m http.server 8000 --bind 127.0.0.1 --directory stage

ビルド後にローカル配布試験用として stage/puyopuyo/ に dist/ のみ配置します（例: cp -a dist stage/puyopuyo）。サーバーを起動した状態で python tests/browser/run.py --browser chromium --url http://127.0.0.1:8000/puyopuyo/ を実行します。実験用の localhost に限り実施し、GitHub Pages の公開設定は変更しません。

固定原本のGit blob SHAに不一致があればビルドは停止します。ビルドは dist/ をクリアして許可ファイルのみ生成し、SHA-256 を記録します。成功条件・後続工程への移行条件は ROADMAP_02.md の02-Aに従います。
