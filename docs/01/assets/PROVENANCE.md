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
