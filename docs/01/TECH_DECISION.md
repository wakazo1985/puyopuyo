# 01-B 技術採用判断の記録

**2026-12-18 最新ユーザー指示（以前の承認より優先）：「ローカル大会　キャラのお気に入り　ローカル2人対戦　削除」。** A-F11ローカル2人対戦は全体対象外、A-F25ローカル大会・対戦表/参加者交代は対象外（必須A-F17特殊能力・A-F32論理合体は維持）、A-F28お気に入り登録/表示/保存は対象外（ランダム選択・前回キャラ・全員初期使用可は維持）。対戦はプレイヤー対CPUのみ、従来の一人用・CPUストーリー/勝ち抜き/単戦/2先/再戦、CPUとプレイヤーの二盤面、PCゲームパッド操作、リプレイ/戦績/実績/バックアップ等の残存採用機能は維持する。以前のオンライン/LAN/協力/チーム/同時3人以上/多言語/解放条件/対戦途中終了後復元の除外も維持。追加32ID＝必須14＋残存採用16（部分除外4ID、8機能）＋全体対象外2（A-F11/A-F24）、合計93追跡ID・旧61ID維持。採否未決定0。削除対象の実装、UI、保存項目、素材、追加コード収集・製品としての肯定検査を行わない。非採用確認のみ行う。既存公開原本・履歴・検査IDは削除せず対象外として管理。01-Aの承認範囲の差分を反映、01-Bの残存採用機能調査を継続。


**現行対象の変更（2026-12-17・ユーザー確認済み）：Windows 11 x64用デスクトップ `.exe`。外部ブラウザ（Safari/WebKit・Chrome/Edge/Firefox）とMacは製品対応・必須検証対象外。既存のゲーム本体と固定素材・保存・操作をElectron同梱Chromiumで利用する。旧PCブラウザ/GitHub Pagesの採用記録・実行証拠は履歴として保持し、現行配布/検査の指示として使用しない。現行仕様は [WINDOWS_DESKTOP_TARGET](../02/WINDOWS_DESKTOP_TARGET.md) を優先。**
以下の2026-12-16ブラウザ/Pages関連表・旧実績は歴史資料。現行Windows exeの検査・配布条件は上記仕様を使用し、旧基準の機能・数値・試験回数は維持する。

**現行対象（2026-12-16 ユーザー明示）：PCゲームのみ。スマホ・タブレット・タッチ専用操作は非採用。従来のPCブラウザ、キーボード・マウスによる設定、PC表示・アクセシビリティを維持。過去のスマホ関連の記述・研究結果は履歴であり現行の採用・合格条件ではない。**

**01-B再選定中（2026-12-16）。既存採用案は維持し、02で使う実コード不足を追加収集する。前回判定は履歴。** 既存コードを無断複製しない。

## 現時点で根拠がある判断
| 選択肢 | 根拠 | 判断 |
|---|---|---|
| `sergiss/puyo-puyo` | LICENSE MIT、game.js/grid.js/pair.jsの実ファイル、Canvas・消去・移動・回転の存在 | **候補維持**：権利通知を守り、コードの再利用価値と不足機能の実測が必要 |
| `shjang1007/puyo-puyo` | board.js/game.js実コード取得、ルートにLICENSEなし | **流用不可（現時点）**。アルゴリズム比較のみ |
| `kamoi-kenichi/lumapuyo` | 連鎖SE/色別画像実装、直下LICENSEなし、連鎖音は5段目で頭打ち | **流用不可（現時点）**。方式だけ参考 |
| JS Canvas・Web API | 既存公開実装、MDN音声/ファイル/保存資料 | **技術候補**。端末試験で採否 |
| Phaser | 公式 https://phaser.io/download/license でMITと確認 | **比較候補**。必要性、依存・ビルド・機能分離を比較して判断 |
| howler.js | https://www.npmjs.com/package/howler のMITと音声機能紹介 | **比較候補**。連鎖SE・BGMの実機遅延・多重再生を比較して判断 |
| IndexedDB + localStorage | MDNの容量・利用方法資料 | **候補**。BlobはIndexedDB、軽量設定はlocalStorageの実用性を検査する |

## 選定に必要な実測
- ぷよの動作・得点・連鎖ロジックの正確性（TC-R01～R10）
- 画像差し替えのためにレンダラーが独立可能か
- 連鎖段階別SEを任意数・任意素材へ変更できるか
- PCキーボード/マウス操作と設定UIの実装容易性
- 依存・バンドル・GitHub Pages配信・性能・ライセンスの影響

**採用確定は上記比較の実結果が出た後。**
## 2026-12-16 有料Pro拡張の採否
- [Phaser 4](https://phaser.io/download/license) は公式ライセンスMITの **オープンソース2Dエンジン**であり、無料利用候補として比較を継続。
- [Phaser AE](https://phaser.io/news/2026/07/no-you-didn-t-miss-a-3d-update) はPhaser 4とは別の **非オープンソース・別APIのエンジン**。
- Phaser AEの[「Falling-piece puzzles / Faller」拡張](https://phaser.io/packs/faller)は、ぷよ通型のパズルルール・連鎖・回転・正解判定等を網羅するが、公式に「**Pro pack／使用にはPhaser Proへのアップグレードが必要**」と明記（リリース2026-10-14、更新2026-10-20）。
- **判断：Phaser AE/Fallerを採用しない。** 理由：ユーザーの追加費用・契約変更禁止に抵触し、無料のPhaser 4に同等機能が同梱されているわけでもない。**通常のPhaser 4の採否は未確定のまま**。


## 確定採用方式（2026-12-16）
CODE_AND_TECH_RESEARCH.md の版付き採否表・実行結果に基づく。01-Aで確定したルールと追加費用禁止を維持する。

| 責務 | 採用技術・固定版 | 02の使用範囲 |
|---|---|---|
| 盤面・連結消去 | sergiss/puyo-puyo commit 443137de379cb29f46b3c10c69c7d9f4b0a989e8 の resources/js/grid.js、MIT | 保存原本 docs/01/third_party/sergiss-grid/grid.mjs を基に利用。12段表示Gridと独立した隠し段、全アクセスの範囲検査。findNeighborsとclearListを活用。 |
| 組・ルール・得点 | ES modules、採用Gridと01-Aの正解データ | 既存Pairは片方向回転と補正の不適合があるため無変更移植しない。game.js/AIも不採用。02-B/Cで採用Gridとの接続・必要なルール固有処理を制作し正解データで検証する。 |
| 描画・画面 | HTML/CSS、CanvasRenderingContext2D.drawImage、DOM | ゲームの論理色IDと画像を分離。画像差し替えはFile/Blob/URLとImage.decodeを使用。 |
| 音声 | Web Audio API、AudioContext、AudioBufferSourceNode、GainNode | 連鎖SEの段階ID、BGMとSEの音量を論理状態と分離。音源はローカル選択・decodeAudioData。BGMループ・停止・復帰は01-C/Dの確定仕様に従う。 |
| 設定・素材保存 | IndexedDB（標準API） | JSON設定とBlob素材を同一DBの同一トランザクションで保存。永続化実証は未達、01-D/Eの合格条件を残す。 |
| 操作 | KeyboardEvent、Pointer Events、requestAnimationFrame（描画） | 01-Aの固定tickロジックと分離。Gamepad APIは必須機能の技術候補。採用コード・版は01-B、操作仕様は01-D。 |
| 配信・開発 | 静的ES modules、HTML/CSS、GitHub Pages、Node.js v22.16.0 の標準テスト機能、Playwright（研究環境・02の検証用） | runtime追加依存0、ビルド不要、CDN不要。相対パス・同一オリジン。サーバ・外部契約なし。01-Eで端末と公開試験条件を確定し、02/03で検査。 |

### 採用コード・依存・権利
- 取得位置 https://github.com/sergiss/puyo-puyo/blob/443137de379cb29f46b3c10c69c7d9f4b0a989e8/resources/js/grid.js 、原本blob 002bcd3b2206bca21fa71e20d5ca96c12466537f。
- MIT LICENSE https://github.com/sergiss/puyo-puyo/blob/443137de379cb29f46b3c10c69c7d9f4b0a989e8/LICENSE 、原本blob 1ce519014e671f40a8340886e3cfc7f2fd8196f2。両方をGitHub内でバイト一致確認。著作権表記とライセンス全文を配布時保持する。
- 付属画像、音声、favicon、原作名、上流のゲームUIを採用しない。01-Cで素材権利を別途確定する。
- Phaser・howler・idb等は比較のみ。runtime外部依存・ローカルサーバ・追加費用なし。研究・テスト用の環境とゲームの実行依存は区別する。
- Native Web APIはブラウザ実装に従う（npm版なし）。今回の検証環境Chromium 144.0.7559.96。対象ブラウザ確定と互換性試験は01-E/02に引き継ぐ。未検証を合格としない。
- 上流Gridの既知問題は隠し段の参加と範囲外別セル参照。採用範囲を12段GridのBFS・消去とし、隠し段を別管理・範囲検査を徹底する。研究用適合プローブ7/7。上流Pairの障害物回転不一致は不採用とし、01-A仕様を02で検証。
- 実証：14盤面14/14、原コードの不適合3件再現、適合プローブ7/7、Chromiumの基礎動作4/4とAPI存在3/3、原本2/2一致、10000探索の計測。ゲーム本体の実行検査ではない。詳細と証拠は CODE_AND_TECH_RESEARCH.md。
- 永続化6件、実際の端末操作・音響・対応ブラウザ、性能基準、素材選定、完成品統合は未検証。採用方式の決定と各後続作業の合格を混同しない。


## 再選定
Gridのみでは制作全体のコード収集として不足。回転・連鎖・得点・ゲーム進行・描画・入力・音・保存・差し替えに再利用できる実コードを比較収集する。追加依存0を絶対条件にせず、無償・権利・適合性・依存管理を評価する。前回のChromium実行結果は証拠不足につき未検証。ゲーム本体は制作しない。

## 再選定の追加結果（2026-12-16・未確定）
- Gridのみの案を再評価し、PuyoSim 4.3.0固定版の重力・群得点関数、PuyoW固定版の連結検出を追加再利用候補とする。18/18盤面と32/32係数一致。採用版の組合せ・依存はまだ確定しない。
- PuyoWの回転は6ケース中3不一致、無変更流用不可。入力時計・固定・状態進行の既存コードを追加比較する。
- howler.js 2.2.4 MITとidb-keyval 6.3.0 Apache-2.0は原本収集済み。有力候補としてNative APIと比較する。実ブラウザの再生・永続保存は未検証、採用確定ではない。
- 詳細・版・権利・証拠は [TECH_RESELECTION_20261216.md](TECH_RESELECTION_20261216.md)。01-Bの元の完了条件は維持する。

## 最終採用方式（正本・2026-12-16）
[TECH_DEPENDENCIES.md](TECH_DEPENDENCIES.md) を採用コード・版・権利・依存の正本とする。[最終判定](TECH_FINAL_SELECTION_20261216.md)。
- PuyoW固定版の連結群処理、PuyoSim固定版の重力・群得点、puyoai固定版の移動・回転・接地構造、sergiss固定版の描画・入力部分を利用。01-Aの確定仕様に適合させる。Grid重複導入・PuyoW回転無変更移植は不採用。
- Howler 2.2.4とidb-keyval 6.3.0のローカル同梱、標準Canvas/File/Pointer/Keyboard/IndexedDB、静的Pagesを採用。ゲームパッドは必須（具体方式は01-B/D）、輸出入機能の採否は01-D、公開・端末検証条件は01-E。原本・ライセンス保存済み。今回の契約検査7/7と模擬保存4/4、Chromium基礎4/4。IndexedDB実保存・音源実聴取・回転移植は未検証。
- 01-Bの採用方式判定合格。02は未着手、既存の後続合格条件を変更しない。

## ユーザー指示に基づく実コード追加収集
[ADDITIONAL_CODE_COLLECTION_20261216.json](ADDITIONAL_CODE_COLLECTION_20261216.json) に固定版・ライセンス・実ファイル・Blob・利用候補・制約を登録。新規44件を原本と照合。最終採用の更新は依存・適合確認後。既存ゲーム本体未制作。


**2026-12-16 追記：ユーザー指定によりPCコントローラー対応を必須とする。キーボードを維持、スマホ・タブレット専用操作は非採用。旧ゲームパッド非採用判断は履歴であり現行の合格条件ではない。**


## 01-B追加選定：ゲームパッド軸入力（2026-12-16）
[原本・採否台帳](GAMEPAD_HYSTERESIS_COLLECTION_20261216.json) に基づき、gamepad-manager（固定コミット f36a0253c5d3e13403000d2b618752936f05ffc3）を02-Jのデジタル軸判定の第一候補とする。Controller._setButtonとGamepadControllerの軸変換を部品参照、全Manager無変更導入は非採用。既存web-gamepad-starterのキーボード併用、bind-managerの再割当、中立待ち研究を維持。 Controller._setButtonは押下0.5・解除0.4（等号は保持）、GamepadController.updateはradial deadzone 0.1で再スケールして軸をデジタル化、disconnectで全ボタン/軸解除、非標準mappingは番号付き名称。既存01-Aルール・01-D閾値を上書きしない。ControllerManagerはgetGamepads例外処理なし、再接続同フレームにupdateするため中立待ちなし、同型機識別、短いボタン/軸配列、NaN対策は02-J。上流テストファイルは固定treeに見当たらず未実行。タグv0.0.1とpackage.json 0.0.0に版差あり、コミットを正本とする。coreはローカルimportのみ、threeは任意peer、モデル/振動は非採用。 製品検証は02。01-B全体未合格。


## 01-B追加選定：保存移行と巻戻し（2026-12-16）
[idb-migrate 0.1.0固定原本・採否台帳](STORAGE_MIGRATION_COLLECTION_20261216.json) に基づき、02-I/Lの部分参照とする。idb-migrate 0.1.0 MIT、Node>=18、runtime npm依存なし、TypeScriptソース。versionchange単一transaction、昇順移行、同一transactionのcursor更新、失敗時abort、エラー識別。既存idb-keyvalと38素材ID・revision・epoch・v0/v1仕様を維持。追加ライブラリ・内部log storeの採用なし。onblockedでrejectするが後続onsuccess/upgradeの抑止・closeなし、versionchangeで他接続を閉じる処理なし、任意外部awaitはtransaction終了を招くため一括採用不可。上流rollback/backfillはfake-indexeddbによる模擬試験定義、実行なし。quota/SecurityError/遅延応答・将来版・複数タブ実機は02-I/L。 01-B全体は未合格。


## 01-B再収集後の確定採否（2026-12-16、現行正本）
[確定採否・原本照合台帳](TECH_RESELECTION_FINAL_20261216.json) を最新正本とする。既存の基本構成を維持し、各機能の利用元・固定版・部品範囲・権利・制約を確定した。表に選定されていない原本は比較・履歴のみで製品非採用。既存後続仕様と製品検証条件を変更しない。

| 02対応 | 採用方式 | 利用範囲・非採用 | 02への制約 |
|---|---|---|---|
| 02-A | Howler 2.2.4 + idb-keyval 6.3.0 | ローカル同梱。ES modules、Canvas、DOM。Phaser全体・有料Faller・CDN非採用。 | 固定版の通知を保持。実起動・変換は02。 |
| 02-B | PuyoW連結、PuyoSim重力・得点、puyoai移動・回転・接地 | 既存確定ルールの差分のみ適合。sergiss Gridと重複導入しない。 | 既存18盤面・係数32一致、PuyoW回転3/6不一致。C++をJSに移植、座標・隠し段・接地を02で検証。 |
| 02-C | Canvas Arcade入力部品 + 01-A固定整数時計 | input.tsの押下/解放/clearを優先参照、既存01-A時刻割当てを維持。Natrix時計は比較のみ。 | 既存入力研究1009/1009、上流単独の時刻割当て不可。停止・実ブラウザ統合は02。 |
| 02-D | DOM画面状態・メニュー、ネイティブdialog | NEON-RUSHのMenu/GameStateの該当分岐のみ参照、focus-trap/tabbableはフォーカス処理の参照、全依存導入なし。 | NEON-RUSH固有importは使用しない。dialog基礎4/5の記録、Tab循環・状態統合は02。 |
| 02-E | sergiss Canvas描画 + FilePond fitToBounds + Jeweled Tween/粒子 | 色ID別画像、描画補間・寿命・プール処理のみ参照。付属画像とゲーム固有ルール非採用。 | 負dt/乱数分離/停止・縦横比は02。上流演出未実行。 |
| 02-F | Howler 2.2.4 + PuyoW音声仕様参照 | 19段別のHowl、標準/無音/カスタム、同時発音・優先順位は01-C仕様に接続。 | 既存非再生契約7/7。実音と連鎖同期は02。上流音声資産を使わない。 |
| 02-G | Howler 2.2.4 | BGM別Howl、ループ・アンロック・停止・音量。Web Audio/HTMLAudioElementの差異はHowlerの既存処理を利用。 | 実ブラウザ再生・画面遷移は02。NEON-RUSH音生成は比較のみ。 |
| 02-H | 標準File/Blob/URL + PNG・WAV・MP3・Oggの選択部品 | png-tools構造/CRC、audiojs WAV、audiobox frame header、ts-audio ogg page、FilePond fitToBoundsを部品参照。最終復号はブラウザ標準、異常時拒否・旧素材維持。 | 既存MP3厳格試作11/11・Ogg18/18は履歴。完全検証・URL解放・rollbackは02。file-preview権利通知未確認、codec-parser LGPL、WASM依存未解決、music-metadata部分取得は非採用。 |
| 02-I | idb-keyval 6.3.0 + IndexedDB + idb-migrate移行部品 | 既存38素材IDとrevision/epoch保持。idb-migrateのabort/cursor処理参照、log store追加・全ライブラリ導入なし。 | 既存模擬4/4。実DB未成功。blocked遅延・quota・移行は02。 |
| 02-J | Gamepad API + gamepad-manager軸、web-gamepad-starter入力、bind-manager割当、gamepad-rumble-kit中立待ち | 既存キーボード維持。Controller._setButton・GamepadController軸、starter OR/edge、bind-manager設定・profile、rumble-kit中立待ちだけを利用。振動・3Dモデル・未知mappingの自動解釈は非採用。 | 全Manager無変更導入不可。例外拒否、切断中立、実機、閾値は01-D/02既存条件維持。API標準mappingはMDN原典。 |
| 02-K | 追加モード非採用 | MODE_SCOPEの既定を維持。 | 非採用機能混入防止。 |
| 02-L | 既存期待データ・node:test・Playwright + 上流テスト参照 | PuyoW、Canvas Arcade、Jeweled、idb-migrate、puyoai等の保存テストを参照。上流テスト環境は製品に導入しない。 | 実行は02。WPTは既存参照、権利通知保持。 |
| 02-M | 静的GitHub Pages手動公開 | gh-pages include/excludeと静的配布テストを参照のみ。npm自動deployは採用しない。 | 既存HTTP試験6/6の記録。公開・実製品distは02/03。 |

01-B調査・選定合格、02未着手。次は01-C。原本台帳283/283と対応参照70/70をtree照合、今回製品試験0件。

## 2026-12-18 現行01-B 正式着手（旧01-A停止記述より優先）
01-A承認済み仕様の9/9ファイル再取得・静的資料合格後、[ローカル対戦・大会・保存の公開実コード調査](LOCAL_PLAY_STORAGE_SOURCE_RESEARCH_20261218.md)・[版固定原本台帳](third_party/local-play-storage-research/MANIFEST.json) を追加。55原本照合、新規51・同SHA既存再利用4。MIT/Apache-2.0、3リポジトリ。上流テスト・依存宣言確認、正式採用/完全依存閉包/実行試験未確定。既存コード優先、brackets-managerの依存/権利確認・小規模代替比較と、リプレイ/バックアップ/入力など全採用IDへの技術照合を継続。01-B未合格。

## 2026-12-18 最新の採用範囲縮小
今回の削除により既取得のbrackets-manager.js 29原本・gamecontroller.js 14原本は今回の対象外機能の研究履歴（gamecontrollerの単独パッド共通部品は必要な場合のみ再評価）。追加の大会代替候補や2人割当専用コードを採用/収集しない。リプレイ、バックアップ、保存データ検証など残存機能の調査を優先する。今回新たに検索した大会代替候補は原本未取得・未保存。

## 2026-12-18 01-B リプレイ・バックアップ・データ検証原本の追加
[比較/現行適用](REPLAY_BACKUP_VALIDATION_SOURCE_RESEARCH_20261218.md)・[版固定原本台帳](third_party/replay-backup-validation-research/MANIFEST.json)。96原本照合/94新規/2既存、7リポジトリ。既存論理tick/入力/PRNG/保存を優先。リプレイはm2-md記録方式・検査、バックアップは非圧縮JSON/base64を第一比較候補、明示の型/容量/不正入力検査・SHA256・既存トランザクション。fflateのZIP等テストはTODO、Natrixはライセンス不一致、JTD別fixtureは権利未確認のため直接採用しない。CJS/TS/UMD適用・残存機能の原本/依存正式照合を継続。製品未検証。削除済みの大会/お気に入り/ローカル2人対戦は対象外。

## 2026-12-18 01-B 練習・日替わり・実績・音声原本の追加
- [詳細・適用先](TUTORIAL_CHALLENGE_AUDIO_SOURCE_RESEARCH_20261218.md)・[版固定実コード](third_party/tutorial-challenge-audio-research/MANIFEST.json)。5リポジトリ98原本、新規95・既存再利用3。driver.jsのイベント順・完了ラッチ/取消、taneの時区分と日付妥当性、jsonlogicの条件評価と独立compat fixture、WPTのモノラル混合期待値を確認。各既存Clock/Session/FLOW/PRNG/AudioManager/schemaへの適用条件を記録。外部fixture/ツールの全試験は行っていない。削除機能の追加収集なし、製品変更なし。01-B未合格。

## 2026-12-18 01-B 全機能への適用・依存照合
[全93 IDの対応](FEATURE_CODE_APPLICATION_TRACE_20261218.md)・[機械可読台帳](FEATURE_CODE_APPLICATION_TRACE_20261218.json)・[Windows/Worker/SHA固定原本](third_party/runtime-boundary-research/MANIFEST.json)。15選定部品、旧61＋追加32＝93追跡、全体除外4。既存6台帳514/514 SHA、旧66/66選択ファイル一致。追加63点。ソース・利用範囲・試験原本を対応し、全体導入しない比較候補を分離。Windows CIのnpm lockと推移権利の閉包未完、上流Packager yarn.lockの17/17直接依存版は確認。製品未変更、01-B未合格。


## 2026-12-18｜01-B 最終資料判定（旧未合格記録の更新）
[実CI依存・公開原本・権利・適用境界と最終照合](BUILD_DEPENDENCY_CLOSURE_20261218.md)。成功ビルド実lock50/50、配布tarball53/53 SHA512とライセンス一致、Windows Playwright再生成lock必須2/任意非Windows1、両lock dry-run成功。Node・FFmpeg・Electron/Chromium通知を保存。既存577/577、旧66/66、アンカー58/58、選定113/113一致、93 IDの未対応0。01-B資料合格（保存後照合で確定）、製品・CI・既存試験の変更/実行なし。次は01-C。旧ブラウザ配布・非採用CPU等は現行条件ではない。
