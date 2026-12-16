# 01-D 操作確定仕様（2026-12-16）

01-A RULE_SPECの論理入力・固定60tick・物理入力制御と01-Cの画面表示を変更しない。PCとスマホを必須、ゲームパッドは初期不採用（後述）。

| ゲーム操作 | 初期物理キー KeyboardEvent.code | タッチ | 論理入力 |
|---|---|---|---|
| 左 | ArrowLeft | ← | 保持/新規 |
| 右 | ArrowRight | → | 保持/新規 |
| 右回転 | KeyX | 右回転 | 新規のみ |
| 左回転 | KeyZ | 左回転 | 新規のみ |
| ソフト落下 | ArrowDown | ↓ | 保持/新規 |
| ポーズ | Escape | 停止 | 新規のみ |

| メニュー操作 | 初期コード | 挙動 |
|---|---|---|
| 前の項目 | ArrowUp | 現画面の有効コントロールに焦点 |
| 次の項目 | ArrowDown | 同上 |
| 決定 | Enter | 焦点対象を一度だけ実行 |
| 戻る | Escape | 取消/戻る。ネイティブダイアログ取消はEscでも維持 |

Tab/Shift+TabとネイティブボタンのEnter/Spaceを維持。ゲーム入力領域は明示焦点、テキスト入力、スライダー、ファイル選択、ダイアログ内ではゲーム側preventDefaultしない。処理済みの割当てだけスクロール等の既定動作を抑制。ゲームキーとメニューキーの同コードは状態が異なるため許容、同一コンテキスト内は一意。メニュー決定とネイティブclickを二重発火しない。

## リマップ
全10アクションを個別変更。キー捕捉中は他の操作を無効化、表示名は実際のevent.keyの読みやすい文字＋物理code、JIS/QWERTY等の物理位置と表示ラベル差を説明。codeを保存。許可：KeyA～Z、Digit0～9、Arrow各方向、Space、Enter、Numpad0～9、Escape（pause/backのみ）。修飾キー同時、IME変換中、OS/ブラウザ予約、Tab、Fキー、Unidentified、反復イベントは拒否。Escape単独の捕捉はpause/backに限定、捕捉取消ボタンは常時表示。修飾のない対応コードだけ受付。重複は拒否し対象アクションを表示、旧割当て維持。保存成功で適用、操作説明・ボタンのラベル同期。個別キー変更、キー全復元の確認、リセット失敗時旧設定維持。初期案X/ArrowUpの二重候補はXへ統一、追加の別名キーなし（10個の明確な設定枠）。

## 押し続け・入力境界
- RULE_SPECの順序：ポーズ→左右→回転→下降→接地固定。左右同時相殺、残方向の新規入力。CW/CCW同時相殺、待機解除。DAS tick 0,10,13,16…（初回遅延10tick=約166.7ms、反復3tick=50ms）。OS repeatは論理新規入力として使わない。回転は新規押下1回、クイックターン1～15tick。ハードドロップなし、ソフトは3tick/マス相当、固定30tick/再接地8を維持。
- キーコード/各pointerIdを独立保持し、同じ論理操作への複数ソースは集合で管理（最初の押下を新規、最後の解放で解除）。同一tickの短押下・解放を失わず時刻順にRULE_SPECのイベント列へ渡す。キーとタッチ同時でも1論理操作1tick1要求。押下が画面変更やREADY/ERASE/GRAVITYにまたがったら解放まで無効。メニューキー持越しで開始/再挑戦直後にポーズしない。
- blur/visibilitychangeでは保持・未処理要求を破棄、ポーズ。復帰後の反復は無視し新規非反復から。ゲーム内ポーズは物理保持が解放されるまで再入力無効。フォーカス時に自動再開なし。時刻割当て、固定時計、入力バッファはRULE_SPEC第12/13節を正本。
- pointerdownで当該ボタンを捕捉し、pointerup/pointercancel/lostpointercaptureでそのIDを解放。タッチボタン領域だけtouch-action:none、ページ全体には設定しない。画面外へドラッグしても元ボタンの捕捉はup/cancelまで維持、スワイプ操作/隣ボタン自動入力なし。スクロールやピンチを設定画面で妨げない。長押し処理は論理tick共通。回転やポーズのタッチとclickの二重処理を防ぐ（キーボード/支援技術のclickは独立経路）。画面回転、リサイズで捕捉解放、プレイ停止。
- タッチパッドは3列2行「← ↓ →／左回転 停止 右回転」、48×48 CSS px以上、8px間隔、最大幅280px。縦は盤面下、横の低い画面では横並び。中央・左寄せ・右寄せ設定で片手到達範囲を調節し、キーとタッチを同時使用可。初期は自動表示（タッチ可能端末）／常時表示選択、タッチのみ端末で非表示にしない。実端末の片手操作可能性は検査前。OSのキーボードショートカットや画面拡大を無効化しない。

## 採否と検査
Gamepad APIは標準マッピング以外の機種差、軸deadzone、複数デバイス・切断復帰、ブラウザ権限等の独立試験が必要。必須PC/スマホを優先しゲームパッド初期不採用、UI/ポーリングなし。ゲームパッド対応を謳わない。TC-G01は非採用確認。根拠 https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API/Using_the_Gamepad_API 。リマップ・入力は https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/code 、https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/repeat 、https://developer.mozilla.org/en-US/docs/Web/API/Element/setPointerCapture 、https://developer.mozilla.org/en-US/docs/Web/API/Element/pointercancel_event 、https://gameaccessibilityguidelines.com/allow-controls-to-be-remapped-reconfigured/ 、https://igda-gasig.org/get-involved/sig-initiatives/resources-for-game-developers/sig-guidelines/on-mobility-disabilities/ 。
参照検査：初期割当て、重複・予約・コンテキスト別・欠落・余分な操作等9/9。[証拠](test_data/ui-control-storage-design-20261216.json)。実端末TC-C01～C05、TC-R10/R14、TC-G01、TC-P04は02-C/H/I/J/Lで実施。


---

## 旧調査履歴（上記確定仕様を優先）

# 01-D 操作仕様・検証条件（初期案）

**未確定：** 使用キーの割当ては操作性を検証した後に決定。ゲームパッドは要採否。

| 操作 | PCキーボード初期案 | タッチ初期案 | ゲームパッド |
|---|---|---|---|
| 左右移動 | ArrowLeft / ArrowRight | 左右ボタン | 採否待ち |
| 右回転 | X / ArrowUp | 右回転ボタン | 採否待ち |
| 左回転 | Z | 左回転ボタン | 採否待ち |
| 高速落下 | ArrowDown | 下ボタン長押し | 採否待ち |
| ハードドロップ | 未採否（ルール比較要） | 未採否 | 未採否 |
| ポーズ | Escape | ポーズボタン | 未採否 |
| 決定／戻る | Enter / Escape | ボタン操作 | 未採否 |
| リトライ | 結果/ポーズから操作 | 同左 | 未採否 |

## キー設定の必須UI
1. アクション選択→新キー入力→重複・ブラウザ予約キー検査。
2. 重複した場合は安全に拒否か入替を選べる方式を01で決定。
3. キー設定を保存→タイトル/遊び方へ反映→再起動復元。
4. デフォルト復元は全設定初期化と別に操作可能にする。

## 押し続けと異常系
- DAS/ARR相当の押し続け開始遅延・連続移動速度は実験で数値化。
- 左右同時、回転+落下、ポーズ中キー、文字入力中キー、フォーカス喪失、メニューを閉じた直後の押しっぱなしを個別検証。
- タッチの押しっぱなし、スワイプ採否、ボタン面積、画面回転、スクロール干渉を検証。
- ゲームパッド採用時は `navigator.getGamepads()` と接続/切断イベントを調査。出典 https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API/Using_the_Gamepad_API

## 完了条件
仕様上の全アクション、初期キー、リマップ、タッチレイアウト、同時入力の優先順位、実機テストを決め、テストケースと02の作業へ対応付けること。