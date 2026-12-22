# 01-D｜画面・操作・ユーザー設定の全調査：最終資料（2026-12-22 JST）

ユーザーが2026-12-18に選択した **B｜紙とインクの絵本庭園（紙の質感、植物、切り絵）** を確定方向とした。Windows 11 x64 .exe。01-Cの素材指示・01-Bの収集/採用コード・01-Aのルール・全採否維持。人間2人対戦・オンライン/LAN・ローカル大会・お気に入り等は対象外、CPU対戦・特殊能力・新規論理合体を維持。旧成果は回帰資料で残す。

## ロードマップとの照合

| 01-D成果 | 検査/結果 | 資料 |
|---|---|---|
| 世界観・全画面背景・7舞台3層・6キャラ・文字色安全域 | B承認、30画面/253矩形、意図した静止背景との重ね合わせ16組以外の重複0、対比15/15 | [画面設計](design-20261218/README.md) |
| 全画面状態・復帰・設定/失敗・選択・再戦 | 193状態/720辺、旧90状態251辺維持、経路29/29、未到達/未知対象/復帰不能0（終了終端除外） | [画面遷移](SCREEN_FLOW.md)・[状態JSON](design-20261218/state-flow.json) |
| 操作・リマップ・ゲームパッド | 旧10＋新6＝16、既定重複0、未割当仕様0、旧カスタム衝突の手動再設定条件 | [入力](CONTROL_SPEC.md) |
| 設定・保存/初期化/復旧・素材差替え | 10記録分類、92素材ID（旧38＋追加54候補）、ID重複0、キー・版・検証・移行・オフライン条件 | [設定保存](SETTINGS_AND_STORAGE_SPEC.md) |
| タイトル/接続演出・個性・能力・合体 | 18イベント、6×10反応、72声ID、14教程目標、トリガー・描画層・入力・軽減・終了・再入場・音同期/無音 | [イベント](design-20261218/events.json) |
| 旧/新採用の対応漏れ | 93追跡ID（89残存、4全体除外）、重複/未割当/参照不明0、除外には非採用検査のみ | [対応表](design-20261218/feature-trace.json) |

[図面・資料静的監査](design-20261218/design-audit.json)、[再実行スクリプト](design-20261218/verify_design.py)、[実出力](design-20261218/static-recheck.json)。

## 参照資料（調査で確認した仕様と適用判断）

- [WCAG 2.2 contrast (minimum)](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)、[non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)：設計色の通常文字4.5:1・非文字境界3:1の採用値。実合成の検査は02。
- [WAI APG modal dialog](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)：焦点移動、初期取消、背景非操作、閉じた時の復帰。
- [MDN Gamepad API](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API)、[GamepadEvent](https://developer.mozilla.org/en-US/docs/Web/API/GamepadEvent)：接続状態とアクション分離、入力を毎tick検査し中立を確認する設計。Windowsでの機器互換性を保証する文書ではない。
- [Xbox Accessibility Guidelines 112](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/112)、[117](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117)：入力/表示・動き軽減に関する研究参考。Windows実測と旧品質基準優先。
- [Electron screen](https://www.electronjs.org/docs/latest/api/screen)：DIPと物理pixelを区別、画面拡大/安全停止の候補条件。
- [Indexed Database API](https://www.w3.org/TR/IndexedDB/)、[MDN IDBTransaction](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction)：永続レコード/transaction成否分離。現行idb-keyvalと旧版移行設計を使う。
- [Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/basic/)：音声以外の表示、色・操作・読みやすさの設計、製品で確認する。

## 判定の範囲

設計データの構造・ID・経路の存在・座標・比較色・入力既定値を静的検査。全機能の動作、ガード実行、生成原画/音源・試聴、物理パッド/XInput、DPI/実合成・Windows再起動/保存・性能は未検査（02）。配置/色/具体初期値/仮称/素材候補は設計判断（B方向のみユーザー承認）。品質しきい値を低下させず、01-Eで正例/負例/境界/回帰と実機条件を定義し、01-F/G再合格前は02/03停止。製品・CI・既存試験・ロードマップ変更なし。
