# 工程01｜実際に取得した素材サンプルの原典・権利

取得日：2026-12-16。場所：`docs/01/assets/samples/`。**これは実際にGitHubへ取り込んだ検証用サンプルであり、完成ゲーム用の採用素材ではありません。**

## 権利と取込経路
- **PNG4件**：Kenney [Puzzle Pack 2](https://kenney.nl/assets/puzzle-pack-2)（公式ページのライセンス：CC0）。公開ミラー `shorepine/kenney` の `2d/Puzzle Pack 2/Balls/` から取得。[同ミラーの説明](https://github.com/shorepine/kenney)もKenneyのCC0素材として記載。実ファイルのバイナリをGitHubからBase64で取得し、取込先でGit Blob SHAが一致したことを確認。
- **OGG4件**：Kenney [Interface Sounds](https://kenney.nl/assets/interface-sounds)（公式ページCC0）。公開再配布先 `hipdiscovery/Free-Sound-Effects` の `audio/kenney-interface/` から取得。[公開元の由来監査](https://github.com/hipdiscovery/Free-Sound-Effects/blob/main/docs/SOURCES.md)で「オリジナル配布ZIPのライセンスを確認」「100のOgg原本をそのまま収録」を説明。[同梱ライセンス証拠](https://github.com/hipdiscovery/Free-Sound-Effects/blob/main/licenses/kenney-interface.txt)も確認。
- [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) に基づく。Kenneyの商標をゲーム名やタイトルに流用せず、公式ぷよぷよの画像・音声・キャラは使用しない。

## 取込ファイル（Git SHA-1＝対象Gitオブジェクトのハッシュ）
| GitHub保存先 | 取得元 | 形式 | Git Blob SHA | 検証状態 |
|---|---|---|---|---|
| `docs/01/assets/samples/puyo-blue.png` | [shorepine/kenney/2d/Puzzle Pack 2/Balls/Blue/ballBlue_01.png](https://github.com/shorepine/kenney/blob/HEAD/2d/Puzzle%20Pack%202/Balls/Blue/ballBlue_01.png) | PNG | `b1414b789a86008d27c87a386ae28a363756318c` | **取得・SHA一致**／再生・見た目の品質・対応端末は未検証 |
| `docs/01/assets/samples/puyo-yellow.png` | [shorepine/kenney/2d/Puzzle Pack 2/Balls/Yellow/ballYellow_01.png](https://github.com/shorepine/kenney/blob/HEAD/2d/Puzzle%20Pack%202/Balls/Yellow/ballYellow_01.png) | PNG | `0ac4064be30e8d150b47ead455a3661e3cd2aecf` | **取得・SHA一致**／再生・見た目の品質・対応端末は未検証 |
| `docs/01/assets/samples/puyo-grey.png` | [shorepine/kenney/2d/Puzzle Pack 2/Balls/Grey/ballGrey_01.png](https://github.com/shorepine/kenney/blob/HEAD/2d/Puzzle%20Pack%202/Balls/Grey/ballGrey_01.png) | PNG | `2ecc6e96c1a609377a957c89018b040fe36f109b` | **取得・SHA一致**／再生・見た目の品質・対応端末は未検証 |
| `docs/01/assets/samples/puyo-black.png` | [shorepine/kenney/2d/Puzzle Pack 2/Balls/Black/ballBlack_01.png](https://github.com/shorepine/kenney/blob/HEAD/2d/Puzzle%20Pack%202/Balls/Black/ballBlack_01.png) | PNG | `dae52606ecd1bbcfb97d98001bd9fa4c597ef2c2` | **取得・SHA一致**／再生・見た目の品質・対応端末は未検証 |
| `docs/01/assets/samples/click_001.ogg` | [hipdiscovery/Free-Sound-Effects/audio/kenney-interface/click_001.ogg](https://github.com/hipdiscovery/Free-Sound-Effects/blob/HEAD/audio/kenney-interface/click_001.ogg) | OGG | `7ca77c7186126ce177640aad0c7ccc4c59bf4446` | **取得・SHA一致**／再生・見た目の品質・対応端末は未検証 |
| `docs/01/assets/samples/confirmation_001.ogg` | [hipdiscovery/Free-Sound-Effects/audio/kenney-interface/confirmation_001.ogg](https://github.com/hipdiscovery/Free-Sound-Effects/blob/HEAD/audio/kenney-interface/confirmation_001.ogg) | OGG | `78f119c626bd8e9c18a19c0c9175d3e37d3a7a22` | **取得・SHA一致**／再生・見た目の品質・対応端末は未検証 |
| `docs/01/assets/samples/drop_001.ogg` | [hipdiscovery/Free-Sound-Effects/audio/kenney-interface/drop_001.ogg](https://github.com/hipdiscovery/Free-Sound-Effects/blob/HEAD/audio/kenney-interface/drop_001.ogg) | OGG | `091750a730dafb33f7aefd781af78ea9633b08d9` | **取得・SHA一致**／再生・見た目の品質・対応端末は未検証 |
| `docs/01/assets/samples/bong_001.ogg` | [hipdiscovery/Free-Sound-Effects/audio/kenney-interface/bong_001.ogg](https://github.com/hipdiscovery/Free-Sound-Effects/blob/HEAD/audio/kenney-interface/bong_001.ogg) | OGG | `562ddb329e06f5913232c866909eecf6ece87f7d` | **取得・SHA一致**／再生・見た目の品質・対応端末は未検証 |

- **一致8/8件（PNG4件+OGG4件）はGitの内容バイト同一性の検査**。PNGの描画確認、OGGの実際の音・長さ・音量・著作権の最終判断、ブラウザ互換性確認とは異なる。
- Blue/Yellow/Grey/Black の球画像は**色別ファイル差し替え試験の素材**として利用する。要求されている赤・緑などの最終色構成が使えるとは限らない。視認性も未検査。
- OGGはクリック・決定・着地等の試聴/読込テスト候補であり、**1～高連鎖を区別する専用SEをそろえたわけではない**。採用音を最終決定する前に実際に音を聞いて検証する。
- **BGM候補MP3を追加収集（1件）**：`docs/01/assets/samples/bgm-menu-source.mp3`。原典：[OpenGameArt Main Menu Music (Loop)](https://opengameart.org/content/main-menu-music-loop)（作者：Pro Sensory、クレジット表記名 Alex McCulloch、公開ライセンス欄はCC0）。[CC0ミラー保存元](https://github.com/zuujis-cc0/opengameart-music-19/blob/main/main-menu-music-loop/main_menu_music_mastered_0.mp3)から取得し、Git Blob SHA `fcd031f312755b435d81468e91446a6117f0b0cf` の一致を確認。**音の実試聴・ループ継ぎ目・適合判断は未実施**。作者の希望するクレジット「Alex McCulloch」を表示候補にする。
- 上記BGM込みでバイナリ取込は**合計9件、ソースSHA一致9/9**。KenneyのMusic Jinglesは短いジングルであり、長時間ループBGMとは区別。
- サイズ・音量・コーデック対応・再生拒否の実機試験は02開始前の技術比較および02検証で管理する。

**注意：素材取得と制作実装は別工程。** 本ファイルは01素材収集実績だけを示す。

## 取得素材のバイナリヘッダー検査（2026-12-16）
- バイナリをBase64から復号。PNG4件のシグネチャ正常、幅128×高さ128、各878バイト。
- OGG4件の `OggS` ヘッダーと `vorbis` 識別子を確認。サンプルレート44,100Hz。内容サイズは4,876／8,968／5,859／4,848バイト。
- 検査したのは**ファイル構造・Git blob同一性**。画像の色分布・再生時の音質・音量・MP3の途切れ・端末のコーデック可否は未確認。


## 追加収集｜5色画像と連鎖SE検証候補（2026-12-16）
- **色別画像5件**：Kenney公式 [Puzzle Pack 1](https://kenney.nl/assets/puzzle-pack-1) にCC0表示を確認。元ファイルは [shorepine/kenney](https://github.com/shorepine/kenney/tree/master/2d/Puzzle%20Pack%201) の同一シリーズの五角形ポリゴン。**ぷよの最終デザインとしては採用未決定**。差し替え、色違い、画像保持のテスト用。
- **効果音5件**：Kenney公式 [Interface Sounds](https://kenney.nl/assets/interface-sounds) にCC0表示を確認。公開ミラー [hipdiscovery/Free-Sound-Effects](https://github.com/hipdiscovery/Free-Sound-Effects/tree/main/audio/kenney-interface) の `maximize` シリーズ。連鎖段階ごとの**別ファイル割当て試験候補**であり、1～5連鎖の最終音源として適合すると断定しない。
- 各ファイルは取得元のBase64を対象リポジトリにGit Blobとして保存。**10件すべてで取得元Git Blob SHAと一致**（バイナリ同一性であり再生動作の合格ではない）。

| 色 | 保存ファイル | 出典 | Git Blob SHA | 確認範囲 |
|---|---|---|---|---|
| red | `polygon-red.png` | [Kenney Puzzle Pack 1](https://github.com/shorepine/kenney/blob/master/2d/Puzzle%20Pack%201/element_red_polygon_glossy.png) | `f9688ddb4506f260891ea931cfb97878bf56582f` | SHA一致。参考画像の表示を確認 |
| green | `polygon-green.png` | [Kenney Puzzle Pack 1](https://github.com/shorepine/kenney/blob/master/2d/Puzzle%20Pack%201/element_green_polygon_glossy.png) | `d3bbd1cf5670347ae52d92ce15977d21cf1fc9c6` | SHA一致。参考画像の表示を確認 |
| blue | `polygon-blue.png` | [Kenney Puzzle Pack 1](https://github.com/shorepine/kenney/blob/master/2d/Puzzle%20Pack%201/element_blue_polygon_glossy.png) | `c2a85639cf03c885732ab29c02828f73385bdbb0` | SHA一致。参考画像の表示を確認 |
| yellow | `polygon-yellow.png` | [Kenney Puzzle Pack 1](https://github.com/shorepine/kenney/blob/master/2d/Puzzle%20Pack%201/element_yellow_polygon_glossy.png) | `a70514a48d4c987925ebe63ed8cc096b1cd2a909` | SHA一致。参考画像の表示を確認 |
| purple | `polygon-purple.png` | [Kenney Puzzle Pack 1](https://github.com/shorepine/kenney/blob/master/2d/Puzzle%20Pack%201/element_purple_polygon_glossy.png) | `69d92c8afdfd8fe1a274f62c5c1f8b585bb64948` | SHA一致。参考画像の表示を確認 |

| 保存音源 | 出典 | Git Blob SHA | Ogg/Vorbisメタデータ |
|---|---|---|---|
| `maximize_001.ogg` | [Kenney Interface Sounds](https://github.com/hipdiscovery/Free-Sound-Effects/blob/main/audio/kenney-interface/maximize_001.ogg) | `c0a359bd3f298731a4b29af5d2be4fb1e460aed2` | 12111 bytes / 0.258秒 / 44100 Hz |
| `maximize_002.ogg` | [Kenney Interface Sounds](https://github.com/hipdiscovery/Free-Sound-Effects/blob/main/audio/kenney-interface/maximize_002.ogg) | `9284ec2eacc4421c6ac4d4c3fb23721550973511` | 9915 bytes / 0.258秒 / 44100 Hz |
| `maximize_003.ogg` | [Kenney Interface Sounds](https://github.com/hipdiscovery/Free-Sound-Effects/blob/main/audio/kenney-interface/maximize_003.ogg) | `3b65187239b99e18f8ac658358ff4da7e3539f2e` | 11748 bytes / 0.212秒 / 44100 Hz |
| `maximize_004.ogg` | [Kenney Interface Sounds](https://github.com/hipdiscovery/Free-Sound-Effects/blob/main/audio/kenney-interface/maximize_004.ogg) | `0250b1bb720ea7ea8c2c3f708466f9fb6d56a32b` | 17723 bytes / 0.418秒 / 44100 Hz |
| `maximize_005.ogg` | [Kenney Interface Sounds](https://github.com/hipdiscovery/Free-Sound-Effects/blob/main/audio/kenney-interface/maximize_005.ogg) | `0d32c25504200f3e501dfef55e4dad68cf16286f` | 20900 bytes / 0.526秒 / 44100 Hz |

- OGG 5件はOggSページとVorbis識別ヘッダーを読み、ページ末尾のgranule position/44,100Hzから**時間を算出**。実際のサウンド再生・音量・ループ・ブラウザ互換性は**未実施**。
- サンプル収集の累計は**PNG9件（従来4＋今回5）、OGG9件（従来4＋今回5）、MP3 1件、合計19バイナリ**。画像は異なるパック由来の2種類のデザインなので混在した正式な絵柄の決定ではない。
- CC0は素材配布元に関する権利条件。再配布先のブランド名や公式ゲーム素材を採用する許可と混同しない。


## BGM候補追加｜Level Theme（2026-12-16）
- 保存先：`docs/01/assets/samples/bgm-level-theme.mp3`、サイズ2,183,627 bytes。
- 元ファイル：[zuujis-cc0/opengameart-music-19 / level-theme/level_theme_0.mp3](https://github.com/zuujis-cc0/opengameart-music-19/blob/main/level-theme/level_theme_0.mp3) 。保存先Git Blob SHA `0f5a91ce3174b553538378ce13575f31902d2c1f`、取得元Git Blob SHA `0f5a91ce3174b553538378ce13575f31902d2c1f`、**一致**。
- 元出典リンク（ミラーMANIFESTより）：https://opengameart.org/sites/default/files/level_theme_0.mp3 。作者 tamesu、[GetAssetPack掲載](https://getassetpack.com/asset/oga-level-theme) でCC0の二次情報を確認。**OpenGameArt作品ページ本文を直接取得できていないため、原典ライセンスの最終確定は保留**。
- ミラー [MANIFEST.tsv](https://github.com/zuujis-cc0/opengameart-music-19/blob/main/MANIFEST.tsv) に原典URL・サイズ・SHA256が掲載。今回の検査は**取得元と保存先のGit Blob SHA一致**のみ。MANIFESTにあるSHA256との別検証や音声試聴・ループ・音量評価は未実施。
- 本ファイルはゲームプレイ用BGMの**検証候補**であり、完成用の採用曲ではない。二次情報と原典・実再生の再確認後に採否決定する。

## 01-C追加素材（2026-12-16）
- 5色試作PNG：元 `samples/puyo-grey.png` Blob 2ecc6e96c1a609377a957c89018b040fe36f109b、Kenney CC0 Puzzle Pack 2。元パレットの平均灰値÷最大灰値を指定RGBへ乗算しPLTEを更新、CRC再計算。IDAT・tRNS不変。元図形・輪郭不変。試作色・派生SHAはASSET_MANIFEST。source原本と派生を区別。
- 追加OGG SE21件：hipdiscovery/Free-Sound-Effects 固定693e717dfe5cb752810c3412391b26a18a2c817e の audio/kenney-interface/ にある同名ファイル。公式 https://kenney.nl/assets/interface-sounds CC0。ミラー https://github.com/hipdiscovery/Free-Sound-Effects/blob/693e717dfe5cb752810c3412391b26a18a2c817e/docs/SOURCES.md およびcatalog.jsonの出典・元ZIPの同梱ライセンス確認記録に基づく。保存・再取得・CRC28件のうちSE21件すべて原Blob一致。
- 追加OGG BGM2件：qubodup公式投稿 https://opengameart.org/content/two-simple-game-music-loops （CC0、作者本人がメニュー・レベルループと説明、credit任意）。ミラー固定1028a3b739ef54efdcbe5a2ef0ad1714fe569c47 の public/assets/audio/open/music/menu-loop.ogg → bgm-qubodup-menu.ogg、battle-loop.ogg → bgm-qubodup-play.ogg。元名 menumusicloop-tiggo.ogg/levelmusicloop-tigrun.ogg、ミラーLICENSES.mdに名称変更のみ・再圧縮なしと記載。Git Blob一致、OggページCRC・境界一致。作者原配布URLからの直接バイト比較・実聴取は未実施。標準2曲として採用、作者クレジット表示。
- 全ファイル48件はASSET_MANIFEST.jsonのsourceAuditに保存SHA・サイズ・検査区別を収録。新規バイナリ28件と旧20件の構造検査結果を統合。02用の標準候補・制作仕様を確保。旧MP3は不採用（研究保持）。
