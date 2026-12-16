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