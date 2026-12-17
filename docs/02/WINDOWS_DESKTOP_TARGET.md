# 現行製品対象｜Windowsデスクトップ .exe（2026-12-17）

ユーザー確認：ブラウザゲームは不要、Windowsで.exeを起動するPCゲームを制作する。**Windows 11 x64デスクトップのみ**を製品対象とする。外部ブラウザ（Chrome/Edge/Firefox/Safari/WebKit）、macOS、スマホ、GitHub Pages配信は非採用。Chromiumは外部ブラウザ製品ではなく、同梱描画実行環境と開発時の内部回帰に限定する。02-Lでこの変更を実装・検証し、未合格のまま02-M/03へ進まない。

## 既存成果の継承
盤面・60tick時計・画像・BGM/SE・38枠差し替え・既存IndexedDBスキーマ・操作10種・キーボードと物理コントローラー・画面導線は変更しない。既存のsrc/→dist/の106ファイル固定ビルド・全54テストID・61機能・合格閾値/回数は維持。既存ブラウザの保存データを移行済みとは扱わない（新規専用アプリプロファイル）。旧WebKitの不合格は履歴のFAILとして保存し、現行製品範囲からのみ除外する。旧資料内のPages/外部ブラウザ/Mac固有記述より本仕様を優先。

## 実行方式の比較と選定
| 方式 | 既存成果・条件 | 判定 |
|---|---|---|
| Electron 45.8.0 / @electron/packager 20.3.1 | 既存HTML/Canvas/WebAudio/IndexedDB/Gamepad APIを同梱Chromiumで再利用。Windows exe＋同梱DLL、固定ランタイム、外部ブラウザ不要。MIT/Chromium通知/BSD-2-Clause（packagerは開発のみ）。 | 採用、実Windows検査待ち |
| Tauri + WebView2 | 既存画面再利用可。WindowsのWebView2 runtime依存、Rust/C++ツールと実行環境差の追加検査が必要。 | 非採用 |
| Godot/Unity等で全面移植 | 現行のWeb Audio、Canvas、IDB、UI/input層を再制作する必要。既存成果の全面作り直しを避ける。 | 非採用 |

Electron 45.8.0 は2026-12-16安定版・pre-release=false、公式Windows x64 ZIP 158,587,363 bytes。packager 20.3.1は2026-11-27公式release、Node>=22.12。既存Node22.16を維持。ゲーム本体32MiB・初回読込3MiBの既存設計基準は維持。Electron同梱ランタイム、配布ZIPはゲーム内容とは別に容量・SHAを測る（旧Pagesの配信上限はそのままexe全体へ適用できないため、形式変更による区別）。署名付き製品とはしない。署名契約の無断購入禁止、正式配布時は警告・権利・配布手順を別検査。

## 検証対象
| 環境 | 確認範囲 |
|---|---|
| Linux内部Chromium CI | 既存単体・実ブラウザ内部回帰（製品exe合格とは別） |
| Windows Server 2025標準ランナー | 実パッケージ済みChainPuzzle.exeの起動・アプリ権限・標準資産と音源実復号・ゲーム開始・キー入力・保存とアプリ再起動・Gamepad API有無。実物Win11/物理機器ではない。 |
| Windows11 x64実PC（対象ユーザー環境） | 全54該当テスト、USB/Bluetooth実コントローラー、全10操作、物理音声同期19段×5・p95≤80ms/max≤150ms、試聴、低性能PCを含む既存計測条件、200%表示・設定・画像音声38枠、オフライン起動、実IDB保存/復帰。実機未確保はBLOCKED、模擬は代用しない。 |

新規実装：desktop/main.mjs・content.mjs・package.json、scripts/package-desktop.mjs、tests/unit/desktop-content.test.mjs、tests/desktop/windows-smoke.mjs。ローカル固定scheme chainpuzzle://local/puyopuyo/、標準・secure登録、path allowlist、CSP、sandbox、contextIsolation、Node統合オフ、外部遷移/権限拒否。範囲読み出し、旧処理のasset path維持。外部サイト/サーバ不要。ビルド候補はGitHub Actions内部artifact（公開repo・標準runner・1日保持）でWindowsへ引き渡す。正式公開・GitHub Release作成は03のみ。

## 証拠と出典
- Electron release https://github.com/electron/electron/releases/tag/v45.8.0
- Packager release https://github.com/electron/packager/releases/tag/v20.3.1
- https://electron.github.io/packager/main/interfaces/Options.html
- https://github.com/electron/electron/blob/main/docs/api/protocol.md
- https://www.electronjs.org/docs/latest/api/structures/custom-scheme/
- https://playwright.dev/docs/api/class-electron
- https://tauri.app/start/prerequisites/
- https://v2.tauri.app/distribute/windows-installer/
- https://docs.github.com/en/actions/concepts/billing-and-usage
- 旧WebKit失敗: [49994055065](https://github.com/wakazo1985/puyopuyo/actions/runs/49994055065) 23/24、SE波形87/95（8不照合）。Firefox24/24。Chromium [49994055416](https://github.com/wakazo1985/puyopuyo/actions/runs/49994055416) SUCCESS。WebKit非採用は範囲変更でありFAILをPASSに変更するものではない。
- 今回のローカル実検査：Node v24.24.0 desktop content単体3/3、main/package/smoke JS構文3/3、workflow YAMLとLinux shell構文PASS。Windows exe未生成・実起動未検証（新CIで確認）、実機未実施、02-L未合格、工程02は11/13。
