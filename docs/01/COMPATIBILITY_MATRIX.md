# 01-E｜Windows実行・物理検査環境

**作業位置：01-E｜検証資料・公開環境・非機能要件の収集（2026-12-22 JST）。** 現行対象 Windows 11 x64 .exe、B「紙とインクの絵本庭園」、プレイヤー対CPU、採用した固有能力・論理合体・全残存機能。01-A～Dの承認範囲・既存原本/数値/旧54テストID維持。オンライン/LAN、人対人、ローカル大会、お気に入り、協力/チーム/3人以上、多言語/解放条件、CPU対戦途中終了後復元、スマホ専用は混入防止のみ。資料と検査データのみ。製品・CI・既存試験ソース・ロードマップ変更なし、02/03停止。

[Windows対象](../02/WINDOWS_DESKTOP_TARGET.md)を優先。Electron 45.8.0 / @electron/packager 20.3.1 / Node22.16.0 / Playwright1.57.0既存固定版を変更しない。セキュリティ更新は03の実版/回帰確認で扱う（無断更新なし）。

| 環境 | 判定範囲 |
|---|---|
| Node22.16.0 / node:test | 既存ロジック回帰＋86検査群の該当case、固定board/seed/tick。研究Python参照計算は別記。 |
| Linux内部Chromium既存CI | 内部回帰、物理端末合格としない。 |
| Windows Server 2025標準runner | パッケージ済み実exe起動、同梱Chromium、protocol・画面/入力/エラー/メディア/保存再起動、144表示条件の内部viewport検査。ServerはWin11物理代用不可。 |
| Windows11 x64実PC 60Hz以上（ユーザー実環境＋低性能4thread/4GiBクラス） | 全残存caseの物理部分、6解像度・DPI100/125/150/200の該当物理実測、文字/zoom・resize、CPU強/同期/100入力/物理音声、コントローラー、オフライン・再起動。不足機器/環境はBLOCKED。 |
| Xbox系標準・PS系・一般PCパッドの実機 | USB/BTの実在接続方式、OS版・機器名・Gamepad.mapping/配列・入力値・接続/切断/中立/再割当・16操作を記録。同梱Chromium Gamepad APIとネイティブXInput利用の主張を区別する。XInput対応実機をチェックするが、ゲームがXInput API直接呼出済みとは扱わない。 |
| 03公開検査 | 実配布ファイル取得・SHA・クリーンWin11起動・同梱通知・署名有無・公開手順を検査。未署名実行抑止はブロッカーとして扱う。 |

[全検査環境・case](qa-20261222/case-extension.json)と[固定版ソース](qa-20261222/SOURCE_REFERENCE_INDEX.json)参照。標準デバイスの合格・Windows実機の実測は未実施。

---

## 旧仕様・検査証拠（履歴、現行差分と矛盾する場合は上記優先。他は保持）

# 01-E 対象環境・ブラウザ・検証マトリクス（2026-12-16確定設計）

**現行対象の変更（2026-12-17・ユーザー確認済み）：Windows 11 x64用デスクトップ `.exe`。外部ブラウザ（Safari/WebKit・Chrome/Edge/Firefox）とMacは製品対応・必須検証対象外。既存のゲーム本体と固定素材・保存・操作をElectron同梱Chromiumで利用する。旧PCブラウザ/GitHub Pagesの採用記録・実行証拠は履歴として保持し、現行配布/検査の指示として使用しない。現行仕様は [WINDOWS_DESKTOP_TARGET](../02/WINDOWS_DESKTOP_TARGET.md) を優先。**
以下の2026-12-16ブラウザ/Pages関連表・旧実績は歴史資料。現行Windows exeの検査・配布条件は上記仕様を使用し、旧基準の機能・数値・試験回数は維持する。

**対象範囲の訂正（2026-12-16 ユーザー明示）：PC向けゲームのみ。既存のPCブラウザ方式を維持し、スマートフォン・タブレット・タッチ専用ゲーム操作は非採用・検証対象外。PCキーボード、マウスによるメニュー/設定、PCの表示・アクセシビリティは維持。ゲームパッドはユーザー明示によりPC版の必須機能（キーボード操作も維持）。過去のスマホ関連資料・試験は歴史的証拠として保持し、現行必須条件にしない。**

**サポート対象として試験する環境の定義であり、実機合格済みサポート表ではない。** 対象版は検証最低版（または同等以上の安定版）。02では使用した実際の版をログに固定し、03公開時の最新セキュリティ更新版も再検査する。古い版の利用を推奨しない。

| 対象OS/ブラウザ | 最低検証版・物理端末条件 | 必須試験 |
|---|---|---|
| Windows 11 Chrome | Chromium/Chrome 144以上、60Hz、RAM4GiB以上 | PC全入力、Canvas、File、WAV/MP3/Ogg、IDB再起動、全UI、性能、音声同期 |
| Windows 11 Edge | 144以上、同条件 | Chrome同等、ブランド固有設定・保存拒否も独立 |
| Windows 11 Firefox | 140以上、同条件 | Geckoのキー/復号・IDB・Canvas・focusと全UI |
| macOS Safari | macOS 15.4以上/Safari18.4以上、60Hz、RAM4GiB以上 | WebKitの実音声unlock、Ogg+WAV、File、IDB、キー、200%ズーム |
| 追加診断 | Linux Chromium144.0.7559.96（今回実在）、Playwright 1.57.0 + headless Chromium/Firefox/WebKit、DPR1/2/3 | 自動基礎/回帰・機能・レイアウト。Linux/エミュレーションでWindows/Mac実機合格とはしない |

PCのウィンドウ寸法・ブラウザ表示領域を検査する。ゲーム盤面120×240 CSS px以上・ボタン48 CSS px、設定は320 CSS px幅でスクロール可。既存9寸法はPCウィンドウの縮小・ズーム境界試験として維持：320×568、360×640、390×844、768×1024、1280×720、1920×1080、568×320、844×390、640×360。設定文字100/125/150%、ブラウザ200%ズーム、システム文字拡大・DPR差を点検。小さすぎる場合は調整案内と安全停止。スマホ実機・タッチゲーム操作は対象外。ゲームパッドは必須。多言語・設定輸出入・追加モードは初期不採用。

## ブラウザ機能・代替
- Canvas 2D/Blob/File/Pointer Events/KeyboardEvent.code/rAF/IndexedDB/crypto.getRandomValues。標準音声はPCM16 WAVとOgg Vorbis、ユーザーMP3も実復号。WebKit公式は18.4でOgg Vorbis/Opusコンテナ対応追加（macOS15.4等）。古い環境を含め標準WAV経路は維持。Howler WebAudio/HTML5 Audioフォールバックとユーザー操作解除を検査する。canPlayTypeだけで合格にしない。
- ストレージはorigin/ブラウザごと、quota/eviction/private modeは別。IDB拒否・削除時は標準と警告でプレイ継続、実書込み合格とは別。暗号用途でない乱数でもcrypto API失敗は既存シード失敗仕様。HTTPS公開、許可されたlocalhostでの検証。ブラウザのバック/ズーム/OSショートカットを奪わない。

## 実在する検証環境と制約
2026-12-16 container: Debian13 Linux、AMD EPYC 9V74、5 visible CPUs、RAM5947MiB、Node22.16.0、Python3.13.5、Pillow12.3.0、TypeScript5.8.3、ffmpeg7.1.5、Playwright1.57.0、/usr/bin/chromium 144.0.7559.96。Playwright bundled Chromium/Firefox/WebKit実行ファイルは存在しない。Chromiumだけ実際に起動し、画像/音声fixture11/11、合成描画、静的layout27/27を測定。過去のfile/HTTP遷移はERR_BLOCKED_BY_ADMINISTRATOR、about:blank IndexedDB SecurityError。現時点で実IDB成功0。対象PC4環境は実機未検査、物理端末/実Firefox/WebKitの利用権限・現物は未確認。エミュレーションを実機と称さない。02の各対象検査は許可された開発PC/実端末で実施する。対象環境を確保できなければ該当の02合格は保留、購入/クラウド有料契約/管理者制限回避はしない。

根拠（2026-12-16確認）：[Playwright browsers](https://playwright.dev/docs/browsers)、[emulation](https://playwright.dev/docs/emulation)、[WebKit Safari 18.4](https://webkit.org/blog/16574/webkit-features-in-safari-18-4/)、[MDN containers](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Containers)、[Storage quotas](https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria)、[WCAG 2.2](https://www.w3.org/TR/wcag/)。版の選定は本作の検査設計であり各版での実動作保証ではない。



## PCコントローラー検査方法補強
[WPT原本台帳](WPT_GAMEPAD_TEST_REFERENCE_20261216.json)の接続・ポーリング・timestamp・権限・tentative activationを参照。既存4実PC環境で対応実機を検証、標準mapping/非標準/USB/Bluetooth/同型複数を記録。Playwrightはモック・異常系・ブラウザ比較、Safari実機代替不可。既存9サイズと3倍率を維持。実機の確保・実DB成功は未確認。

---

## 旧調査履歴（上記確定仕様を優先）

# 01-E ブラウザ・端末互換性調査台帳

状態：**全環境未検証**。この表は確認対象候補であり正式サポート表ではない。

| 対象候補 | ルール/Canvas | キー操作 | SE/BGM | File選択 | IndexedDB | 実機試験 |
|---|---|---|---|---|---|---|
| Windows 11 / Chrome | 未 | 未 | 未 | 未 | 未 | 未 |
| Windows 11 / Edge | 未 | 未 | 未 | 未 | 未 | 未 |
| Windows 11 / Firefox | 未 | 未 | 未 | 未 | 未 | 未 |
| macOS / Safari | 未 | 未 | 未 | 未 | 未 | 未 |

**調査対象**：音声の自動再生ポリシー、コーデック互換、ストレージの上限・消去、PCのウィンドウリサイズ、バックグラウンド停止、キー・ゲームパッドの差。最終サポート環境と版は01で確定する。

資料：
- https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay
- https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API/Using_the_Gamepad_API
- https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria

**完了条件**：サポート候補を最終決定し、02で試験できるOS・ブラウザ・バージョン・端末・操作方法・合格基準にする。

## PCコントローラー追加検査（必須）
Windows/macOSの既存対象PC環境を維持。Xbox系・PlayStation系・一般PC用を検証候補とし、USB/Bluetooth、標準/非標準mapping、複数機器、接続/切断、割当保存、Gamepad API利用不可時のキーボード継続を検査。実機未確保・未検証の機器は保証しない。購入・課金なし。
