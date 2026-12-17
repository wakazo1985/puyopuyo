# 01-E 現行PC検証準備判定（2026-12-16）

**現行対象の変更（2026-12-17・ユーザー確認済み）：Windows 11 x64用デスクトップ `.exe`。外部ブラウザ（Safari/WebKit・Chrome/Edge/Firefox）とMacは製品対応・必須検証対象外。既存のゲーム本体と固定素材・保存・操作をElectron同梱Chromiumで利用する。旧PCブラウザ/GitHub Pagesの採用記録・実行証拠は履歴として保持し、現行配布/検査の指示として使用しない。現行仕様は [WINDOWS_DESKTOP_TARGET](../02/WINDOWS_DESKTOP_TARGET.md) を優先。**
以下の2026-12-16ブラウザ/Pages関連表・旧実績は歴史資料。現行Windows exeの検査・配布条件は上記仕様を使用し、旧基準の機能・数値・試験回数は維持する。
- 01-C/D追加補強後の原典・現行資料を再照合。カタログ54固有ID、入力・前提・手順・期待結果・環境・合否条件54/54、製品合格0。参照47/47存在、既存61機能の参照テストID欠落0。旧監査の15参照SHA変化を記録。現行の仕様とfixtureの照合であり、01-F/Gの最終監査ではない。
- WPT Gamepad 固定版 ca6f678db45f6b493e1e3df506a1998c00ec84ea の検証・ライセンス原本7件を保存（[台帳](WPT_GAMEPAD_TEST_REFERENCE_20261216.json)）。events/polling/timestamp、非active文書、permissions policy、tentative user activation。ハーネス・HTTPSサブドメインを必要とするため原本単独で実行可としない。WPTはブラウザAPI試験参照で製品合格ではない。既存bind-manager試験なども維持。
- 自動：既存Node22.16.0 node:test＋Playwright Python1.57.0を維持。製品ランナーは02で制作。手動：実Windows Chrome/Edge/Firefox、macOS Safari。PlaywrightのWebKitはSafari実機代替不可。モックで異常入力を網羅し、物理コントローラーと音声出力の実測で別合否。製品ランナー・実機・実DBアクセスは未確認/未実施、02で確保不能時BLOCKED。追加課金禁止。アクセシビリティは既存WCAG指標の自動測定・手動確認を併用し、axeは比較参考（新規依存追加なし）。
- ブラウザ別のTC-G01、音声許可TC-A06、6保存分類TC-S02、90状態251経路TC-U01、画面寸法TC-U03、32 WAV出力参照TC-A05など既存11 IDの具体手順・合否を補強。全54 IDを保持。既存性能基準を下げない。FFmpeg n7.1.4固定参照版と旧実測7.1.5は区別し、02で使用バイナリ版を記録。
- GitHub API現行：公開repo、main、has_pages=false、admin/maintain/push=true。公開repoでFree利用可能なbranch Pages、gh-pages root、.nojekyll、distのみの既定方式を維持。GitHub Pages制限公式原典を再確認。実際の設定変更・公開なし。権利・ログ・README・操作説明・変更履歴の雛形を維持。
- 外部原典（2026-12-16）: https://www.w3.org/TR/2026/WD-gamepad-20261114/ 、https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API/Using_the_Gamepad_API 、https://playwright.dev/docs/test-projects 、https://playwright.dev/docs/browsers 、https://playwright.dev/docs/next/mock-browser-apis （現行版との差は02で確認）、https://playwright.dev/docs/accessibility-testing 、https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits 、https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site 。
- 判定：元01-Eの検証資料・環境・無料公開方式の準備条件を満たす。01-Eの2ゲートを設計準備として合格。実ゲーム・物理環境の合否・公開成功は未確認。次は01-F。
