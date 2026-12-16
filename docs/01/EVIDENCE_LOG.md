# 工程01 実行証拠・確認ログ

日時：2026-12-16（日本時間）。作業範囲：GitHub `wakazo1985/puyopuyo` の01調査。**02のゲーム制作・実機テスト・公開操作は行っていない。**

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
