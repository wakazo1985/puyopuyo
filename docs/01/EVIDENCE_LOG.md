# 現行追加証拠｜01-F（2026-12-22 JST）
- 基準 `ffc8453da824f1765e60b7f67c3a9a7af3375717`、[31候補・11情報源の独立照合](handoff-20261222/INDEPENDENT_COMPLETENESS_AUDIT.json)、[SHA照合台帳](handoff-20261222/REFERENCE_AUDIT.json)。
- 独立調査のユーザー報告（戻り操作、混在入力、ポーズ中落下）はE-UI-ROUTES/E-INPUT-ALL/E-VS-PAUSEに対応。ゲーム比較は機能研究のみ、既存ゲームのアセット/具体画面は採用しない。
- 元の原本保存を再取得したGit treeで参照: legacySource 79/79、legacyAsset 48/48、legacyLicense 22/22、legacyLedger 21/21、packets 113/113、build 151/151、newAsset 104/104、qaNew 13/13、archiveManifests 718/718。旧18仕様変更は現在SHAと旧SHA併記、旧D/E STATUS変更は履歴更新。
- WPT固定コミットライセンス原本を補完（[原本](handoff-20261222/originals/web-platform-tests/wpt/LICENSE.md)）。BSD-3-Clause。113参照を配布権利・依存メタデータ・02適用先に接続。
- 既存製品11ファイル、旧CI成功/失敗の再取得を独立台帳に記録。現行製品試験0。

---

# 工程01 実行証拠・確認ログ

日時：2026-12-16（日本時間）。作業範囲：GitHub `wakazo1985/puyopuyo` の01調査。**02のゲーム制作・実機テスト・公開操作は行っていない。**

## 2026-12-16 現行01-F照合（最優先の状態）
- [原本・採用・素材・検証監査](HANDOFF_EVIDENCE_CURRENT_20261216.json)：21台帳302/302明示path/SHA記録一致、採用参照79/79（66固有）、ライセンス22パス、素材48/48、検証参照47件。旧288と283の集計差は累計値を正本にせず現行明示記録を使用。旧70参照は79延べ/66固有へ訂正。
- [機能対応表](HANDOFF_TRACE_CURRENT_20261216.json)：61行の採否（52必須、2採用、7非採用）、90状態・53素材/UI・54テスト対応。現行PC・パッド仕様、権利/固定版と検証条件を反映。
- [引継ぎ](HANDOFF_TO_02.md)・[採否](DECISIONS.md)確定。公式Howler/idb-keyval/Kenney/GitHub Pagesの外部根拠再確認。Kenneyページ本文アクセス制限は既存CC0原典・同梱証拠を維持。全ゲーム実装/実機/公開0、01-G独立監査未実施。

## 2026-12-16 01-G独立照合（現行最終判定）
- [確定ROADMAP_02](../../ROADMAP_02.md)、[実行台帳](ROADMAP_02_EXECUTION_20261216.json)、[独立照合](ROADMAP_02_INDEPENDENT_AUDIT_20261216.json)。保存済みMarkdownとJSON・61機能・54ケース・13技術行・原本SHA・素材・画面を別処理で比較。6件の最終テスト責任工程の依存訂正、初回19/20の02-A回帰具体性不足を修正し全20/20。01-Gの判定は設計検査のみ。工程02は未着手。16ゲートの証拠を保存し再取得で確認する。
- 確定した01-Gの資料を変更したためQA参照のSHA 3件を更新。実機・実DB・公開・製品試験なし。

## GitHub本体の開始時点
- GitHub接続で `wakazo1985/puyopuyo` のルートを読み、開始時点のファイルは **ROADMAP_01.md のみ**と確認。
- 開始時のmain：`53ac8189c355c5b5c5681ad35fb21976c7e130de`。この時点で `docs/01/FEATURE_MATRIX.md` は未作成。
- 既存のROADMAP_01.md は保持し、作業対象は01の調査資料追加のみ。

## 公式原典（本文確認）
| 出典 | 実際に確認した内容 | どの仕様に関連するか |
|---|---|---|
| [セガ初代紹介](https://www.sega.jp/history/arcade/product/9156/) | 6列、2個1組、4～5色、同色4個以上消去 | RULE_SPEC 盤面・消去 |
| [セガぷよぷよ通](https://archives.sega.jp/3d/archives2/puyo2/) | 左右移動、下落下、A/B回転、上下左右4個、相殺など | RULE_SPEC 操作・モード差 |
| [MDN Autoplay](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay) | 音の初回自動再生はブラウザによりブロック。play()の失敗とユーザー操作で復帰 | AUDIO_AND_CHAIN_SPEC |
| [Kenney Puzzle Pack 2](https://kenney.nl/assets/puzzle-pack-2) | 公式ページ CC0 と795素材の表示 | ASSET_REGISTER（候補であり未取得） |
| [GitHub Pages公式](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) | branch root/docs またはActionsから公開できる | DEPLOY_PLANの調査入口 |
| [MDN IndexedDB](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API/Using_IndexedDB) | ブラウザ内の構造化データを管理する手段 | SETTINGS_AND_STORAGE_SPEC調査入口 |

## 実コードを開いて確認した公開実装
| レポジトリ | 確認版（main/master先頭） | 確認した実ファイルと知見 |
|---|---|---|
| sergiss/puyo-puyo | `443137de379cb29f46b3c10c69c7d9f4b0a989e8` | LICENSE MIT; index.html、resources/js/grid.js/game.js/pair.jsを取得。Canvas、盤面、回転、消去、スコアを確認 |
| shjang1007/puyo-puyo | `6814ab86f156e4a7bba46442b924e02c56288f9e` | lib/board.jsとlib/game.js取得。6×12、BFS、Canvas、音声、操作を確認。直下LICENSE不在 |
| kamoi-kenichi/lumapuyo | `7dff27531424d9a6cdf8f474783f7183b9134044` | src/stage.js/game.js/image.js/effects.js/config.jsを取得。連鎖SEは5で頭打ち。直下LICENSE不在 |
| citrus610/lys | `c44b1eb62db117aaf115a74c0daaec1f098dc12a` | LICENSE MITとREADME取得。AI/コア・検証の参考、ブラウザ移植検証なし |

## 未実行事項と状態
- 実際の外部ゲームのブラウザでの動作・再現テスト：**未実施**
- 音声・画像ファイルのダウンロードとハッシュ記録：**未実施**
- 素材の利用可否最終判断：**未実施**
- 対応ブラウザ・モバイル実機検証：**未実施**
- 02「制作・検証」用 ROADMAP_02.md の確定：**未実施**
- 01完了ゲート16/16：**未達**

## 2026-12-16 実施結果の追記
- docs/01 の21ファイルと root ROADMAP_01.md / ROADMAP_02.md（暫定版）の計23ファイルをGitHub APIのディレクトリ一覧で存在確認（main `1955d616a33e767b421af6339bafa45d42935c15`）。
- 中間更新で古いGitツリーを基準にしたため7ファイルが欠落していた事実を認識し、保存済みコミット `fd38e6db882548aadf7115f9c3cf359a25a3e164` から復元。修正コミット `1955d616a33e767b421af6339bafa45d42935c15`。再取得で21/21ファイルを確認した。
- 02ロードマップ暫定版を作成：`ROADMAP_02.md`。作業13工程に前提、成果、検証、合格、不合格時再修正を定義。**01最終仕様と未照合のため01-G合格ではない**。
- FEATURE_MATRIXには61行、TEST_CASESには30例を登録。**ゲームを実行したテスト件数は0**。
- 2連鎖TC-R05用の6列×12段の盤面について、Pythonで上下左右の4連結探索→消去→重力→再探索の独立検査を1ケース実行：**1段目A×5消去、2段目B×4消去、残り0**を確認。これは**参考検証盤面の整合性確認のみ**であり、ゲーム本体のテスト結果ではない。
- 素材追加調査： https://kenney.nl/assets/interface-sounds (公式CC0、100件)、 https://kenney.nl/assets/music-jingles (公式CC0)、 https://opengameart.org/content/music-loop-variations (作品ページCC0)、https://opengameart.org/content/music-loops-0 (作品ページCC0)。**実音声ダウンロード・試聴なし**。
- 進捗：ROADMAP_01の16ゲート合格証拠はまだ揃っておらず、**01完了宣言をしない**。

## 第2回実調査：バイナリ収集と正解データ（2026-12-16）
- `shorepine/kenney` の Puzzle Pack 2 ボール PNG 4件および `hipdiscovery/Free-Sound-Effects` の Kenney Interface Sounds OGG 4件を`fetch_file(encoding=base64)`で取得。利用可能なGitHub Blobに格納後、**取込先SHA＝取得元SHA**を8/8件確認。
- これらは01のテスト用バイナリであり、権利確認にはKenney公式ページ・再配布先の由来資料・ライセンス本文を使用。見た目・音・対応ブラウザは未テスト。
- TC-R01～R06の盤面をPythonの独立グループ探索・重力シミュレーションで検査し**6/6期待一致**。TC-R04二色同時、TC-R05二段階連鎖を含む。ゲーム本体での試験ではない。
- 得点計算の候補をコミュニティ資料2件（`puyo-euphonic.com`、`puyo-camp.jp`）で照合。TC-R02=40、R04=240、R05=420の候補値。
- `HJOW/puyow` のLICENSE/README.en.md/package.jsonからApache-2.0、6×12の仕様、タッチ、ゲームパッド、Playwrightテストコマンドの存在を確認。実行試験は未実施。
- **01ゲート16/16未達、02実装未着手、03未着手。**

## 2026-12-16 メニューBGM取得記録
- OpenGameArt `https://opengameart.org/content/main-menu-music-loop` の作者・CC0表示を検索原典で確認。作者表記希望：Alex McCulloch。
- ミラー `zuujis-cc0/opengameart-music-19` の `main-menu-music-loop/main_menu_music_mastered_0.mp3`（基準main `389cbc8ea7cba70b262c654936942c38392425e9`）をbase64で取得し、自リポジトリへGit Blob `fcd031f312755b435d81468e91446a6117f0b0cf` としてコピー。取得元SHAと一致。**未試聴・未採用**。

## 2026-12-16 第3回の実証
- GitHub `docs/01/test_data/verify-fixtures.mjs` を再取得してソースハッシュを照合。独立Node検証を**6ケース実行して6/6 PASS**：TC-R01(0個)、TC-R02(4個)、TC-R03(斜め非連結)、TC-R04(同時8個)、TC-R05(5+4の2連鎖)、TC-R06(4個)。得点候補の期待値も一致。
- 取得サンプルPNG4件について、Base64復号してPNG署名・128×128・各878バイトを確認。OGG4件についてOggS/Vorbis/44.1kHzと正確なサイズを検査。ゲーム実機での試験とは区別。
- 新資料：Phaser 4 MITとPhaser AE（非OSS）の別製品であること、およびAE Faller拡張が**Pro有料パック**であることを公式サイトで確認したため、追加課金禁止ルールに従い **Faller不採用**。
- 隠し13段/14段および敗北位置にはルール差があることを利用者研究資料・公式に照合。最終採用ルール・境界試験は未確定。


## 工程01：追加収集・3連鎖参考データ（2026-12-16）
- 取得元：[Kenney Puzzle Pack 1](https://kenney.nl/assets/puzzle-pack-1) CC0、`shorepine/kenney`の色別ポリゴン5件。**SHA一致5/5**。
- 取得元：[Kenney Interface Sounds](https://kenney.nl/assets/interface-sounds) CC0、`hipdiscovery/Free-Sound-Effects`のmaximize OGG5件。**SHA一致5/5**。Ogg/Vorbisのメタデータからサンプルレート・収録時間を算出。詳細 `assets/PROVENANCE.md`。
- 新候補： [maximilianfeix/plinkfx](https://github.com/maximilianfeix/plinkfx) のLICENSEとLICENSE-SOUNDS、README、package.jsonを取得・確認。**MITはプログラム、CC0はサウンド定義と生成音源**。READMEに`combo-chain`をピッチ変更して連鎖音に使う例。まだ生成・採用していない。
- TC-R11の3連鎖盤面を独立Pythonで検査し、A5→B5→C4の3段を確認、仮得点式で1240点。**ゲーム実機0件のまま**。


## 工程01｜7ケース独立検査とMP3候補取得（2026-12-16）
- GitHub mainの`TC-R01`～`TC-R06`、`TC-R11` の7つのJSONを個別に取得。V8上で独立実装した4方向グループ探索・同時消去・列ごとの重力・仮得点計算にかけ、**7/7件がexpectedの全フィールドと一致**。TC-R11：3段階、A5/B5/C4、消去14、1240点、盤面空。これは検証データの独立試験であり、ゲームエンジンおよび新しいNodeスクリプトの実行結果ではない。
- 追加MP3：`level-theme/level_theme_0.mp3` を公開ミラーから取得し、`docs/01/assets/samples/bgm-level-theme.mp3` のGit Blob SHA `0f5a91ce3174b553538378ce13575f31902d2c1f` と一致。原典ライセンスは二次資料でCC0と表示、作品本文未確認。音の試聴・再生・ループ検査は未実施。


## 2026-12-16 要求↔テストID照合の実行記録
- GitHub `FEATURE_MATRIX.md` の全61行をパースし、`REQUIREMENT_TEST_TRACE.md` に各行の具体的な02作業IDとテストIDを設定。
- `TEST_CASES.md` に追加23件を定義。既存30件とTC-R11の合計54テストIDが参照できることを文字列ベースで突合。**未知のテストID参照0件**。
- 確認したのは資料間の相互参照であり、ルール・素材・アプリの実動作や採否の最終検査ではない。


## 01-G 依存関係補強後の最終再照合（2026-12-16）
- 追加収集114原本を照合、79採用参照/66固有の全文字句調査、直接依存59件（保存54・選択範囲外3・上流生成物2）、13作業58参照を登録。[具体的使用箇所](CODE_DEPENDENCY_FINAL_20261216.md)、[依存辺](dependency_audit/selected-direct-dependencies-final.json)、[独立再照合24/24](ROADMAP_02_DEPENDENCY_FINAL_AUDIT_20261216.json)。
- 旧20項目を再実行、追加4項目を照合。上流の全関数の完全コールグラフ/コンパイル、製品実装/実DB/音声/実機/公開は未実施。01の選択部品・制作入力の整合性を判定し、既存16ゲートを満たす。QA参照SHA 1件更新。02開始は保存・再取得確認後。
