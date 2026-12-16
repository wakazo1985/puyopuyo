# 01-D／01-E｜入力API実験記録（2026-12-16）

**現在の工程：01「調べる・集める」（未完了）**  
**作業位置：01-D「画面・操作・ユーザー設定の全調査」** — PCキー同時押し・押下解除、キーリピート、編集欄除外、フォーカス喪失時の入力状態破棄、タッチ操作、Gamepad API表面を単独調査する。  
**作業位置：01-E「検証資料・公開環境・非機能要件を集める」** — これらの操作研究をChromiumで再現し、期待値と実測値をJSON保存する。

## 実行環境と再現

- 実施：2026-12-16 02:03:04 UTC。
- Python Playwright（インストール済み）、Chromium **144.0.7559.96**、Linux headless、viewport 390×844、Playwrightタッチエミュレーション。
- 入力対象は **研究用HTML（run-input-probe.py内）**。実ゲーム本体・操作UI・端末実機ではない。
- HTTP/HTTPSページ遷移が管理者制限で失敗する既存環境のため、Playwrightの `page.set_content` を利用（`about:blank` のopaque origin）。**localStorage、IndexedDB、保存→再読み込みの評価に転用不可**。
- 再現：`python docs/01/test_data/run-input-probe.py --chromium /usr/bin/chromium --output input-probe-results.json`
- ログ：[`test_data/input-probe-results-20261216.json`](test_data/input-probe-results-20261216.json)
- 実行コード：[`test_data/run-input-probe.py`](test_data/run-input-probe.py)
- ソース構文確認：`python -m py_compile` 成功。

## 結果（研究ページ上のみ）

| ケース | 操作・観測 | 結果 |
|---|---|---|
| K01/K02 | ArrowLeft keydown: `code=ArrowLeft`、`preventDefault=true`、keyupで押下集合から解除 | 2/2 PASS |
| K03/K04 | Z→`KeyZ`／X→`KeyX` を回転の研究用アクションに対応付けてイベント受領 | 2/2 PASS |
| K05/K06 | 右＋下を同時に保持し、右だけ解除しても下は残存 | 2/2 PASS |
| K07 | Playwrightで左キーを2度down: 1回目 `repeat=false`、2回目 `true` | PASS（**物理OS自動リピート間隔の測定ではない**） |
| K08 | Escapeのdown/upと研究用pauseアクション捕捉 | PASS |
| K09 | 文字入力欄に`zx`と入力すると研究用ゲームキー記録なし | PASS |
| K10 | **合成**blurで押下集合を破棄 | PASS（実タブ切替の証拠ではない） |
| T01 | Playwrightタッチエミュレーションで`pointerdown(touch)`→`pointerup(touch)`、保持解除 | PASS |
| T02 | **合成**pointercancelで保持解除 | PASS（OSによる自然発火ではない） |
| G01 | `navigator.getGamepads`関数が存在。接続台数0 | PASS（**ゲームパッド実機動作ではない**） |

**合計：13件実施／13件PASS／不合格0件／ページJavaScript例外0件。**

初回試験では **K09がFAIL（12/13）**。研究用イベントロガーが編集欄での`keyup`も記録していたため、`keyup`で内部状態を解除しつつ編集欄からのログ記録のみ除外するよう研究コードを修正。全13件を再実行し13/13 PASS。これは研究用入力記録ロジックの修正であり、ゲーム本体のバグ修正ではない。

## 02への引継ぎ候補（採否未確定）

- キー割当て内部識別子の候補は `KeyboardEvent.code`。配列上の物理位置であるため、入力言語・OSキーボード配列差、利用者のリマップを別試験する。
- キー押下中の状態は`keydown`/`keyup`を区別して保持。編集欄ではゲーム入力を避け、フォーカス喪失・非表示・設定画面移行時の押下状態を破棄することが候補。
- タッチ操作候補はPointer Eventsと`touch-action: none`。発火中に`pointercancel`が来た場合の押下解除を必須検査へ追加する。
- ゲームパッドは「APIあり」だけでは採用判定不可。実機接続、standard mapping、軸、複数台、切断、再接続の試験が別途必要。

## 未合格の範囲（今回の13/13に含まれない）

1. Windows/macOS、Android実機/iOS実機、Firefox/WebKit、端末別フォーカス・タッチ挙動。
2. 物理キーボードのキーリピート遅延／連打速度・意図するDAS/ARR数値、長押し時の動作・優先順位。
3. タッチ長押し、画面回転、実スクロール抑止、誤タップ、Pointer Eventの実端末キャンセル。
4. 物理ゲームパッド接続・操作（採否未決定）。
5. 画像・音源・キー割当てのIndexedDB/localStorageへの**保存・再起動後の復元**（既存ブラウザ制限で未検証）。
6. 02のゲーム操作・画面導線・連鎖/得点のゲーム実機試験（02未着手）。

## 原典と確認事項

- MDN KeyboardEvent.key／repeat：https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/key ・ https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/repeat
- W3C Pointer Events：https://www.w3.org/TR/pointerevents/ （`pointercancel`）
- MDN touch-action：https://developer.mozilla.org/en-US/docs/Web/CSS/touch-action
- MDN Page Visibility：https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API （blurとvisibilitychangeは役割が異なる）
- MDN Gamepad API：https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API/Using_the_Gamepad_API
- Playwright Page／`set_content`：https://playwright.dev/python/docs/api/class-page

**工程判定**：01-D/01-Eの入力API研究の一部が進行。**工程01全体・ゲート16項目は未合格**、02・03未着手。