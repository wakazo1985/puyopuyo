# 01-B 最終採用判定（2026-12-16）

## 取得・検査の根拠

- 今回追加取得：puyoai移動・回転の原本4件、sergissの入力・描画等の原本4件。8/8元Blob・保存内容一致。既存puyoaiテスト・frame.h・MIT LICENSEを再取得確認。選定した上流版を[依存・権利一覧](TECH_DEPENDENCIES.md)に固定。
- [追加実行証拠](test_data/tech-library-contract-probe-20261216.json)：Howler全上流ソースの非再生契約7/7、idb-keyvalの型除去した3関数・模擬トランザクション4/4、実Chromiumの画像描画・OfflineAudio・File・pointercancel 4/4。実IndexedDB openはabout:blankでSecurityError、file遷移はERR_BLOCKED_BY_ADMINISTRATOR。実DB保存成功件数0。回避なし。PuyoW連結検出1万回・72万セル訪問一致、1335msの隔離V8測定。
- 既存[連結・重力・得点](test_data/combined-upstream-tech-probe-20261216.json) 18/18・得点係数32/32と[回転適合検査](test_data/puyow-rotation-compatibility-20261216.json) 3/6を再取得。これらは今回新規実行ではない。PuyoW回転の無変更移植は不採用。puyoai回転・接地原本はソースと16テスト定義を調べ、床補正・軸制限・待機構造の移植元とする。C++原本は実行していない。入力優先順、16tick自然落下、20tickクイックターン、8回接地、ソフト即固定等の仕様差を記録。02では01-A確定ルールを維持して適合させる。
- Howler・idb-keyvalを採用。実音源再生・実DB永続化は未検査、上流模擬試験とブラウザ標準API基礎検査を区別する。固定版、利用範囲、非採用部品、権利、更新状況、既知の制約を明記。採用版の実装に必要な原本は保存済み。

## ロードマップの既存01-B条件との照合

| 既存調査・判定対象 | 根拠 | 判定 |
|---|---|---|
| 複数のブラウザ実装・実コード・テスト | CODE_AND_TECH_RESEARCH、TECH_RESELECTION、原本保存、既存18盤面と回転検査 | 調査済み |
| JS/Canvasとエンジン比較 | Phaser等不採用、sergiss描画・PuyoW連結・PuyoSim重力得点を選定、実Canvas試験 | 採用方式確定 |
| 音声技術比較 | Web Audio/HTMLAudioElement/Howler比較、Howler 7契約試験 | 採用方式確定 |
| 差し替え・プレビュー・保存・輸出入・入力技術 | File/Blob/Canvas/JSON/Pointer API、idb-keyval 4模擬試験、Gamepad API公式資料 | 使用技術確定。機能の細部・採否は01-C/D/Eの既存対象 |
| 依存・ビルド・配信・性能・更新・権利・試験 | TECH_DEPENDENCIES、固定版・ライセンス・環境版・測定値・制約 | 調査と方式確定 |
| 素材権利を分離 | 上流素材をすべて採用外にし、01-C独立確認へ | 調査方針確定 |

ロードマップの01-B合格条件は「採用方式とコードの取得位置・バージョンが確定」。採用表の必須列はCODE_AND_TECH_RESEARCHとTECH_RESELECTIONとTECH_DEPENDENCIESで満たす。これまでの暫定案・再選定記録は履歴として残す。製品への移植・実DB・実機音声の合格を宣言せず、元の01-C/D/E・02の試験条件を維持する。01-Bの設計選定判定を合格とし、工程01ゲート2/16。02/03未着手。次は01-Cのみ。
