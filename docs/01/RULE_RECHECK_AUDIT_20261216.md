# 01-A 再検査判定（2026-12-16）

旧判定は撤回済み。ROADMAP_01.mdの元の判定「基本ゲームの全状態と境界条件・採用ルールが曖昧でなく、モードの採否と理由を確定している」を適用。今回の合格対象は設計仕様の確定であり、製品の動作合格ではない。

| 元の調査対象 | 仕様・決定と照合した証拠 | 判定 |
|---|---|---|
| 盤面・色・出現・敗北 | 6×12＋隠し1段、5色の理由、固定座標、隠し段からの下降・消去後敗北回避・他列満杯9盤面。色頻度標本100万出力 | 設計確定 |
| 組ぷよと操作 | 回転候補セルの障害物1830条件、入力サンプル1000盤面109824tick、累計接地・回転・ロック境界、落下進捗147456組合せ、同時入力・持ち越し検査 | 設計確定 |
| 連結・消去・連鎖・全消し | 隠し段を除外、同時消去、初期/消去後重力、最大19段、9盤面と状態イベント、二重加点・破棄のみ全消し禁止 | 設計確定 |
| 点数・記録 | 固定MITデータ通標準係数19/19、既存期待7/7、状態イベントで得点・全消し・ハイスコア更新、記録保存失敗時の仕様。永続化技術は01-D/E | 設計確定 |
| 難易度・時間・再開 | 作品差を明記し固定36/3tick、30tick接地、初回＋再接地8、描画周波数4種、250/251ms、入力周期、ポーズ・リトライ | 設計確定 |
| モード | MODE_SCOPEの一人用採用、他6モード不採用の理由と再評価。固定色数・固定速度・独自得点を明記 | 設計確定 |
| 対戦 | 不採用により妨害・相殺・通信は実装範囲外。ユーザー指定の必須機能は維持 | 対象外決定 |
| 乱数・アニメーション中の入力・タイマー | 既存再現ベクトル、100万出力標本、状態契約8件・入力境界4件、得点/乱数のイベント順と停止条件 | 設計確定 |

### 参照検査の再取得結果
{
  "gravity": {
    "cases": 8,
    "passed": 8,
    "combinations": 147456,
    "failed": 0
  },
  "score": {
    "coefficientMatch": true,
    "cases": 7,
    "passed": 7
  },
  "rotation": {
    "tested": 1830,
    "failed": 0,
    "first": null
  },
  "settlement": {
    "cases": 9,
    "passed": 9
  },
  "combined": {
    "boards": 1000,
    "ticks": 109824,
    "failures": 0,
    "individualPass": 3,
    "maxTicks": 218
  },
  "timing": {
    "frame": 6,
    "key": 2,
    "pauseModel": 4
  },
  "lifecycle": {
    "states": 8,
    "keys": 4
  },
  "rng": {
    "seed": 1,
    "outputs": 1000000,
    "colorCounts": [
      199838,
      199714,
      200539,
      199856,
      200053
    ],
    "samePairs": 100228,
    "pairs": 500000,
    "expectedEqualColorCountOverFullPeriod": 858993459,
    "scope": "sample frequency only, not randomness certification"
  }
}

### 限界・適用範囲
- 上記は計算・抽象状態・局所幾何・サンプル操作の検査。局所障害物1830条件は全ゲーム状態の網羅ではない。操作列は固定シード標本であり全組合せの時間的性質の証明ではない。ライフサイクルは既定の段階データを使う。単純なポーズモデルを実機停止試験としない。
- 固定5色・固定速度・全消し別加点0・通標準得点・演出時間は本作の初期設計判断。ユーザーが数値を明示したものではない。原作完全再現や遊びやすさの実証ではない。02で実際の操作・見やすさ・音同期・入力・保存・回帰を検査する。
- 旧落下停止仕様は実修正済み。従来の合格撤回理由に対して、比較資料・具体仕様・検査データを反映した。01-Aの元の仕様収集判定に限り完了と判断する。01-Bは再収集・検査未完。01-C以降への移行は禁止。

### 再取得したGit Blob SHA
- docs/01/RULE_SPEC.md: 3cbf150cd28ada200c9f685d9cdd9102c3c3e2cc
- docs/01/MODE_SCOPE.md: 278db4993f4f4088fbb10d4096e9683e16b8e65d
- docs/01/TEST_CASES.md: 98279cbb4c8f37efdd9962da1c238cd996d7257a
- docs/01/DECISIONS.md: 4052e4c0776287a6ef2f574d37aa2bf99f80d4ee
- docs/01/test_data/gravity-clock-recheck-20261216.json: cd51c8ae2f733acc30a341fc7b2c32ffec95db5a
- docs/01/test_data/scoring-variant-comparison-20261216.json: b26f3364e798f342bd75d3085ac8d939cac7a404
- docs/01/test_data/geometry-settlement-recheck-20261216.json: e1a640a351fd3eafa49d4ca88e0bbf776aee012b
- docs/01/test_data/combined-input-recheck-20261216.json: 88e6d50a06bc6d11d0f538cbbdbf26f509d76944
- docs/01/test_data/timing-input-rng-recheck-20261216.json: f6b9b6e40aa4bb17f318ca93175144138906d9bc
- docs/01/test_data/lifecycle-event-recheck-20261216.json: e948d1e5bbfefad8804c0ee7112f084d406274ee

## 追加監査：完了判定保留（2026-12-16）
ユーザーの指摘を受け01-Aを継続する。最大連鎖の正解盤面7件・133段階と同tick優先順位2304条件/個別8件を追加検証した。一方、初手・配色補正、速度/難易度と記録、演出、ポーズからの再挑戦/中断、数値境界、通常プレイからの高連鎖到達経路は検討・検査が残る。旧判定の参照計算は保持するが完了扱いしない。01-B以降は保留。


## 追加作業結果｜6残件の調査・仕様反映（2026-12-16）
旧完了判定は再使用しない。今回の結果は01-A参照検査と設計反映であり製品実行ではない。

| 前回残件 | 新規実行・設計反映 | 判定 |
|---|---|---|
| 初手・配色補正 | 公開65536配ぷよ集計と4方式比較。3色集合方式TV距離0.02826（5色独立0.29812、最大3色再抽選0.24299、2～3色制限0.25012）。採用方式65536シード違反0、ガード2/2、消費状態8/8 | 設計反映済み・参照検査合格 |
| 速度/難易度と記録 | 7固定操作列の36/30/18/12/3tick比較7/7,7/7,7/7,1/7,0/7。速度36/3、単一ルール記録維持 | 比較完了・操作性実機未検査 |
| 演出 | 7例408～474tick、公開式参考推定1519～1541tick。独自12/6tick、移動距離と状態停止契約 | 設計反映済み・実機未検査 |
| ポーズ中断/再挑戦 | 状態10/10、シード失敗3/3、乱数状態8/8。途中中断を記録しない、結果1回、再挑戦成功時のみ初期化 | 参照検査合格 |
| 数値境界 | 型14/14、加算7/7、保存値8/8、記録順序4/4。理論上界185500、175盤面の観測最大184560 | 参照検査合格、上界実現未発見 |
| 通常プレイの高連鎖到達 | 指定配ぷよ19連鎖7/7、266組49827tick。採用通常seed=1で20組5872tick、最大7連鎖・総得点14080。独立Grid再現 | 当該経路の参照検査合格、通常seed19連鎖は未実証 |

### 新規証拠11件（再取得時のGit Blob SHA）
- `test_data/high-chain-placement-path-20261216.json`：5cfaa24d356daab36ffc4dcc3279a603c81cfacb
- `test_data/high-chain-placement-alternate-20261216.json`：667b303cfc48bea69993f77afbad5e54c709a8e5
- `test_data/high-chain-placement-replay-20261216.json`：f8df07da599707b3a770e624d4a204b281b4f943
- `test_data/opening-score-boundary-20261216.json`：1e6b69a073a4c42f9899d6fe182e026b461fe2e8
- `test_data/opening-lifecycle-timing-20261216.json`：bb04f4d61173b233a920f79e230bd68d07d2c589
- `test_data/seeded-chain-search-20261216.json`：b673df483dac039fb8e85369763da9ccc7e1c276
- `test_data/seeded-chain-replay-20261216.json`：8fc52ae4758429487da1dd9d3081adaaee15ac2f
- `test_data/maximum-chain-score-board-20261216.json`：77273638b8c3e3cd56825a6ccf70aa5a5418b617
- `test_data/opening-distribution-record-guard-20261216.json`：7754168a6daa7cfd53f788cd1c08bf69977b7945
- `test_data/three-color-opening-seeded-replay-20261216.json`：b94b70e97fd74a37cb738482289e0dcd1ef48949
- `test_data/opening-draw-lifecycle-20261216.json`：6df122c4176ca82eb1c38053c4d4159bcd8afe12

RULE_SPECを統合し、MODE_SCOPE、TEST_CASES、DECISIONS、FEATURE_MATRIXのRULE行、SCORE_RESEARCH、REQUIREMENT_TEST_TRACEの該当行を同期。旧初手4/6出力の期待値は現行5～68/+2に更新。01-A完了判定は保留。参照検査は分割モデルと特定操作列であり、採用生成器から敗北・中断・記録・再挑戦までを一つの参照実行に統合した境界・相互作用の監査は未実施。実機試験は02に属し、01-Aに製品制作を要求しない。後続01-B以降は保留。
