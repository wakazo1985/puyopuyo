# 工程01｜7つの正解盤面JSONの独立再検査（2026-12-16）

## 実施条件
- 取得元：`wakazo1985/puyopuyo` main（TC-R01～TC-R06、TC-R11）。
- 実行：GitHubのJSONを7件再取得した上で、独立に作成したJavaScriptの4方向連結探索・同時消去・重力・仮得点計算をV8上で実行。
- 計算結果の`chain_steps`、`total_removed`、`remaining`、`tsu_style_score_candidate`とJSON内expectedを比較。
- **これはテスト用正解データの独立検算。** GitHubの`verify-fixtures.mjs`のNode実行や、完成ゲームの機能検証ではない。

| ケース | 期待/実測の消去 | 得点候補 | 結果 |
|---|---|---:|---|
| TC-R01 | 消去0／盤面残3 | 0 | PASS |
| TC-R02 | A4／残0 | 40 | PASS |
| TC-R03 | 斜め接続なし／残4 | 0 | PASS |
| TC-R04 | A4+B4同時／残0 | 240 | PASS |
| TC-R05 | A5→B4・2連鎖／残0 | 420 | PASS |
| TC-R06 | A4・全消し／残0 | 40（全消し別加点なし） | PASS |
| TC-R11 | A5→B5→C4・3連鎖／残0 | 1240（全消し別加点なし） | PASS |

**合計：7件中7件一致。** 追加の境界ケース、スコア版差、回転・窒息・音声は別テストが必要。
