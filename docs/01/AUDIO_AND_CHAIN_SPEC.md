# 01-C 連鎖SE・BGM確定仕様（2026-12-16）

採用技術：01-BのHowler 2.2.4とブラウザ標準File/Blob/AudioContext。取得素材、論理ID、既存テスト、製品予定ファイルは[ASSET_MANIFEST](assets/ASSET_MANIFEST.json)を正本とする。

## 連鎖音19段階
- RULE_SPECの最大19連鎖に従い chain.1～chain.19 の独立した19枠を固定。標準は1～9=maximize_001～009、10～12=confirmation_002～004、13～14=pluck_001～002、15～19=glass_001/002/003/005/006（すべて異なる保存済みCC0音源、詳細は正本）。音の上昇感・音圧は未試聴のため保証しない。02で聴感・同期・クリッピングを検査し、問題があれば同じ権利条件の素材または同素材の調整で修正。
- 1連鎖のERASE開始（RULE_SPECの段階番号更新時）に1回だけ再生要求。同時消去の群数では増やさない。得点や消去時間は音声の再生成否・長さに依存しない。1～19の全枠を個別に差し替え・試聴・標準復元し、複数枠は明示ID割当てで一括適用できる。
- モード：標準/カスタム/共通消去音/無音。未登録は標準、意図的な共通はse.clear、無音は再生要求を省略。カスタム破損は標準へ安全にフォールバックし警告、標準再生不能は共通、共通も不能なら無音。範囲外n>19は共通＋診断（正常ゲームで発生しない）、0以下・不正型は再生せず診断。
- 次段階開始で前段階の長いSEを停止し新段階を再生。直前のイベントID・セッションIDを保持し重複要求を拒否。遅れたロード完了で古い段階の音を鳴らさない。

## 通常SE・イベント（11枠、すべて差し替え可能）
| ID | トリガー・標準音源 |
|---|---|
| se.land | LOCK完了1回、drop_001 |
| se.clear | chainの共通設定または段階外フォールバックのみ、bong_001。通常chain音との二重再生なし |
| se.allclear | NEXTの全消し確定1回、confirmation_001 |
| se.rotate | 成功回転/クイックターン1回、toggle_004 |
| se.menu.select | 確定・決定1回、click_001 |
| se.menu.cancel | 取消・戻り1回、back_002 |
| se.game.start | READY開始、open_001 |
| se.game.over | GAME_OVER確定1回、error_003 |
| se.game.result | RESULT表示確定1回、select_001 |
| se.warning | 保存/復号/再生等のユーザー警告表示時、question_001 |
| se.pause | ポーズ成立1回、close_001（同じPAUSE継続では鳴らさない） |

移動SEは不採用（高頻度の入力と競合）。ボイス・読み上げ機能は不採用（独立した声素材権利・言語・収録が不要、ユーザーの音声ファイル差し替えはSE枠で可能）。

## 音量・重なり・停止
- Master/BGM/SEは0～100%独立、初期Master80/BGM70/SE80、全体muteは別フラグ。Howler.global volumeをマスターに、各HowlをBGM/SEの係数に従って更新。実音量上限はBGM 0.35×BGM設定、各SE 0.15×SE設定、さらにMasterを乗算。復号時に絶対サンプルピーク>1の場合はピーク逆数でゲインを減衰。4SE同時＋1BGMの最大理論和0.95（正規化ピーク1以下を前提、実機音圧/クリッピング試験は02）。BGMとSEのカテゴリミュートも設定値0で実現。
- 最大4SE同時、連鎖音1・全消し/ゲームオーバー優先・その他。優先順位 高:ゲームオーバー/全消し/連鎖→中:開始/結果/警告/ポーズ→低:着地/回転/メニュー。上限時は最低優先度の最古音を停止し、より低優先度の新規音は破棄。メニューと回転の連打は同ID最新のみ。試聴はゲーム外の設定で1音、別試聴開始/設定退出で前音停止。BGM試聴中は通常BGMを一時停止、終了で元の位置に復帰。
- PAUSEでゲーム中SE停止（再開して古いSEは再生しない）、ポーズ音のみ許可。ページ非表示・フォーカス喪失は自動ポーズに合わせて音停止/ BGM一時停止、明示再開で復帰。画面遷移・リトライは旧セッションのHowlを停止、残る非同期コールバックを無効化。Object URLは再生停止・unload完了後に解放。

## BGM
| 状態 | 再生枠 |
|---|---|
| TITLE/設定/ヘルプ | bgm.title。設定内の通常遷移で再スタートしない |
| READY/FALLING/ERASE/GRAVITY/NEXT | bgm.play（READY開始時に0秒から開始） |
| PAUSE・非表示 | 現在曲を一時停止、再開時に位置維持 |
| GAME_OVER | play停止、ゲームオーバーSEのみ |
| RESULT | bgm.result、0秒から開始 |
| タイトル復帰/新規プレイ | 前曲停止後、該当枠を0秒から開始 |

標準2曲：qubodupのmenumusicloop-tiggo.ogg（51.613秒）、levelmusicloop-tigrun.ogg（41.290秒）。タイトルと結果は標準ソースを共有するが、3枠の設定・保存キーは独立。BGMループは全曲長、標準のOGG・同じPCMのWAVフォールバックを02で生成検査。作者はシームレスループ素材として配布。実際の継ぎ目は未検証。カスタム曲の無音区間・編集済みループを自動修正しない。フェード/ダッキング/クロスフェードは初期不採用（単一BGM、旧曲停止→新曲開始）。音源失敗時は標準、標準も不可なら無音・警告で進行。SE/BGMのローカルファイルはプレビューを通じて適用。
- ユーザー操作前は無音。信頼されたPCクリック/キー押下で音声context再開/Howler unlock。拒否時は表示と手動再試行を提供し、タイトル/ゲーム進行を止めない。古い再生要求をunlock後にまとめて再生しない。復帰は現在画面BGMのみ。
- HowlerはユーザーBlob URLにformatを明示、Web Audio優先、HTML5 Audioフォールバックもテスト。標準SEはPCM16 WAV、標準BGMはOgg優先＋WAVをローカル同梱。変換と実復号・実音声は02-F/Gで実施。

制作時の固定変換参照版・コマンド・素材選定根拠は[素材制作補強](ASSET_PRODUCTION_REFERENCE_20261216.md)。

## 入力形式と数値境界
- WAV PCM16、MP3 MPEG Layer III、Ogg Vorbis。拡張子だけではなくヘッダーと全体の復号で判定。対応しないブラウザ・非対応コーデック・壊れた音は拒否。音声1～2ch、SEは0秒超～5秒・2MiB以下、BGMは0秒超～180秒・16MiB以下。無音（復号後全チャンネル最大絶対値<=0.0001）は拒否、意図的無音は設定から選択。デコード1件ずつ、BGMを常時全曲PCM展開しない。音声上限は製品設計値でブラウザquota保証ではない。
- 旧SafariのOGG対応差を考慮し標準WAV経路を保持。参照：[MDN Audio codecs](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Audio_codecs)、[Containers](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Formats/Containers)、[decodeAudioData](https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData)、[Autoplay](https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay)、[Howler v2.2.4](https://github.com/goldfire/howler.js/tree/v2.2.4)。
- 保存/復元/個別・一括設定はASSET_REPLACEMENT_SPEC。02-F/G/H/I、TC-A01～A12、TC-S01/S02、TC-P03で検証。実試聴・実ループ・実保存は今回未実施。

--- 

## 旧調査履歴（上記確定仕様を優先）

# 01-C 連鎖SE・BGM調査結果と要件案（未確定）

**必須要求**：1連鎖～高連鎖を個別効果音へ差し替え、タイトル/プレイ/結果等のBGMを個別に差し替え、変更を保存・復元する。

## 音声イベント台帳
| イベント | 分岐条件 | 必須のユーザー機能 | 01で決める事項 |
|---|---|---|---|
| `chain.n` | n回目の連鎖成立 | nごとにSEを指定・再生・試聴・リセット | 個別指定上限、上限超のフォールバック、同時消し |
| `puyo.lock` | 着地・固定 | SE設定 | SE要否、頻度、連鎖時の扱い |
| `puyo.clear` | 連結消去 | SE設定 | 連鎖SEと重複時の優先順位 |
| `board.allClear` | 全消し | SE設定 | 連鎖SEとの重なり・優先順位 |
| `menu.select/cancel` | メニュー操作 | 試聴・変更 | 高速連打時の多重発音 |
| `game.start/over/result/pause` | 状態遷移 | SE設定 | BGM停止・再開との同期 |
| `bgm.title` | タイトル表示 | 曲変更・試聴・ループ・音量 | ブラウザ初回操作時の再生開始 |
| `bgm.play` | プレイ中 | 同上 | 一時停止と連鎖中の動作 |
| `bgm.result` | 結果画面 | 同上 | タイトル復帰時の切替 |

## 連鎖別SEの決定待ち
- 連鎖の論理IDを `chain.1`～`chain.N` として保持する案（Nは調査で決定）。
- 全段階別の割当てと、未割当て時「共通音／最後の音／無音」のいずれかを仕様化。
- ファイル選択→形式/サイズ検査→プレビュー→適用→保存→再起動復元→個別/全体初期化の画面遷移を必要とする。
- 音声形式 MP3、OGG、WAV は**候補**。ブラウザごとに対応コーデックが異なるため実機対応表を確認後に決定。
- BGM/SE/マスターの音量を別に扱い、初回再生はユーザーのクリック・タップ・キー入力を起点とする。
- 異常入力：音声なし、壊れた音声、極端な長時間音声、サイズ超過、ストレージ容量不足、再生不可、権限拒否、連続差し替え、遷移中に再生終了。
- 実行ログにイベントID、再生要求時刻、再生結果（成功／失敗）を記録する検証設計を検討。

## ブラウザ仕様の確認
- MDN https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay ：`play()` と `AudioContext` がユーザー操作前にブロックされ得る。再生拒否の検出と、ユーザー操作による再開が必要。
- MDN https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Best_practices ：ゲーム音声の制御と自動再生ポリシー。
- `lumapuyo` の `src/game.js` / `src/effects.js` は連鎖段階別SEを実装しているが、5連鎖以上は5番へ丸め、ライセンス確認も未了のため流用不可。

## 01-C完成条件
音声素材の権利・取得、サポート形式とサイズ、イベント表、画面とプレビュー、保存方式、個別の高連鎖対応、実機検証ケースまで確定する。**現在は要件整理と根拠確認のみ完了。**