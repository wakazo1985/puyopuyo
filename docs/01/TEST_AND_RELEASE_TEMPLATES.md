# 01-E 検証証拠・利用説明・公開引継ぎ雛形（2026-12-16）

**現行対象の変更（2026-12-17・ユーザー確認済み）：Windows 11 x64用デスクトップ `.exe`。外部ブラウザ（Safari/WebKit・Chrome/Edge/Firefox）とMacは製品対応・必須検証対象外。既存のゲーム本体と固定素材・保存・操作をElectron同梱Chromiumで利用する。旧PCブラウザ/GitHub Pagesの採用記録・実行証拠は履歴として保持し、現行配布/検査の指示として使用しない。現行仕様は [WINDOWS_DESKTOP_TARGET](../02/WINDOWS_DESKTOP_TARGET.md) を優先。**

**対象範囲の訂正（2026-12-16 ユーザー明示）：PC向けゲームのみ。既存のPCブラウザ方式を維持し、スマートフォン・タブレット・タッチ専用ゲーム操作は非採用・検証対象外。PCキーボード、マウスによるメニュー/設定、PCの表示・アクセシビリティは維持。ゲームパッドはユーザー明示によりPC版の必須機能（キーボード操作も維持）。過去のスマホ関連資料・試験は歴史的証拠として保持し、現行必須条件にしない。**

02/03用の記入欄。未実施を合格扱いしない。全54既存IDの入力と期待結果は test_data/EXECUTION_CASE_CATALOG.json。研究段階の測定と実製品を混同しない。

## 実行証拠（1試験1レコード）
```json
{
  "phase": "02",
  "workId": null,
  "testId": null,
  "commit": null,
  "executedAt": null,
  "environment": {"os": null, "browser": null, "version": null, "device": null, "viewport": null, "dpr": null, "refreshHz": null, "cpu": null, "ramMiB": null, "audioOutput": null, "network": null},
  "kind": null,
  "precondition": null,
  "fixturePaths": [],
  "fixtureSha256": [],
  "operation": null,
  "expected": null,
  "actual": null,
  "metrics": null,
  "result": "NOT_RUN",
  "evidence": {"log": null, "screenshots": [], "trace": null, "har": null},
  "failureCause": null,
  "fixCommit": null,
  "retest": null,
  "regressionIds": []
}
```
kind: unit / reference / simulated-fault / browser-automation / emulation / physical / published-https / scope-audit。result: NOT_RUN / PASS / FAIL / BLOCKED。条件付き不採用の確認はscope-auditで実施。不合格の証拠も消さない。画像・音源のユーザー実ファイルをログやGitHubに含めない。研究fixtureのみ利用。

## スクリーンショット・ログ
evidence/<commit>/<environment>/<testId>/ に実行日時、開始画面、操作中、結果、失敗ダイアログ、復帰画面、viewportを保存。画像・音声・入力タイミングは測定ログも添付する。実端末は機種/ブラウザ版を必須とする。録画/録音では実際の入力・画面・音のタイムコード、計測誤差、試験条件を記録する。パフォーマンスは生サンプル、p95/最大/平均/回数を保存。障害注入で生じた期待されたエラーと予期しないエラーを区別。失敗後の修正、再試験、回帰のリンクを付ける。

## 操作説明（02の製品UIに合わせて確定、03で説明のみで実行）
- 開始：タイトルのゲーム開始。1人用、モード選択なし。4個の上下左右同色連結で消去、連鎖で得点。出現位置閉塞で終了。
- PC初期：左右矢印、X右回転、Z左回転、下矢印ソフト、Esc停止。変更後のキーは画面から生成した説明に反映。ポーズから再開・再挑戦・タイトル戻り。再挑戦は確認後に新規ゲーム。
- 画像：設定→画像→A〜E対象→PNG選択→プレビュー→適用（保存）→一覧。標準へ戻すは対象だけ。
- 連鎖SE：設定→音声→連鎖SE→1〜19対象→WAV/MP3/OGG→試聴→適用（保存）。標準/カスタム/共通/無音。通常SE11、BGM3も各枠から変更。BGMタイトル/結果の初期音は同一だが別設定。
- 一括割当て：対象IDにファイルを明示対応、全件検証、適用。容量・寸法・時間・形式はASSET_REPLACEMENT_SPEC。エラー時は旧設定維持。ブラウザ内に保存、他端末へ同期しない。元ファイルと設定値は手元で控え、ブラウザデータ消去時は再指定。
- 設定：音量3系統、ミュート、キー割当て、色識別、演出軽減、文字倍率、素材/設定/記録の別初期化。実機で手順検査TC-P04。標準の操作説明が保存後のキーと一致すること。
- 初回操作前の無音、音声許可再試行、容量不足・破損・保存不可の警告、戻る導線。追加モード/自動輸出入等は非採用。PCゲームパッド操作と設定・対応機器をマニュアルに記載しTC-G01で検査。

## クレジット・ライセンス
作品仮称：連鎖パズル（正式名称未指定）。セガの公式製品とは無関係。公式ブランド・キャラクター・音声なし。採用部品の名称・版・原典URL・作者・ライセンス・変更点・配布LICENSE・対象ファイルSHA256をTECH_DEPENDENCIESとASSET_MANIFESTから生成し、実際の同梱ファイルに照合する。PuyoSim MIT / PuyoW Apache-2.0 / puyoai MIT / sergiss MIT / Howler MIT / idb-keyval Apache-2.0、Kenney/qubodup CC0。使っていない上流素材を公開物に混ぜない。ライセンスに定める著作権表記・NOTICEを保持。

## 変更履歴
| 版 | 日付 | commit | 変更理由・対象 | 検査ID・結果 | 既知の制約 |
|---|---|---|---|---|---|
| 未発行 | — | — | — | NOT_RUN | — |

## 公開引継ぎチェック
02-MでWindows exeと全同梱ファイル一覧・SHA256、ゲーム内容とランタイム容量、依存/ライセンス、全必須試験ログ、未合格0、起動・配布・旧版復帰手順を提出。03で無料配布先から取得、SHA一致、Windows11実機クリーン起動/全素材/保存/操作/クレジットを検査。配布証拠、版、commitを記録。未完成を公開成功としない。


## 現行PC証拠の追加欄
TC-G01: 実機名/OS/ブラウザ/接続方式/mapping/buttonCount/axisCount/割当て・軸値/入力時刻/許可結果/切断・再選択・中立・再開/旧設定と復元の実測。個人機器IDはログに外部送信しない。保存検査はtransaction結果・revision・epoch・状態不明・焦点復帰。音源変換は実行CLI版/ビルド/入力出力SHA/復号と試聴結果。既存証拠・回帰条件維持。
