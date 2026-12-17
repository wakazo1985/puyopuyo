# 01-B｜リプレイ・バックアップ・保存データ検証の公開実コード調査（2026-12-18 JST）

対象：プレイヤー対CPU・従来一人用・練習/課題、ローカル記録・字幕/素材等のバックアップ。ローカル大会・人対人ローカル2人対戦・キャラお気に入りは最新ユーザー指示で対象外。これらの専用技術の追加原本取得を行っていない。

7独立リポジトリ、固定版の実物96点をSHA照合。うち既存2点（Natrix package.json/LICENSE）を同一SHAで参照、新規94点（metadata/documentation 27、source 27、license 6、upstream-test-or-support 34）を保存。追加原本累計316＋94＝410点（以前の除外機能の資料も履歴として含むため採用コード数ではない）。[実物原本・版・依存・ライセンス台帳](third_party/replay-backup-validation-research/MANIFEST.json)。製品本体/既存試験コードの変更・上流テスト実行・製品統合は行わない。

## 1. 現行コードと不足境界の静的照合
実際の修正対象候補を確認。既存 src/app/core/session.mjs の Session、clock.mjs Clock、random.mjs generator、input/actions.mjs InputBufferは既存の論理tick/入力/seed。リプレイはその論理入力とCPU入力を記録する追加部品であり描画/fps/物理キーそのものを状態変数にしない。src/app/storage/schema.mjs の LIMIT=64MiB、safeInt/settingsOf/recordOf/hasFuture/ledger/checkedAsset/restoreAsset、store.mjs Storage、migration.mjs readSnapshot が旧保存・画像/音・復元の機能。未知版や不正値の安全な拒否、厳密に検査したバックアップデータの載せ替え、リプレイ入力の上限・整合値は別の仕組みが必要。既存正本と動作は維持し、これらをCPU新規対戦へ拡張する。

## 2. 固定版・原本・直接依存と判断
| 上流 | 権利・版 | 原本と役割 | 判断／制約 |
|---|---|---|---|
| [m2-md/input-recording-deterministic-replay](https://github.com/m2-md/input-recording-deterministic-replay/tree/d3a7a44bd72ada089182d22d984df0e59bc0176f) | MIT 1.0.0、19新規 | src/recording.ts・hash.ts・input.ts・rng.ts・session.ts・sim.ts、6テスト/固定記録JSON/生成スクリプト/package-lock。RLE入力・seed・版・hash trail・再生/相違tick検出。 | A-F23/22/30の第一比較候補。元のゲームのsim/数値を本作へ移植しない。TS、実行時外部依存なし。parseRecordingは版と合計tickの確認中心、decodeRunsはcountの個数分配列展開。本作では型/件数/正の安全整数/合計上限・入力範囲検査を先に行い、bounded streaming replayに接続。32bit FNVを暗号学的検査値や改ざん防止として用いない。 |
| [HsienW/natrix](https://github.com/HsienW/natrix/tree/2a8663e34d8657b770aca3197710fed0d7f3e7cc) | LICENSE=MIT、package=ISC、15新規＋2再利用 | replay/command-log,command-recorder,replay-codec,replay-player,replay-schema、state canonical/hash・seed、3テスト＋固定記録。 | tick付き変更命令・schema/版・状態hashの比較参考。二人対戦デモ/固有ゲーム/描画素材は収集しない。ライセンス表記不一致とサンプル依存があるため採用せず、参考資料として保持。 |
| [101arrowz/fflate](https://github.com/101arrowz/fflate/tree/cdd3dcc97a2441145b8195fdf11119e9275e95c4) | MIT 0.8.4、20新規 | TS圧縮/ZIP源3本、worker・型/設定、テストコード・CHANGELOG・README。 | A-F26の圧縮方式の比較。test/3-zip.ts・4-streams.ts・5-async.tsの現物がTODOのみ（ZIP/stream/asyncに対応済み試験と扱わない）。圧縮爆発・パス越境など追加検査が必要。初期バックアップの直接採用は保留し、非圧縮ファイルと比較。 |
| [fastify/secure-json-parse](https://github.com/fastify/secure-json-parse/tree/17b0c46516eb333de3627cd3a28f61a63ed51106) | BSD-3-Clause 4.1.1、9新規 | index.js、652行のテスト、型テスト。Bufferの存在確認、protoAction/constructorAction。 | A-F21/23/26の候補。CJS・runtime依存なし。双方のAction=error、reviverを外部から許可しない。型/重複キー/ファイル容量の完全検証ではないので既存schemaと厳密な形式検査を併用。ブラウザ同梱方法と実機動作未確認。 |
| [jsontypedef/json-typedef-js](https://github.com/jsontypedef/json-typedef-js/tree/ab4678ad38f05df43a3c16559a7b9ac515e6648c) | MIT 0.1.1、11新規 | schema/validate/rfc3339、型/試験TS、.gitmodules。maxDepth/maxErrors、型/範囲/追加属性の検査。 | A-F21/23/26の構造検証比較。runtime依存なし、TS。仕様の別submodule（下記）のテストfixtureの権利表記未確認により採用候補から保留。既存schema.mjsを優先、必要な型・版・配列数・所有ID検査を明示する。 |
| [epoberezkin/fast-json-stable-stringify](https://github.com/epoberezkin/fast-json-stable-stringify/tree/49e230da2c84247b29ad4de02c9395793caefd15) | MIT 2.1.0、10新規 | index.js、型、cmp/nested/str/to-json各テスト。キー順の安定化、循環検査。 | A-F23/26の整合値入力の候補。CJS、runtime依存なし。非有限値/循環/許容フィールドを先に検査。canonical JSON＋SHA-256候補。関数/影響あるtoJSONを生データに混ぜない。 |
| [feross/base64-js](https://github.com/feross/base64-js/tree/cc3e1718a8868aa0bb0d9832fb345ed5ff51c939) | MIT 1.5.1相当（実package版 1.5.1）、10新規 | index.js、UPSTREAM UMD base64js.min.js、型とconvert/big-data/corrupt/url-safe試験、byteLength/toByteArray/fromByteArray。 | A-F26の非圧縮バックアップ比較、runtime依存なし。test/corrupt.jsでは内部padding後のデータを受け入れる挙動が実証入力として記載されるため、復号器単独では不正入力拒否にならない。文字種/末尾padding位置/長さ・decode後の再encode一致と実byte長検査が必要。UMD原本も取得済み、Electronのローカル動作は02検査。 |

JTD test sourceは別リポジトリの下記固定submoduleを参照する。原本権利の確認できないものを保存したことにしない。
- tests/invalid_schemas.json @ 7108b38558a5107663a07a83b7fd8b2f45f63a6c、blob 069724aa31b32f8bf50d288e72be747e875bbb2b、not archived: no explicit repository license at pinned revision; source JTD test references these fixtures
- tests/validation.json @ 7108b38558a5107663a07a83b7fd8b2f45f63a6c、blob a0abb6a6cd4dadd1e2a4ea42a6d400334b367a58、not archived: no explicit repository license at pinned revision; source JTD test references these fixtures
公式RFC8927（https://datatracker.ietf.org/doc/rfc8927/ ）の型仕様は比較根拠。テストデータ再配布の権利根拠とは同一でない。

## 3. 02使用候補と検査の具体化
- A-F23リプレイ：m2-mdのRLE/seed/入力ログ/相違検出方式を第一候補（元作品の固有ゲームコードは不使用）。共通「人間＋CPU」の入力論理tick、mode/ruleVersion、両PRNG、初期状態・最終結果、能力/合体中間状態、検査値。ログ長・run長上限を算出してから処理、負数/ゼロ/NaN/範囲外/壊れた版/無限run/過大入力を拒否。記録の再生で戦績/実績を二重計上しない。旧一人用も同じ記録方式の候補。Natrixは独立方式比較のみ。
- A-F26バックアップ：設計の第一候補は非圧縮のJSON manifest＋バイナリのbase64（ZIPは採用未決定、比較のみ）。既存64MiB素材上限、資産ごとのbyte長/タイプ、許容ID、版、記録範囲の上限確認、入力ファイルのサイズ/配列数/総復号byte数を先に検査、原本の文字列・復号後再encode検査、prototype/constructor汚染拒否、未知版/欠損拒否、IDに任意パスを使わない。整合値はWeb Crypto SHA-256候補で内容の偶発破損を検出（攻撃者が値を書き換え再計算できるので署名/真正性保証ではない）。Web Crypto digestは全データをメモリに要求する仕様があるためファイル/チャンク単位の上限と既存512MiB品質条件を検査。変換完了後に既存ストレージのトランザクションを利用し、途中失敗で旧状態を破壊しない。旧ユーザー素材・保存の版移行を維持、記録や素材を外部送信しない。
- A-F21/22/30：既存schemaの許容フィールドと合法盤面/入力、別ruleVersion、有限tickと型・容量検査を使用する。課題コード・日付/seed・単独/練習中断の検査対象。CPU対戦途中の終了後復元は対象外、リプレイは完成試合の記録再生であり途中復元ではない。
- コードの直接依存宣言、CJS/TS/UMDの入口を確認した。m2-md/secure-json-parse/stable-stringify/base64-js/JTD/fflateはruntime依存宣言無し。開発テスト用の依存・ビルド方法はpackage.jsonに収集済みだが全dev依存を製品へ入れない。Electron rendererのnodeIntegrationを解禁しない。既存CSP/同梱環境との適用確認・必要な依存/配布形態は01-Bの残作業、実装・試験は02。
- A-F10/21/22/23/26/30の比較コードを追加。既存他採用IDの正式コード選定・依存/権利・上流試験資料照合は継続する。既知の未採用案（ZIP代替、license矛盾のNatrix、未確認fixture依存JTD）を採用済みと報告しない。今回の資料は比較と原本保存、01-B未合格。01-C以降停止。

## 4. 独立確認根拠
7リポジトリの実物固定原本/テスト/ライセンス（manifest）、[MDN Uint8Array.fromBase64](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Uint8Array/fromBase64) の標準候補・strict末尾処理、[MDN SubtleCrypto digest](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/digest) のメモリ/secure context制約、[Electron Security](https://github.com/electron/electron/blob/main/docs/tutorial/security.md) のcontextIsolation/nodeIntegration、[fflate CHANGELOG](https://github.com/101arrowz/fflate/blob/cdd3dcc97a2441145b8195fdf11119e9275e95c4/CHANGELOG.md) の圧縮展開リスクに対する情報。旧閾値と現行Windows11 x64 .exeを維持し、実環境・動作・性能の合格を主張しない。
