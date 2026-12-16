# 01-B 技術採用判断の記録（初期段階）

**最終採用：未決定**。既存コードを無断複製しない。2026-12-16。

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
- 入力/タッチ/ゲームパッドと設定UIの実装容易性
- 依存・バンドル・GitHub Pages配信・性能・ライセンスの影響

**採用確定は上記比較の実結果が出た後。**
## 2026-12-16 有料Pro拡張の採否
- [Phaser 4](https://phaser.io/download/license) は公式ライセンスMITの **オープンソース2Dエンジン**であり、無料利用候補として比較を継続。
- [Phaser AE](https://phaser.io/news/2026/07/no-you-didn-t-miss-a-3d-update) はPhaser 4とは別の **非オープンソース・別APIのエンジン**。
- Phaser AEの[「Falling-piece puzzles / Faller」拡張](https://phaser.io/packs/faller)は、ぷよ通型のパズルルール・連鎖・回転・正解判定等を網羅するが、公式に「**Pro pack／使用にはPhaser Proへのアップグレードが必要**」と明記（リリース2026-10-14、更新2026-10-20）。
- **判断：Phaser AE/Fallerを採用しない。** 理由：ユーザーの追加費用・契約変更禁止に抵触し、無料のPhaser 4に同等機能が同梱されているわけでもない。**通常のPhaser 4の採否は未確定のまま**。
