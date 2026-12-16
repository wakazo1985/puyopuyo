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
