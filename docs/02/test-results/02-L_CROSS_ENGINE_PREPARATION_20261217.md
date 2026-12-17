# 02-L｜Linux横断ブラウザ診断の実行準備・構文検査
2026-12-17 JST。入力main d52635e52c7baf7895860230d1e8dc94cad075dc（02-K合格、工程02 11/13）。ROADMAP_02.mdの02-L・既存54 ID・性能/実機条件は変更しない。

## 実変更
- 既存ブラウザテスト22本の起動対象だけを共通化。既存デフォルトChromiumを維持し、差分逆変換で元ファイル完全一致22/22。検査期待値・閾値・製品ソースには変更なし。
- run.pyは既存CLIの--browserを継承。追加cross_engine.pyは既存23本を選択エンジンで順に実行し、各終了コード・環境・結果を実ログへ出力。途中失敗後も残りを実行し、1件以上失敗したら非0終了。
- 既存Chromium専用browser_zoom.py・storage_capacity.pyと既存02-A全回帰CIは変更しない。新規ワークフローでPlaywright 1.57.0固定のLinux Firefox/WebKitをそれぞれ23本、計46本実行する。
- 標準Ubuntuランナーを使用、公開設定変更・外部課金・製品本体変更なし。参照：[Playwright browsers](https://playwright.dev/python/docs/browsers)、[GitHub Actions billing](https://docs.github.com/en/billing/managing-billing-for-your-products/about-billing-for-github-actions)。

## 今回のローカル実検査
Python 3.12、構文25/25、22本逆変換一致、セレクタ（デフォルト・3種・無効値）5/5、YAMLマトリクス・shell構文合格、23/23既存スクリプト存在・重複なし。ランナー模擬2/2（全23件呼出し・成功0/途中1失敗時1・失敗後全件実行・エンジン伝播確認）。模擬結果を実ブラウザ合格としない。
実ブラウザのFirefox/WebKitは新規CI実行後にログで判定する。現時点はNOT_RUN、02-L未合格。

## 変更しない未達条件
Linux headlessはWindows11 Chrome/Edge/Firefox、macOS Safariの実機とは異なる。物理パッド全10操作、切断/再接続、実音声19段×5同期、隣接18組人間聴感、2曲各2周、規定時間・回数の性能実測は現在の環境では未実施。全54 IDの実機/性能/回帰等に合格し、未実施/BLOCKED 0になってから02-Mへ進む。03公開を実行しない。
