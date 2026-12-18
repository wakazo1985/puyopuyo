# 01-B｜Windowsビルド依存・選定実コード最終資料照合（2026-12-18 JST）

対象：Windows 11 x64デスクトップ、承認済みのプレイヤー対CPU・一人用等。今回の作業は研究・原本取得と静的資料照合のみ。製品、CI、既存試験、ロードマップは変更しない。01-C以降の合否は判定しない。

## 実際の成功CIに基づく固定版
- [GitHub Actions run 50001147982](https://github.com/wakazo1985/puyopuyo/actions/runs/50001147982) のビルドJob 154127527803・Windows Job 154127997115（過去の成功結果）。artifact 17090933685 ZIP 178,401,214 bytes、公表SHA256 `0f57a6f6687714ba70d06cb2d88d3ea92bc218ac7cb9da3ae4c05f68432c496a` と実体一致。[来歴](third_party/desktop-build-dependency-research/artifact/artifact-provenance.json)。
- [実CI lock](third_party/desktop-build-dependency-research/artifact/build-package-lock.json) 50パッケージと[実インストールnpm ls](third_party/desktop-build-dependency-research/artifact/build-dependencies.json)の名称・版50/50一致。@electron/packager 20.3.1、typescript 5.8.3。npm版解決は上流Yarn lockとは別（上流@electron/asar等の固定版と同一と扱わない）。
- Windows Jobの実ログにはNode 22.16.0、playwright 1.57.0の2パッケージ導入。[ログ](third_party/desktop-build-dependency-research/artifact/windows-job-log-extract.txt)。過去のWindows側はlock未生成のため、[再生成したWindows用lock](third_party/desktop-build-dependency-research/playwright-lock.json)ではplaywrightとplaywright-core各1.57.0の必須2件、fsevents 2.3.2はDarwin専用の任意依存でWindowsではインストールされない。
- npm registry配布tarball53/53件についてlockのSHA512整合値・package.jsonの名前/版/ライセンスに一致。MIT 34、BSD-2-Clause 3、BlueOak-1.0.0 7、Apache-2.0 5、ISC 4。原本127点（package.json、LICENSE/COPYING/NOTICEまたは明示権利README、Packager配布distソース・型とerr-code原本）。[機械可読原本台帳](third_party/desktop-build-dependency-research/NPM_MANIFEST.json)。
- err-code 2.0.3はtarballに独立LICENSEがないが、READMEにMIT許諾、package.json MIT、固定タグv2.0.3のcommit `92511d41a6a926c94c9d11493404867b1e92a77a` とREADME原本を確認。開発時のみ。付属権利表示を保持する。
- npm ci --dry-run --ignore-scripts --no-audit --no-fund は[build 50件](third_party/desktop-build-dependency-research/build-dryrun.log)／[Windows再生成2件](third_party/desktop-build-dependency-research/playwright-dryrun.log)とも終了コード0。スクリプト実行なし; 製品動作試験・上流テスト実行としない。02で固定lockの適用/再現を実検証する。
- Electron 45.8.0同梱実物のLICENSE・LICENSES.chromium.htmlは[ビルド仕様](third_party/desktop-build-dependency-research/artifact/desktop-build.json)に記録されたSHA256に一致。Chromium通知全文5,716,797 bytesをgzipで可逆保存、展開した原本SHA256 `438eec3367c72097014af514ec0b7ddb3c8cc0830f7f699ab396931ed96ee888`。[全文gzip](third_party/desktop-build-dependency-research/artifact/LICENSES.chromium.html.gz)・[Electron通知](third_party/desktop-build-dependency-research/artifact/LICENSE)。配布時は元の通知をそのまま同梱、gzipを製品ファイルに置換しない。
- Node 22.16.0の固定公式LICENSE/API資料、FFmpeg n6.1.1の上流権利原本、実CIのUbuntu ffmpeg 7:6.1.1-3ubuntu5 amd64配布パッケージからcopyright/Depends原本を回収。[ホスト原本台帳](third_party/desktop-build-dependency-research/HOST_MANIFEST.json)・[ビルドログ](third_party/desktop-build-dependency-research/artifact/build-job-log-extract.txt)。実CIのFFmpegはGPL有効のビルド用コマンド、製品にFFmpegバイナリを同梱しない。Ubuntu直接依存10件はホストOSの管理範囲、CIログにない既設libc6等のパッチ版は不明だが製品同梱依存にはしない。Node／FFmpeg自体の再コンパイルは対象外。

## 選定コードの限定適用境界（原本・既存テスト対応は[全機能対応表](FEATURE_CODE_APPLICATION_TRACE_20261218.md)）
- CPU/ATTACK：yocto-queue/index.js、tinyqueue/index.jsはimportなしESM、上流テスト/ライセンスは取得済。合法手探索の既存Session/Pair/Clockとの結合は02。BFSのGraph全依存は導入しない。
- ABILITY/FUSION：状態遷移・lifecycleは原本の参照部分。既存盤面4近傍と独自の予約核・質量の仕様を主とし、他作品の判定や素材を導入しない。
- NAV/ANIM/MASK/FIT：Tweenのdist ESMはimportなし。bitmask/fitterは types のみ（型原本も保存）、固定TypeScriptで限定変換。DOM入力・既存描画と状態、論理と視覚の分離を保つ。
- REPLAY：recording.ts の encodeRuns/decodeRuns/runsLength 本体は配列・型のみ、上流sim/rng/hash/inputを移植せず、入力上限/型を既存schemaで検査してから復号。元のゲーム論理・乱数・SHA256を維持。
- SAVE：secure-json-parseのCJS export、Buffer存在ガード、fast-json-stable-stringifyのCJS export、base64-jsのUMDを限定適用。既存のHTML/IPCを使い、nodeIntegration無効と安全な入力境界・サイズ・厳密base64を維持。ZIP/JTD別fixture/Natrix権利不一致等の候補は採用しない。変換・実行・安全性検証を02に引き継ぐ。
- TUTOR/DAILY/STATS/AUDIO：driver.jsのイベント処理参考部分、daily.tsの時区分・日付妥当性（SeedBlock型のみ、React/seed本体非導入）、jsonlogicの比較条件、WPT音声期待値を限定参照。既存FLOW/PRNG/Clock/AudioManagerを優先。全上流開発依存や遠隔fixtureを製品へ導入しない。
- WIN：実CI lockと配布ライセンスを本資料で固定。追加runtime npm依存なし。現行Windowsホストの構成・セキュリティ・既存Windows検査を保持。既存上流テスト資料を使用し、02で製品実行、変換後の版・SHA・ライセンス、配布物を再検査する。

## 既存資料の静的照合
| 対象 | 結果 |
|--|--:|
| 追跡機能ID（旧61＋追加32） | 93/93、全体除外4、残存89 |
| 過去7収集台帳の原本参照 | 577/577 SHA一致 |
| 旧選定ファイル・アンカー | 66/66、58/58 |
| 今回選定15部品のソース参照 | 113/113 SHA一致 |
| 旧直接依存辺 | 59（保存54、非採用/生成5、不明0） |
| 機能に記載された既存コード・テストの不存在 | 0 |
| npm tarball照合 | 53/53 |
| 実CI lockとnpm ls | 50/50 |
| 固定lock乾式解決 | 2/2終了コード0 |
| Node/FFmpeg上流・Ubuntu権利原本 | 11/11 SHA一致 |
| 新規アーカイブ | 151点（原本143、生成資料8） |

ロードマップ01-Bの資料合格条件：全93追跡IDに既存/固定原本・採用方法・上流資料、対象外の否定確認を対応。未取得の**必要選定原本**、不明の**採用製品依存**、権利疑義、方式未決定0。非採用候補の開発fixtureやOS基盤全体の版を必須依存に数えない。新資料の保存後再取得が一致すれば01-B資料合格とする。実行検査は02で実施。01全体は未完了。次：01-C｜素材の全棚卸し・調達・差し替え仕様。ユーザー除外指示、全採用ID、既存38枠・検査・製品コードを維持。
