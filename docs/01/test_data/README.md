# 工程01｜盤面の独立正解データ

- `TC-R01.json`～`TC-R06.json`：6列×12行、各行は左上原点で長さ6。色A/B、空白は `.`。
- `mode=connectivity-only`：落下前のグループ判定のみ検証（TC-R03は斜め独立検証用で浮いたセルが含まれる）。
- `mode=resolve`：連結検出、同時消去、列ごとの重力、次段階の検査を繰り返す。
- JSONの `expected.chain_steps` は消去順、色別消去数、段ごとの得点候補を明記。
- 得点は `SCORE_RESEARCH.md` の**候補**計算式を使った期待値で、正式なルールを選択する前に最終確定しない。
- **Pythonで消去・重力の6件を独立検査して一致。ゲーム実機・ブラウザ・音声動作の試験はまだ0件。**

## 実行できる独立テスト
リポジトリをクローンしたディレクトリで以下を実行：
```bash
node docs/01/test_data/verify-fixtures.mjs docs/01/test_data
```
- Node built-inの `fs`・`assert` のみ使用し、外部インストールは不要。
- **6/6件PASSを今回実行して確認済み**。これは独立した検証用シミュレーションで、完成ゲームのコード・対戦・回転・音声・描画の動作検証ではない。
- 得点候補は`docs/01/SCORE_RESEARCH.md`参照。全消しボーナスと13段目の挙動は別に最終仕様確定が必要。


## 追加TC-R11（3連鎖）
- `TC-R11.json`：A×5 → B×5 → C×4 の3連鎖、合計14個消去。得点候補100+500+640=1240（全消し別加点なし）。独立Python計算で確認。
- `verify-fixtures.mjs` の対象をTC-R01～R06とTC-R11の**7件**に拡張。実行方法は従来と同じ（Node.jsビルトインのみ）。この追加後のNodeスクリプト実行結果は別途検証ログで記録する。


## 追加検証記録（2026-12-16）
- GitHubの7 JSONを再取得して、別実装のJavaScript独立検証器で消去数・連鎖・仮得点の**7/7一致**を確認。Nodeの`verify-fixtures.mjs`は今回の独立検証とは別であり、拡張版のNode実行はまだ証拠なし。
- 詳細：`docs/01/test_data/VERIFICATION_20261216.md`。この検証はゲームエンジンの試験ではない。

## 工程01-A 追加境界盤面7件（2026-12-16）

**作業位置：01-A｜ルール・モード・ゲーム進行の仕様収集。**
既存のTC-R01～R06、TC-R11は変更せず、研究用境界ケース7件を別に追加。ID `EDGE-01`～`EDGE-07` は**既存の54件の02用テストIDではなく、01の追加正解データID**である。

- 入力と期待値：[`edge-fixtures.json`](edge-fixtures.json)。各ケースの `bottom_up` は下段から上段へ並べた6文字行。残りは空行。出力 `bottom_after` は消去・重力処理後の下段からの行。
- Node.js検証：`node docs/01/test_data/verify-edge-fixtures.mjs docs/01/test_data`。今回のローカル実行は7/7 PASS。
- 別のPython検証：`python docs/01/test_data/verify-edge-independent.py`（GitHubにも再現コードを保存）。今回7/7で独立検算したのは、同一方式のローカル版 `verify_independent.py`。GitHub登録版のPythonファイル実行は別途必要。
- 検査・境界条件・変異テストの記録：[`EDGE_VERIFICATION_20261216.md`](EDGE_VERIFICATION_20261216.md)。

**注意**：得点は `SCORE_RESEARCH.md` の**候補式**。実装本体の合否、色数や隠し段の正式ルール確定、02ゲート合格ではない。
