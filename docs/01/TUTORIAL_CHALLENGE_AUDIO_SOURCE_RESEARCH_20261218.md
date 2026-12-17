# 01-B｜練習・日替わり・実績・音声の公開実コード補充（2026-12-18 JST）

目的：承認済みの残存機能を02で差分制作するため、原本・権利・直接依存・テスト資料を固定する。既存のClock、Session、generator、FLOW、AudioManager、schemaを維持する。ゲーム製品本体、既存検査の変更なし。オンライン・大会・ローカル2人・お気に入り等の対象外機能は取得・採用しない。

## 固定原本・比較
- [nilbuild/driver.js](https://github.com/nilbuild/driver.js/tree/7c442ae7e2722585de297ffe97b6e3e99e951b45)：60原本、MIT。
- [johnmorrisdotca/tane](https://github.com/johnmorrisdotca/tane/tree/4916f3b5333d8d65e2af2e52ee94e05cd06092c1)：12原本、MIT。
- [jwadhams/json-logic-js](https://github.com/jwadhams/json-logic-js/tree/c5c73601c90b11e98f6846609bac4dec203d1c18)：5原本、MIT。
- [web-platform-tests/wpt](https://github.com/web-platform-tests/wpt/tree/22ab5a1c4d0ae93c95b10c251a0192f6c8930cc8)：10原本、BSD-3-Clause。
- [json-logic/compat-tables](https://github.com/json-logic/compat-tables/tree/f8fffc3e7e4d1d40c73667a67cda342cea7d68ae)：11原本、Apache-2.0。
- [原本台帳](third_party/tutorial-challenge-audio-research/MANIFEST.json)：取得98点、追加95点、既存SHA再利用3点、内訳metadata/documentation=26、license=5、source=45、upstream-test-or-support=19。
- driver.js v1.14.0（MIT）：packages/driver/src全体の相対import静的参照先欠落0、packageには実行時dependenciesなし。選択した8テストとutils.ts、ビルド/テスト設定・pnpm lockを保存。action-step、completion、lifecycle、focus、headless実物を確認。DOMイベント＆windowタイマのままでは盤面の合法入力・ポーズと同期できない。既存FLOW/Session eventを優先し、完了ラッチ・世代照合・abortの汎用制御だけ再利用候補。DOM外観・既存製品の画面を転用しない。TS/テスト用vitest/jsdom/tsdown等は開発依存、完全インストール・全上流検査は未実施。
- json-logic-js v2.0.5（MIT）：logic.js は条件・厳密比較・and/or/varの評価原本、実行時dependenciesなし、CommonJS/UMD。tests/tests.js はqunitとHTTPSの外部fixtureに依存。浮動の外部fixture・未知式を製品に取り入れない。固定の実績条件の比較と参考コードに限定。任意のユーザー入力を式として実行しない。Apache-2.0の独立json-logic/compat-tablesの8 fixture群・結果JSONを保存（他実装との互換性の参考）。上流fixtureの欠落は解消していないためjson-logic-jsの無条件採用はしない。既存 Session の結果イベントと固定の状態比較を利用する。
- tane v1.4.0（MIT）：daily.ts のdate/timeZone、dayKey、dailySeed、isDayKeyと、型・隣接原本seeds.ts/random.ts、3テスト、package/lock。実行時dependenciesなし。IntlのUTC既定をそのまま使わずWindowsのローカル日付を明示し、既決定の「日付数値×16＋ルール版」を維持する。既存非ゼロxorshift PRNGを差し替えない。時刻・日付の境界参考としてのみ利用。比較したSchulte日替わり方式はUTC基準なので直接採用せず、ゲーム固有コンテンツを取得物に保存しない。
- WPT（BSD-3-Clause）：audionode-channel-rules.html / channel-mode-interp-basic.html / gain-basic.html / gain.html と audit-util.js、audit.js、mixing-rules.js、共通harnessを固定。同一SHAのlicense/harness3点は既存原本を再利用。mixing-rules.js の stereo→mono 0.5(L+R)等の期待値、offline buffer、channelCountMode、speakers/discreteの差を確認。W3C [Web Audio 1.1 mixing](https://www.w3.org/TR/webaudio-1.1/#ChannelMixing)・[MDN channelInterpretation](https://developer.mozilla.org/en-US/docs/Web/API/AudioNode/channelInterpretation)と比較。製品用GPU/CPU計測やWindows音声実測は未実施。

## 02で使う箇所と採用条件（仕様は変更しない）
| ID | 既存部品＋固定原本 | 適用条件・検査 |
|---|---|---|
| A-F12 | ui/help.mjs・ui/flow.mjs＋driver tour/completion, advance, lifecycle, tests | 14課題で盤面イベントと目標を判定。合法操作でのみ次へ、失敗・やり直し・中断で旧イベント無効、通常戦績への混入禁止。案内は固有UI、キーボード/パッドと両立。 |
| A-F13 | core/clock.mjs・core/session.mjs | 90/180秒を既存論理tick経過、10/20手をLOCK完了数より判定。期限前LOCKの解決を待ちポーズ・中断除外。既存Clock/Sessionを優先し別の実時間ライブラリは不要。 |
| A-F14/16/30 | 既存Session/FLOW、既取得のCPU管理原本、driver completion | 5章、ラウンド管理、同相手2敗後の明示的1段階低下、弱より下げない、次ラウンドのみ。既定OFF。試合中・別相手・リプレイから難度を変えない。章間のみ復元、対象外の対戦中復元禁止。 |
| A-F15/21 | 既存rules/board/pair/random、取得済み合法手検索・replay/validation | 4/5色・18/36/60tickは新モードに限定。78セルと合法手、条件ID別、ヒントで盤面変更しない。問題編集コードは版/入力制限。 |
| A-F22 | tane daily.ts, daily.test.ts、core/random.mjs | Windowsローカル日付とルール版のseed式を固定。時刻・日付注入で深夜、閏日、異なるTZ、日付変更後の別記録、任意seed、uint32非ゼロを検査。 |
| A-F23/29 | 既存storage/schema・store、Session、取得済みreplay/backup、logic.js・compat比較例 | 初消去・初連鎖・初勝利・全員勝利・初能力・初合体・全章クリア等の固定条件。完了済み結果のキーで重複防止、再生は再加算なし、実績表示とキャラ初期利用は独立。 |
| A-F18/27 | 既存audio/manager.mjs, bgm.mjs, howler-2.2.4＋WPT | voiceは既存3音量とは独立、字幕は論理event/sequenceで一度（音声停止/無音でも表示）。モノラルはWebAudioの1ch explicit/speakers、L/Rの平均。HTML5直結フォールバックで同等保証がないため受入条件に明記。保存・再起動・左右/逆相・無音・字幕・残留音検査を02で実施。 |
| A-F31 | 既存settings-save/schema・migration・flow＋driver lifecycle, focus tests | 適用/取消、エラー/切断で旧設定へ安全復帰、再入・古いevent抑制。ディスプレイ/入力は既存Windows条件で検査。 |

## 判定
今回の取得は01-Bの中間資料成果。全92等と数えず、93追跡IDのうち2全体対象外を除く91 ID（旧61＋新30）を次の照合対象として維持する。候補を直接採用した・製品で動作検証した・上流全テストが合格したとは扱わない。driver開発環境・jsonlogic未固定fixture・音声実測は分離し、使用する既存部品と参照原本の適用条件を整理。全採用IDの実コード、権利・直接依存・選定、上流期待値の最終照合未完了で01-B未合格、01-C以降停止。
