# 工程01｜BGM候補と採用条件の比較

更新：2026-12-16。**保存した音源も含め、ゲーム用BGMの最終採用・実際の試聴・ループ動作は未実施。**

| 画面用途（案） | 楽曲候補 | 公開利用条件・原典 | 検査状況 | 採否 |
|---|---|---|---|---|
| タイトル | [Main Menu Music (Loop)](https://opengameart.org/content/main-menu-music-loop) / Pro Sensory | CC0表示、作者希望クレジット Alex McCulloch | MP3原本に対応するGitミラー保存バイトを取得・Git SHA一致。音声検査未実施 | 未確定 |
| プレイ | [Level Theme](https://getassetpack.com/asset/oga-level-theme) / tamesu | 二次情報CC0。元ファイル https://opengameart.org/sites/default/files/level_theme_0.mp3 | MP3を実取得・Git SHA一致。**原典作品ページ本文未取得、権利最終確定は保留** | 未確定 |
| プレイ | [Sci-fi Puzzle In-Game 1](https://opengameart.org/content/sci-fi-puzzle-in-game-1) / MintoDog | 2025-09-19公開、原典CC0、ループ可能との作者説明、MP3・OGGあり | 原典本文確認。実ファイル未取得・未試聴 | 候補 |
| プレイ | [Magic Puzzle In-Game 1](https://opengameart.org/content/magic-puzzle-in-game-1) / MintoDog | 2026-07-22公開、原典CC0、ループ可能との作者説明、MP3・OGGあり | 原典本文確認。実ファイル未取得・未試聴 | 候補 |
| 結果 | [Sci-fi Puzzle Jingle & Result](https://opengameart.org/content/sci-fi-puzzle-jingle-result) / MintoDog | 原典CC0 | 音の種類とZIP内容・実データ未確認 | 候補 |

## 01で完了すべき検査
1. 実ファイルの作者・ライセンス・原典・取得経路・SHAを保存。
2. 音源の長さ、音量、エンコード、再生の可否を実際に確認。
3. 画面ごとBGMを割当て、開始・停止・ループ・フェード・一時停止中の仕様を確定。
4. MP3/OGGの対応差・端末差を確認し、音声が再生できない場合にゲーム自体が動くよう検証条件を決定。
5. ユーザーによる任意ファイルへの差し替え・プレビュー・保存・復元・戻すの要件を実装用仕様へ対応付ける。
6. 収集曲の形式と長さが、静的GitHub Pages配信・キャッシュ・容量・再配布条件に収まるか判定。

**現状結論：** 曲の原典候補は確保し、MP3 2件を実取得したが、音源の正式採用条件は満たしていない。
