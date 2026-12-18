> **現行範囲（2026-12-18・優先）**：[素材仕様・調達結果](ASSET_FINAL_SELECTION_20261218.md)、[個別素材カタログ](assets/CURRENT_ASSET_CATALOG_20261218.json)、[3案比較](ASSET_MOODBOARD_20261218.md)。旧記録の機能不採用、素材数限定、採否保留などは現行承認範囲を上記で置換し、旧38枠・旧検査・旧数値は保持。製品制作・試聴・実機動作は02。

旧素材48点・差替え38枠は維持。追加公開原本/権利資料104点、固定版声規約8点、比較画像3枚、全93 IDの追跡を新台帳へ増補した。権利不明の品質素材は採用候補にせず、自作は制作時の権利・編集元・書出SHAを記録。

# 01-C 素材調達・権利登録台帳（確定設計・2026-12-16）

本節および[素材正本](assets/ASSET_MANIFEST.json)を優先。旧候補は下部履歴として保存。01-Cの判定は用途・形式・数寸法・入手制作方法・権利・差し替え画面・保存・例外の確定であり、製品実動作合格ではない。

| 対象 | 数 | 用途・取得/制作方法・権利 |
|---|---:|---|
| ぷよ本体 | 5 | A赤/B緑/C青/D黄/E紫。同一128×128透過PNG。Kenney Puzzle Pack 2のCC0灰色球のパレット派生。原本・派生SHA・寸法・方法は正本。 |
| 連鎖SE | 19 | Kenney Interface Soundsの異なる19ファイル。1～19の独立ID。製品用は02でPCM16 WAVへデコード、原音のピーク確認・必要時減衰。 |
| 通常SE | 11 | 着地、共通消去、全消し、回転、決定、取消、開始、ゲームオーバー、結果、警告、ポーズ。Kenney CC0の11ファイル。 |
| BGM | 3枠/2曲 | タイトル・結果は同じ標準メニュー曲、プレイは別の標準曲。3枠とも独立変更可。qubodup CC0の作者明示された2ループ原本。02で非対応環境用PCM WAVも用意。 |
| UIその他 | 15種類 | ロゴ、背景、盤面枠、盤面背景、NEXT、得点数字、ボタン等、設定、ポーズ、結果、演出、影、説明、OSフォント、favicon/OG画像。正本に用途・数量・寸法/レスポンシブ方式・制作方法・権利・例外を個別記載。実制作は02。 |

## 保存証拠
- 48実ファイル（PNG14、OGG32、MP3 2）。旧20件の構造検査を引継ぎ、今回追加28件を実際に再取得・構造/CRC検査、28/28一致。サンプル全48件の現在のファイル名・Blob SHA・サイズをGitHubディレクトリ一覧と突合し48/48一致。
- 5色派生は元の画像データ(IDAT)と透過(tRNS)をそのまま維持し、パレットだけ変更。PNG全チャンクCRC一致。19連鎖SEは異なる19 Blob SHA。
- [追加検査1](assets/ADDITIONAL_INTEGRITY_BATCH1_20261216.json) 14件、[追加検査2](assets/ADDITIONAL_INTEGRITY_BATCH2_20261216.json) 7件、[追加検査3](assets/ADDITIONAL_INTEGRITY_BATCH3_20261216.json) 7件、[旧検査](assets/INTEGRITY_AUDIT_20261216.json)20件。
- 権利：Kenneyの公式[Puzzle Pack 2](https://kenney.nl/assets/puzzle-pack-2)、[Interface Sounds](https://kenney.nl/assets/interface-sounds)、qubodupの[Two Simple Game Music Loops](https://opengameart.org/content/two-simple-game-music-loops)のCC0表示、配布元・収録ファイル・ミラー固定版を確認。[CC0](https://creativecommons.org/publicdomain/zero/1.0/)の複製・変更・再配布条件を適用。作者Kenney・qubodupの出典をクレジットへ記載。公式ぷよぷよの名称ロゴ・キャラ・音声を使用しない。
- 旧MP3候補2曲は標準配布素材として不採用。Level Themeは原典を直接取得できず保留、Alex McCulloch曲はCC0表示確認済みだが今回は不要。どちらも研究サンプルとして保持し公開用assetsへの同梱禁止。
- 外部候補検索：Board Game Packは5色駒を確認したが実画像single00が人型駒なので不採用。Puzzle Pack 1の五角形は差し替え試験用、Puzzle Pack 2のBallsは黒青灰黄のみで不足→CC0灰色球のパレット派生を採用。元灰色球と5色試作を保存済み。

## 仕様書と検査対応
[AUDIO_AND_CHAIN_SPEC](AUDIO_AND_CHAIN_SPEC.md)／[IMAGE_AND_SKIN_SPEC](IMAGE_AND_SKIN_SPEC.md)／[ASSET_REPLACEMENT_SPEC](ASSET_REPLACEMENT_SPEC.md)／[ASSET_MANIFEST](assets/ASSET_MANIFEST.json)。38差し替えID、15UI制作項目に取得位置または制作方法、権利、テスト参照を設定。UIと音の最終質感・PCM変換・ループ境界・実ブラウザ復号・永続化・実プレイの試験は未実施。02の対応検証を省略しない。

--- 

## 旧調査履歴（下記の未確定記述は上記確定設計より優先しない）

# 01-C 素材調達・権利登録台帳（第1回）

**注意**：下記は一次調査。**ダウンロード・採用・ファイル内容検査は実施していない**。CC0の素材パックが存在することと、ゲームに適したファイルがあることは別。

| 優先 | 必要な素材 | 候補／原典 | 公開表示の権利 | 現状・不足 |
|---|---|---|---|---|
| 必須 | 色別のぷよ本体画像 | [Kenney Puzzle Pack 2](https://kenney.nl/assets/puzzle-pack-2) | 公式ページでCC0、795ファイル | **候補**：丸い連鎖駒として適切か、各色・透過・解像度は未照合。非適合なら独自素材制作仕様を確定 |
| 必須 | タイトルUI・ボタン画像 | [Kenney Puzzle Pack 2](https://kenney.nl/assets/puzzle-pack-2) 等 | 当該パック公式表示CC0 | **候補**：ロゴ・固有意匠は独自制作。公式ゲームのロゴ・キャラは不使用 |
| 必須 | クリック・決定・キャンセル・連鎖SE | [Kenney Interface Sounds](https://kenney.nl/assets/interface-sounds) | 公式ページにCC0・100件を確認。収録音源の実ファイルとゲーム適合は未検査 | **候補**：連鎖1～高連鎖を区別できる音が何個あるか未確認。ライセンスと構成ファイルの再取得必要 |
| 必須 | タイトル・プレイ・結果画面BGM | [OpenGameArt music loop variations](https://opengameart.org/content/music-loop-variations)、[OpenGameArt music loops](https://opengameart.org/content/music-loops-0) | 作品ページにCC0を表示 | **候補**：ループ長、曲調、コーデック、ダウンロード音源の権利を確認し、画面別の採用曲は未決定 |
| 必須 | 消去/連鎖/全消しエフェクト・数字 | 素材候補の調査中 | **未確認** | 形式・アニメーションの方式を決定する |
| 必須 | フォント | システムフォント／自由利用フォントを検討 | 未決定 | 配信時の読み込み、表示崩れ、ライセンスを確認 |
| 必須 | テスト用の壊れた画像/音声と小さい正規音源 | テスト素材を新規作成する案 | 自作素材の使用条件を登録 | 検査パターンと取得証拠未作成 |

## 原典検査済み
- Kenney Puzzle Pack 2: https://kenney.nl/assets/puzzle-pack-2 （2026-12-16閲覧。公式ページで `License Creative Commons CC0`、795件を確認）
- Kenney Interface Sounds CC0： https://github.com/Calinou/kenney-interface-sounds/blob/master/LICENSE.txt （2026-12-16確認。リポジトリのライセンス文言）
- SEGA公式作品紹介 https://www.sega.jp/history/arcade/product/9156/ ：ゲームルールの参考用。**画像や音を取得して配布する許可ではない**。

## 必須チェック欄（素材1件ごと）
- [ ] 候補の実ファイル取得
- [ ] 原典で実ライセンス・必要な署名／クレジット／再配布条件確認
- [ ] ファイルタイプ・サイズ・長さ／解像度の実測
- [ ] ゲーム用途への適合確認
- [ ] 置換・プレビュー・初期状態への復元方法確定
- [ ] 実装に必要なフォルダ・ファイル名・差し替えID決定
- [ ] 02テストIDとの対応記録

**この台帳の進捗は素材確保済みではなく、候補確認段階。**
## 追加確認：2026-12-16
- Kenney Interface Sounds 公式 https://kenney.nl/assets/interface-sounds : CC0、100個を表示。**セット内の個別音声名・再生内容は未検査**。
- Kenney Music Jingles https://kenney.nl/assets/music-jingles : CC0、85ファイル。短いジングルでありBGMの長時間ループに適するかは未評価。
- OpenGameArt music loop variations https://opengameart.org/content/music-loop-variations : CC0、6ループ掲載。個別データ取得・再生確認は未実施。
- OpenGameArt music loops https://opengameart.org/content/music-loops-0 : CC0、wav/mp3候補（複数ZIP）。実ファイル取得・適合検証未実施。
- 素材使用時は**各ファイルの実物・付属ライセンス・クレジット条件**を最終確認してから取り込む。検索結果にCC0とあるだけで採用確定しない。

## 2026-12-16 実ファイル収集実績
- **Kenney Puzzle Pack 2の球PNG 4ファイル、Kenney Interface SoundsのOGG 4ファイル**を公開再配布先から取得し、`docs/01/assets/samples/` に実バイトを保存した。
- 取得元とGit Blob SHA-1が**8件すべて一致**。資料・原典・権利・ファイル名・SHAは `assets/PROVENANCE.md`。
- **採用確定ではない**。PNG4色は青・黄・灰・黒であり、赤・緑等を含むゲーム本体の色別最終素材ではない。OGG4件はボタン等の短音であり、連鎖数ごとの十分なSEやBGMは未確保。
- BGM追加候補： [OpenGameArt「Two Simple Game Music Loops」](https://opengameart.org/content/two-simple-game-music-loops)、[Zuujis CC0音楽ミラー](https://github.com/zuujis-cc0/opengameart-music-19) の `main-menu-music-loop`（後者の配布物は約2.6MB）。これらは**候補確認のみ**でダウンロード・試聴・最終採用は未実施。

## 第3回：メニューBGMの原典付き実ファイル取得（2026-12-16）
- `docs/01/assets/samples/bgm-menu-source.mp3` へ、OpenGameArt原典 [Main Menu Music (Loop)](https://opengameart.org/content/main-menu-music-loop)（Pro Sensory/Alex McCulloch、CC0表示）に対応するMP3を公開ミラー `zuujis-cc0/opengameart-music-19` から取得。Git Blob SHA `fcd031f312755b435d81468e91446a6117f0b0cf` の一致を確認。
- 作者のクレジット希望「Alex McCulloch」を記録。**タイトルBGMとしての正式採用・ループの継ぎ目・音量・音質・実機再生は未確認**。設定画面のBGM差し替え機能で検証するための候補として保持する。
- サンプル取得の累計は**PNG4・OGG4・MP3 1＝9件**。連鎖別の十分な専用SE、各画面別BGM、完成用画像が揃ったわけではない。

## 取得サンプルの実フォーマット確認（2026-12-16）
- **PNG4件**：復号した実バイナリのPNGシグネチャを確認し、IHDRの寸法が **128×128px**、各 **878 bytes** と判定。色：青・黄・灰・黒。標準の色構成を確定したわけではない。
- **OGG4件**：実バイナリの `OggS`、Vorbis識別子、サンプルレート **44,100Hz** を確認。実サイズ：click 4,876 bytes／confirmation 8,968／drop 5,859／bong 4,848。
- **MP3 BGM1件**：取得元Git blobとのSHA一致を確認済み（約2.6MB）。**実デコード・再生・ループ評価は未実施**。音量・収録尺・ブラウザ対応を未検証と明記。
- このデータ検査は **画像・音声の形式のヘッダー確認であり、視覚品質・聴覚品質・ゲーム上での動作実証ではない**。


## 追加実収集｜5色画像と5種のSE（2026-12-16）
- **Puzzle Pack 1の5色一式**（赤・緑・青・黄・紫の同一図形）：`assets/samples/polygon-*.png`。公式 CC0、ファイル5/5 SHA照合。輪郭は五角形なので**ぷよ球の最終画像ではなく、ユーザーによる色別画像差し替え試験用**。
- **Interface Soundsの `maximize_001～005.ogg`**：各ファイルを保存し5/5のSHA照合、OggS/Vorbisを解析。音の長さ0.212～0.526秒。**5段階別SE差し替え用サンプルであり、音響的な品質・段階感はまだ検証していない**。
- 公式音源と公開ミラーのファイル対応・Git SHAは `assets/PROVENANCE.md` を参照。音源形式互換は [MDN canPlayType](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/canPlayType)・[decodeAudioData](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData) を参考に、02の実機テストにて確認。
- **現在の取得総数19件**（PNG9 / OGG9 / MP3 1）。タイトル/プレイ/結果の全BGM、音声の視聴、連鎖演出の品質は未完。


## BGM追加検証用サンプル（2026-12-16）
- `assets/samples/bgm-level-theme.mp3`（2,183,627 bytes）：tamesu作「Level Theme」の公開CC0二次情報とミラーMANIFESTを確認し、取得元/保存先のGit SHAを一致確認。
- 原典OpenGameArtの作品ページへアクセスできず**最終的なライセンス確認は保留**。再生・ループ・音圧・ブラウザ互換も未実施。
- 実保存済みサンプル累計：**20件（PNG9・OGG9・MP3 2）**。ただしBGMは両方未採用で、公開用の音楽が確定したわけではない。

## 2026-12-16｜01-C：取得済みPNG 9件・OGG 9件の完全性検査

- **具体的作業**：GitHubに保存済みの**PNG9件＋OGG9件＝18件**を実ファイルとして再取得し、全PNGチャンクのCRCと全OGGページのCRCを再計算。ファイル境界・終了状態も検査して **18/18 PASS**。
- PNG9件は**透過属性を持つ8bit indexed-color**。検証用丸型4件は各128×128px、五角形5件は各48×46px。透過パレットはW3C PNGのtRNS形式で確認。
- OGG9件はOgg Vorbis（44,100Hz、mono8件／stereo1件）。構造上の時間は **約0.100～0.526秒**。保存済みOGG9件すべてのページCRC・順序・BOS/EOSが正常。
- **測定ログ／元Git Blob SHA**：[`assets/INTEGRITY_AUDIT_20261216.json`](assets/INTEGRITY_AUDIT_20261216.json)。個別表と条件：[`assets/INTEGRITY_AUDIT_20261216.md`](assets/INTEGRITY_AUDIT_20261216.md)。
- **未完**：実際のPNG描画、OGG/MP3のブラウザデコード・音質、最終利用する5色ぷよ球の同一形状素材、画面別BGM、連鎖段階の音の品質評価・採否。今回MP3 2件は検査対象外。**ファイルが破損していないことは、ゲームへの採用決定や工程01完了を意味しない。**

## 2026-12-16｜01-C：BGM候補MP3 2件の全フレーム構造確認

- **作業内容**：保存済みのメニューBGM（2,634,971 bytes）と「Level Theme」（2,183,627 bytes）をGitHubから実バイナリで再取得。MPEGフレームヘッダー／フレーム長を全フレーム順に検査し、末尾までギャップ0・不正ヘッダー0を確認。
- **検査結果**：メニュー用 **4,201/4,201フレーム**、Level Theme **3,483/3,483フレーム**を追跡。両方MPEG-1 Layer III・44.1kHz・stereo・192kbps。推定長は約109.740秒と90.984秒。
- **集計**：収集済みPNG9／OGG9／MP3 2、**計20ファイルすべてについて対象とした構造チェックを実施し20/20合格**。MP3音声ペイロードのCRC検証はしていない。検査内容の区別は `assets/INTEGRITY_AUDIT_20261216.md`、Git Blob SHAと数値は `assets/INTEGRITY_AUDIT_20261216.json`。
- **未完了**：音声を実際にデコード・試聴したことにはならない。ループの継ぎ目、音量、ゲーム用途、画面別の正式採用、原典の権利確認（特にLevel Theme）は未完了。**01-Cの採用ゲートは未合格**。
