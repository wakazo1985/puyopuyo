# 01-A｜統合参照検査の追加証拠（2026-12-16）

既存ロードマップの判定を維持。前回残件だった状態間の相互作用を同一参照モデルで検査した。
- 64/64個別検査、24/24定義状態遷移、28/28観測状態×操作（許可10・拒否18）、98965 tick呼出し。旧参照モデルのタイトル復帰時のプレイ状態残留、追加検査初回のTITLE盤面未定義例外を修正し再実行。
- 通常seed=1の20組7連鎖14080点から敗北14129点・乱数57出力、結果確定、記録失敗保持、再挑戦、中断、再結果まで連続実行。指定配ぷよの19連鎖7例も再現。
- 185500点の78個消去イベント算術正解を保存。追加1183配置探索では実現盤面未発見。通常seed19連鎖も未確認。両者は追加研究であり元のルール・モード・境界仕様決定条件とは区別する。実現を証明したとは報告しない。
- 仕様・テスト期待値・7モード採否・元判定・保存済み統合検査を再取得照合7/7一致。全可能盤面の証明・製品実行・実保存・描画・音声・人間の操作性の合格ではない。
- 01-Aの全要求と参照証拠の最終判定は進捗台帳に従う。後続着手はしない。

参照したGit Blob SHA:
- ROADMAP_01.md: a4710fa9ee55e36f3c904260f3192f623fb55e9d
- docs/01/RULE_SPEC.md: b71c813a1d8a18c784789fc78bdf2d7828c703c1
- docs/01/MODE_SCOPE.md: 38f241346797dacae2bc892efce8be5e37eb92d1
- docs/01/TEST_CASES.md: 54ab94ccccf82a878a1ad3d31d5f8f75746ee29a
- docs/01/test_data/integrated-rule-audit-final-20261216.json: 923612d7c2b78eded4bac99209eb867fab0748cf
- docs/01/test_data/maximum-score-event-vector-20261216.json: 15d2e2a16b98e0eafe5d9b168625040abbd517da
- docs/01/test_data/maximum-score-insertion-search-20261216.json: 8c634167d8314d7617f1769ffbc9f80e95ee44c7

## 以前の実行証拠と今回の統合結果の照合
- 盤面・敗北・回転：一致
- 落下・複合操作：一致
- 消去・連鎖：一致
- 得点・記録：一致
- 乱数・再現性：一致
- 速度・再挑戦・中断：一致

再取得した証拠SHA:
- test_data/gravity-clock-recheck-20261216.json: cd51c8ae2f733acc30a341fc7b2c32ffec95db5a
- test_data/geometry-settlement-recheck-20261216.json: e1a640a351fd3eafa49d4ca88e0bbf776aee012b
- test_data/scoring-variant-comparison-20261216.json: b26f3364e798f342bd75d3085ac8d939cac7a404
- test_data/three-color-opening-seeded-replay-20261216.json: b94b70e97fd74a37cb738482289e0dcd1ef48949
- test_data/high-chain-placement-replay-20261216.json: f8df07da599707b3a770e624d4a204b281b4f943
- test_data/opening-lifecycle-timing-20261216.json: bb04f4d61173b233a920f79e230bd68d07d2c589
- test_data/opening-distribution-record-guard-20261216.json: 7754168a6daa7cfd53f788cd1c08bf69977b7945
- test_data/opening-draw-lifecycle-20261216.json: 6df122c4176ca82eb1c38053c4d4159bcd8afe12
- test_data/simultaneous-action-reference-20261216.json: 37acf28983cf3cd5740d0814a7a8bbdbee3bee61
- test_data/opening-score-boundary-20261216.json: 1e6b69a073a4c42f9899d6fe182e026b461fe2e8

## 原判定への対応
盤面・組ぷよ・連結消去・得点・難易度/時間/再挑戦・7モード・対戦不採用・乱数/演出/入力の8調査対象について、RULE_SPECとMODE_SCOPEに設計条件と採否理由を記載し、対応する参照実行を確認。必須成果と原判定を維持した。今回の統合・再取得照合7項目と既存実行証拠6項目は13/13一致。01-Aの仕様収集判定は合格。製品実行の合格ではない。01-Bは旧判定撤回済みのため再収集・実物検査を要する。01-C以降は保留。通常seedでの19連鎖および185500点を出す実盤面の探索は未実証であり、独立の追加研究として区別する。ユーザーの指定にない新たな完了条件を設定しない。

## 追加監査による判定保留（2026-12-16）
旧64件にない入力時間境界で保持ポーズの2欠陥、固定後の観測誤り1件を検出。修正・再検査155/155、短押下統合166/166、イベント割当て13/13と1000/1000。個別イベント処理と統合参照実行の接続監査が未達のため、以前の合格は保留。原合格条件を変更しない。証拠はRULE_SPEC第12節記載の4ファイル。後続着手不可。

## 時刻付き入力・停止復帰の接続監査（2026-12-16）
前回の未実施項目を実行。タイトル経由の再開始で保持ポーズを新規と誤認する参照欠陥1件を検出・修正（219/220→220/220）。途中停止・遅着・境界・時計逆行を追加266/266。合成操作列と敗北までの回帰371/371、24定義済み遷移維持。8経路×5周期40/40、停止込み40/40、20シード×5周期100/100、敗北まで5/5。停止合計160回。証拠：test_data/integrated-clock-regression-20261216.json（blob 72295b4f79486516ddb6f70f5f819b846e650adc、commit e2404a5ed13fac0a8835933a300882b2631e4e7c）。前回の残件である参照モデルの接続を実施済み。実端末・製品・実保存・全可能状態網羅は未検証。停止の比較は共通確定tick境界、入力は合成時刻、任意の実時間停止・遅着を含む実機決定性を証明しない。原判定の変更なし。最終判定はSTATUSに従う。

## 原判定と再取得照合
- 原判定維持：一致
- 必須仕様書・モード：一致
- 新規時計・停止仕様反映：一致
- 統合回帰：一致
- 停止比較：一致
- 通常・ランダム・敗北：一致
- 旧証拠と新監査記録：一致
- 後続検査の境界：一致

今回の残件であった時刻付き入力・停止復帰の接続監査を完了し、原判定と8/8照合一致。01-Aの設計仕様収集・参照検査に限り合格。製品合格・全状態の網羅証明・人間の操作感を意味しない。判定対象の追加・緩和なし。01-B以降は未実行。

## 外部資料の再調査に伴う完了判定保留（2026-12-16）
従来の参照検査は既存仕様を中心に実行したため、作品間の相違点を取りこぼしていた。公式マニュアル・研究・実装者解説の再調査により上端の軸制限、落下加点の悪用、接地/ちぎりキャンセル、配ぷよ長期補正、助け機能と公開盤面の追加項目を発見。前二者の参照欠陥を再現し修正。既存371件を含む374/374、上端操作3件で侵入拒否と子破棄を確認、5配色方式4096シード比較、新規公開19連鎖7/7、追加最高得点探索1014条件未発見。採否未確定の長期配色・助け機能を残すため01-Aの完了判定は保留。製品実機試験なし。原判定を変更しない。
再取得照合6/6。新規証拠のGit Blob SHA：
- test_data/upper-row-drop-bonus-research-20261216.json: 8cd3afe35343b102e3a654da1a785fe8734ef5ac
- test_data/upper-row-timed-action-oracle-20261216.json: 16d33c1f5ff1c3c8d74e125e83cbf507538dc9cc
- test_data/long-run-color-balance-comparison-20261216.json: 04e9ef559688712f51705d190e9304b65370f2c7
- test_data/public-contest-chain-oracles-20261216.json: a27bc1e34891bd5d6bf5ec4d49cb3f2a18759f78
- test_data/contest-maximum-score-search-20261216.json: 5d2595e8f1a41b5206d142276af786afb76b92cb
