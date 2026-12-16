# 01-A｜ルール・モード・ゲーム進行の仕様（2026-12-16統合版）

対象：01-A。以下を現在の設計値・参照検査の正本とする。原作の完全再現ではなく、既存のユーザー要件を満たす独自の一人用ゲーム。02製品実装・実機合格ではない。旧候補・出典・検算の履歴は [統合前のGit版](https://github.com/wakazo1985/puyopuyo/blob/6d78836f5c4c04412d4802ff50a6800c1f0494bd/docs/01/RULE_SPEC.md) と RULE_RECHECK_AUDIT_20261216.md および test_data に保存。矛盾する旧数値は本書に従う。

## 1. 盤面・組ぷよ・出現・敗北
- 表示6列×12段（x=0..5、y=0..11、下向き正）、保存用隠し段y=-1を含む78セル。y=-2は子ぷよだけの一時領域。固定時y=-2の子ぷよは破棄し、その破棄による得点なし。軸のy=-2は禁止。盤外セルを保存しない。
- 通常色A～Eの5色、軸＋子の2個1組。軸(2,0)、子(2,-1)、上向きで出現。NEXTは1組。色と画像IDは分離し差し替えでルールを変えない。
- 有効姿勢：両セルがx=0..5、軸y=-1..11、子y=-2..11、固定セルと非重複。隠し段は重力の対象だがy=-1にある間は消去連結の対象外。
- 敗北判定は固定後の重力・消去・連鎖解決をすべて終えてから行う。(2,0)または(2,-1)が埋まればGAME_OVER。その他列の上端だけでは敗北にしない。敗北時は次の組を生成せず乱数も消費しない。
- 初代・通・携帯版・DS版で隠し段消去、14段目、窒息位置が異なる。本作では上記に統一。参考：セガ初代 https://www.sega.jp/history/arcade/product/9156/ 、通 https://archives.sega.jp/3d/archives2/puyo2/ 、DS https://www.ne.jp/asahi/root/inoue/p31_152.htm 、携帯 https://www.ne.jp/asahi/root/inoue/p33_101.htm と https://www.ne.jp/asahi/root/inoue/p33_402.htm 。

## 2. 移動・回転・接地
- 向き0=上、1=右、2=下、3=左。CW+1、CCW-1（mod4）。新姿勢を試し、失敗時のみ横向きなら子方向の逆に軸を1マス、下向きなら軸を1マス上へ補正。上向きは補正なし。どちらも失敗なら現姿勢維持。追加の壁蹴りは行わない。
- クイックターン：縦向きでCW/CCWの両方の通常回転と補正が不可能な場合、最初の失敗から1～15 tick以内の同方向の新規回転入力で軸・子の座標を交換（向き+2）。保持入力・同tick・16tick以降は成立しない。期限超過の失敗は新規待機、別方向の条件を満たす失敗はその方向へ更新、条件外は解除。成功した移動・下降・回転、固定、ポーズ、両回転同時で解除。交換は落下進捗・接地累計をリセットしない。
- 1 tickの順序はポーズ要求優先→左右移動→回転→下降→接地・固定。左右同時は相殺、片方を離すと残方向の新規入力。回転両方向同時は相殺して待機も解除。左右保持は押下tickを0として0,10,13,16…で各1マス、回転は新規押下のみ。押しっぱなしによる回転反復なし。
- 落下進捗は整数0～35。通常tick+1、ソフトtick+12。36以上で1マスのみ下降を試行。成功で36を減じ、そのtickがソフトかつ軸が当該組の過去最深段を更新した場合だけ+1点。組出現時に最深段を軸のyで初期化し、通常下降・成功回転で到達した深さも更新する。衝突時は0へ戻し加点なし。切替・横移動・回転では保持、組切替時は0にする。通常36 tick/マス、ソフト3 tick/マス。ハードドロップ・下入力による即時固定なし。
- 移動等を処理した最終姿勢で下1マスが無効なら接地。接地累計30tickで固定、または初回接地後の再接地8回で固定（初回込み9回）。空中の間も累計は保持。両条件同時成立でも1回だけLOCK。接地中のソフトによる加点なし。成功移動・回転で累計を初期化しない。
- 参考： https://puyonexus.com/wiki/Rotation 、https://www.ne.jp/asahi/root/inoue/p11_103.htm 、https://www.ne.jp/asahi/root/inoue/p11_109.htm 、https://www.ne.jp/asahi/root/inoue/p13_109.htm 、https://www.phaser.io/packs/faller/api （有料製品不採用）。DS等の総接地回数や回転条件と本設計値は区別。

## 3. 消去・連鎖・得点
- LOCKで2セルの保存を一度だけ行い、y=-2を破棄。初期重力を適用し、列の空隙を下詰めする（ちぎり含む）。上下左右に連結する表示領域の同色4個以上の全グループを同時に確定。斜めのみは連結しない。
- 一段階ごとに連鎖番号を+1。同時消去の群数で連鎖番号を増やさない。全確定群を消去し、重力、再検出を反復。1組の固定から始まる連鎖番号は1から。消去なしなら0。最大19段（78÷4の整数部）。次の組は解決後のみ出す。
- 段階得点＝10×消去総数×max(1,min(999,連鎖係数＋各群係数の合計＋色数係数))。連鎖1～19係数 [0,8,16,32,64,96,128,160,192,224,256,288,320,352,384,416,448,480,512]。群4～10 [0,2,3,4,5,6,7]、11以上10。消去色数1～5 [0,3,6,12,24]。消去数0なら得点0。ソフト実下降点は別計上。通標準の公開係数と保存済みMIT参照データに合わせ、別の一人用係数表を混ぜない。
- 全消し：今回1段階以上消去し、解決後に隠し段も含めて0セルの場合だけ1回通知。別加点0。初期空盤面、破棄のみ、隠し段残存は全消しでない。対戦のおじゃま加点なし。
- 連鎖1～19の段階イベント番号を渡し、同じ段階を二重発火しない。SE割当ての仕様は後続工程で決定する。
- 一回の連鎖解決の消去得点の計算上界185500点（盤面到達制約を緩めた整数組合せ計算、ソフト点別）。実例7盤面の19連鎖は各175080点。78セル盤面の追加175条件で観測最大184560点。185500点の実現盤面は未発見であり、観測最大と理論上界を区別する。
- スコアは0..9007199254740991（Number.MAX_SAFE_INTEGER）の整数。加算前に delta > MAX-score ならMAXへ飽和、その他は正確に加算。32bit化、桁あふれ、丸めによる負値は禁止。上限到達だけで終了しない。欠損・不正な内部得点を暗黙変換せず検出する。
- 参考： https://puyonexus.com/wiki/Scoring 、https://puyonexus.com/wiki/List_of_attack_powers 、https://w.atwiki.jp/puyowords/pages/122.html 、https://www.ne.jp/asahi/root/inoue/p65_303d.htm 、https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/MAX_SAFE_INTEGER 。携帯版の全消し別加点や20thのレベル係数は本作に転用しない。

## 4. 乱数・初手補正
- xorshift32、非ゼロuint32シード、符号なし出力u=1..4294967295、シフト13,17,5（左13→論理右17→左5）。内部状態を毎出力更新。暗号用途ではない。通常開始・リトライ時にcrypto.getRandomValuesから非ゼロシードを取得。最大64回、すべて0またはAPI例外なら開始を中止し元の画面・記録・既存セッションを変更せずエラー通知。テスト用シード注入は公開UIを意味しない。
- READY完了時に初手2組生成。3色集合を ABC,ABD,ABE,ACD,ACE,ADE,BCD,BCE,BDE,CDE の順に定義。1出力を得て4294967290超なら再抽選、最大64回。選択index=(u-1)%10。64回全部拒否の場合だけ最後のuの同式を使う（有限化のため極小の偏りを許す設計）。次の4出力を各(u-1)%3で集合内へ割当て、順に現在軸・現在子・NEXT軸・NEXT子。初期消費5～68出力、通常5。
- 3組目以降は全5色に(u-1)%5で割当てる。解決後の生存時のみNEXTを現在組へ昇格し新NEXTに2出力を消費。敗北、ポーズ、演出中、途中中断では追加消費なし。seed=1は初期BE/NEXT DD、次にDD/NEXT DB、最初の10組 BE DD DB ED BD CB CD CB DD BD。旧 movement-reference の生出力列は乱数器単体の歴史的証拠として保持し、旧組列DD AE…は現在の生成期待値に使わない。
- 5色独立の最初の4セルは625通り、4色別々120通り(19.2%)。公開65,536配ぷよの初手集計と比較した全変動距離は5色独立0.29812、最大3色になるまで再抽選0.24299、3色集合方式0.02826、2～3色制限0.25012。3色集合方式を選択。公開集計の全行を直接取得したわけではなく原作完全再現ではない。固定配ぷよ循環や2手全消し防止等は旧判定で不採用。第14節の長期配色比較を踏まえ、現行生成器を比較基準として採否の再検討対象とする。
- 出典： https://puyo.bondo.link/posts/139864 、https://puyo-camp.jp/posts/86154 、https://w.atwiki.jp/puyowords/pages/209.html 、https://puyotsumo.oiu-piponeer.com/ 、https://puyo-euphonic.com/puyo-word-first-move 、https://www.jstatsoft.org/article/view/v008i14 、https://developer.mozilla.org/en-US/docs/Web/API/Crypto/getRandomValues 。

## 5. 時間・演出・状態遷移
- 固定60tick/秒。単調時刻をマイクロ秒へ丸め、経過μs×60を整数位相に加算、1000000ごとに1tick進行、余り保持。時刻逆行は基準を更新し負の時間を消費しない。250000μsまでは処理し、超過時は自動ポーズして空白時間を加算しない。ページ非表示・フォーカス喪失時もポーズし復帰は明示操作のみ。描画回数で加速しない。TITLE・RESULTのゲーム時計停止。
- TITLE→開始要求（シード確保成功）→READY(60tick)→FALLING→LOCK→初期GRAVITY→FIND_GROUPS。消去対象ありならERASE→GRAVITY→FIND_GROUPSを反復、なしならNEXT。NEXTで全消し、敗北判定、次組の順。敗北ならGAME_OVER→RESULT、存続ならFALLINGへ。LOCK・FIND_GROUPS・NEXT・GAME_OVERは時間を消費しない論理遷移で、同一事象を重複処理しない。通常操作はFALLINGのみ。
- ERASE開始で対象群を固定し、連鎖番号・点数・段階イベントを各1回更新。12tickの間は対象を識別できる状態で表示し、終了時に消去。GRAVITY開始時に各セルの移動元・移動先を確定、1マス6tickの一定速、短い距離は先に到着して待つ。全移動完了まで最大距離×6tick、0マスは即完了。初期重力にも同じ規則。描画上の補間や音源尺によって論理イベントを増やさない。
- PAUSEはREADY・FALLING・ERASE・GRAVITYを保持。新規ポーズ要求は同tickのゲーム操作より優先。停止中は位相、落下進捗、接地、消去、移動、READYの残時間を凍結。復帰時は時刻基準を更新し、押下・クイックターン待機を破棄。新規FALLINGでも持ち越しキーは一旦離して再押下するまで無効。演出中の操作はバッファしない。
- 演出時間は既存の12/6を維持。7盤面の19連鎖で408～474tick（6.8～7.9秒、解決のみ）。ぷよスポ公開測定の段差別式を適用した参考推定1519～1541tickとは大きく異なる。独自の短い一人用演出として決定し、原作速度再現と主張しない。可読性・SE同期の実機判定は02。出典 https://puyo-camp.jp/posts/71019 、https://www.ne.jp/asahi/root/inoue/101.htm 、https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame 、https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API 。

## 6. 中断・再挑戦・記録
- PAUSEから確認済み再挑戦/タイトル復帰を受け付ける。キャンセルはPAUSE維持。再挑戦は新シード取得成功時に盤面・現在組/NEXT・得点・連鎖番号・入力・タイマー・位相・接地・演出・結果確定フラグを初期化してREADY。失敗なら旧状態を保持。タイトル復帰はプレイを破棄しTITLE。FALLINGから直接再挑戦せず、終了・タイトル状態で物理落下なし。途中中断・ページ終了前にRESULT未確定の点数は記録に加えない。
- GAME_OVER→RESULTの確定は1プレイ1回。ハイスコアは max(既存値,今回得点)、既存値なしは0。不正型、負数、小数、NaN/Infinity、上限超過は無効、読み込み欠損のみ0、破損時は0と警告。記録を無断で初期化しない。
- 保存失敗時はセッション内最高点を維持して警告し、次回RESULTで未保存の最大値も再保存対象とする。実装時は同一記録の原子的max更新または等価な直列化を用い、古い遅延書込みで高得点を下げない。RESULTからリトライ/タイトルでも最高点維持。明示リセットUI、保存方式・永続化の実証は01-D/E対象。
- 中断時に得点を記録しないこと、復帰時に乱数やタイマーを進めないこと、敗北時の記録更新と追加乱数禁止を区別する。

## 7. 難易度・モード採否
- MODE_SCOPE.mdの7件に従う。一人用とことんのみ。固定5色（初手のみ3色集合）、通常36tick、ソフト3tick、接地30tick/再接地8。加速・難易度選択・ハードドロップは初期不採用。別記録条件を混ぜないため固定速度・固定係数を維持。7盤面の同一操作列を通常36/30/18/12/3tickで再生した成功数7/7、7/7、7/7、1/7、0/7。速い速度で連鎖不可能という証明ではなく操作列の感度比較。3tickはソフト速度相当の比較で通常速度を変更しない。
- セガ公式 https://puyo.sega.jp/puyopuyotetris/rule/tokoton/index.html 、携帯作品 https://www.ne.jp/asahi/root/inoue/p33_101.htm 、https://www.ne.jp/asahi/root/inoue/p33_402.htm 、https://w.atwiki.jp/puyo20th/pages/142.html 。レベル別色数・加速・倍率・制限時間は作品差として採用しない。
- 対戦/AI/オンライン/妨害/相殺/特殊モードは非採用。既存必須機能の削除なし。選んだ数値、初手補正、途中終了の扱いはユーザーが明示した個別数値ではなく、公開資料と比較検査に基づく設計判断。

## 8. 根拠・実データ・検査結果
確認日2026-12-16。参照計算は製品実動作ではない。テストの正本はTEST_CASES.md。旧データを消さず比較候補・生乱数・旧イベントモデルと区別。
| 証拠ファイル（test_data/） | 実行結果 |
|---|---|
| gravity-clock-recheck-20261216.json | 落下切替147456条件、個別8/8 |
| geometry-settlement-recheck-20261216.json | 回転候補1830/1830、盤面9/9 |
| combined-input-recheck-20261216.json | 1000盤面109824tick、異常0 |
| timing-input-rng-recheck-20261216.json | 時計6/6、キー2/2、簡易停止4/4、100万生出力標本 |
| lifecycle-event-recheck-20261216.json | 旧初手消費4/6以外の状態8/8、入力境界4/4 |
| high-chain-reference-20261216.json | 公開19連鎖盤面7種、133消去段階の二方式一致、各76個175080点 |
| simultaneous-action-reference-20261216.json | 同tick個別8/8、局所2304/2304 |
| high-chain-placement-path / alternate / replay-20261216.json | 全7盤面、各38組、266組・49827操作tick、途中誤消去・敗北0、最終盤面一致。指定配ぷよ |
| opening-score-boundary-20261216.json | 初手625通り、65536シード、得点型14/14、加算7/7、理論上界185500 |
| opening-lifecycle-timing-20261216.json | 状態10/10、保存値8/8、速度5種と演出比較。初手再抽選候補は不採用 |
| maximum-chain-score-board-20261216.json | 175盤面、観測最大184560 |
| opening-distribution-record-guard-20261216.json | 公開初手集計の分布比較、シード失敗3/3、記録順序4/4 |
| three-color-opening-seeded-replay-20261216.json | 採用初手65536シード違反0、強制境界2/2。seed=1で20組5872操作tick、最大7連鎖、総得点14080、独立MIT Grid再現一致 |
| opening-draw-lifecycle-20261216.json | 新初手の乱数消費と状態境界8/8 |
| seeded-chain-search / replay-20261216.json | 不採用の旧初手再抽選候補。seed=1で21組7連鎖16640点。比較用に保持 |

高連鎖盤面出典：パララ氏 https://puyo-camp.jp/posts/56043 （2018-06-23）、補足 https://w.atwiki.jp/puyowords/pages/373.html 、https://alg-d.com/game/puyo/chain19.html 。画像・公式素材の転載なし。通常seedでの7連鎖と指定配ぷよによる19連鎖を区別。19連鎖の通常seed到達・全状態の網羅証明・人間の操作性・実保存・実音声は未確認。

## 9. 旧資料の参照索引
旧調査の出典は削除せずGit履歴を参照する。以下は過去の候補を含むため現在の採用を意味しない。
- https://www.sega.jp/history/arcade/product/9156/
- https://archives.sega.jp/3d/archives2/puyo2/
- https://archives.sega.jp/3d/archives2/puyo2/)と[セガ作品紹介](https://www.sega.jp/history/arcade/product/9156/)の一般ルールとは別に
- https://w.atwiki.jp/puyowords/pages/196.html)で
- https://www.ne.jp/asahi/root/inoue/p31_152.htm)では
- https://phaser.io/packs/faller/api)も通タイプの6×12+隠し13段・14段目消失
- https://www.ne.jp/asahi/root/inoue/p31_152.htm
- https://puyo-camp.jp/posts/53619
- https://www.phaser.io/packs/faller/api
- https://w.atwiki.jp/puyowords/pages/122.html
- https://puyonexus.com/wiki/Scoring
- https://puyonexus.com/wiki/Rotation
- https://www.ne.jp/asahi/root/inoue/p11_103.htm
- https://www.ne.jp/asahi/root/inoue/p11_109.htm
- https://www.jstatsoft.org/article/view/v008i14
- https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/random
- https://puyonexus.com/wiki/Puyo_Puyo_(rule)
- https://puyonexus.com/wiki/Rotation
- https://www.ne.jp/asahi/root/inoue/p13_109.htm
- https://puyonexus.com/wiki/Tsu_(rule)
- https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame
- https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API
- https://puyo.sega.jp/puyopuyotetris/rule/tokoton/index.html
- https://www.ne.jp/asahi/root/inoue/p33_101.htm
- https://www.ne.jp/asahi/root/inoue/p33_402.htm
- https://dlassets-ssl.xboxlive.com/public/content/041cf996-13ec-446b-972b-658b2ff2c414/GameManual/dabdbf78-5883-464d-8151-25514f9eade8/ja-JP/index.html
- https://puyonexus.com/wiki/List_of_attack_powers
- https://w.atwiki.jp/puyowords/pages/290.html
- https://puyo-camp.jp/posts/71019
- https://www.ne.jp/asahi/root/inoue/p33_402.htm
- https://www.phaser.io/packs/faller/api）を確認
- https://www.ne.jp/asahi/root/inoue/p65_303d.htm
- https://puyo-camp.jp/posts/56043）にある7つの盤面URLの符号を解釈した
- https://w.atwiki.jp/puyowords/pages/373.html
- https://alg-d.com/game/puyo/chain19.html
- https://www.ne.jp/asahi/root/inoue/101.htm
- https://w.atwiki.jp/puyo20th/pages/142.html
- https://w.atwiki.jp/puyowords/pages/209.html
- https://puyotsumo.oiu-piponeer.com/
- https://puyo-euphonic.com/puyo-word-first-move

## 10. 判定
01-Aの前回残件6分野を調査・参照検査し、生成・記録・状態・演出の具体契約を統合した。最終判定はSTATUSと監査証拠に従う。本書単体の保存を01-Aの合格とみなさない。01-B以降の作業・02制作を開始しない。

## 11. 統合参照検査と仕様の確定（2026-12-16）
- 01-Aの全体相互作用を同一の参照実行で検査。初手3色集合・通常seed=1の20組（7連鎖14080点）→通常の追加落下操作で敗北（14129点）→結果1回・記録保持→再挑戦・中断・再開始→次回結果・記録再保存まで。7種類の19連鎖経路も同じ参照モデルで再生。実行時に到達した24状態遷移、7観測可能状態×4操作の28組合せ（許可10、拒否18）を確認。
- 最初の参照モデルにはタイトル復帰時の旧盤面保持が残っていた。タイトルへ復帰する際は現在組、NEXT、盤面、得点、落下・接地・連鎖・演出・入力・乱数などプレイ固有状態を破棄し、最高記録・未保存の最高記録を保持する。初期TITLEも空盤面を正本とする。再挑戦・タイトル復帰の確認キャンセルは状態を変更しない。参照コードの修正後64/64、24/24遷移、28/28操作、98965回のtick呼出し（停止時等を含む）で一致。
- test_data/integrated-rule-audit-20261216.json（旧35件、後続修正前）と integrated-rule-audit-final-20261216.json（修正後64件）を区別。研究用の固定Gridと参照コードの検査であり、製品コードの実行、全可能盤面の形式証明、実保存、音声、描画、実端末の検査ではない。
- 19連鎖の最大得点は19段目6連結の場合185500点という公開資料（https://w.atwiki.jp/puyowords/pages/373.html）と、得点表 https://w.atwiki.jp/puyowords/pages/122.html を照合。78セルの消去イベント列の計算正解を maximum-score-event-vector-20261216.json に保存。追加1183配置条件の探索では実現盤面未発見（maximum-score-insertion-search-20261216.json）。既存7件の19連鎖実盤面、通常シードでの7連鎖の成立、得点上限の算術正解は別々に確認。最高得点実現盤面や通常シードからの19連鎖の探索は追加研究であって、ROADMAP_01の基本ルールの仕様確定条件に含まれない。仕様の未決定や失敗した必須テストと混同しない。製品では固定盤面・乱数・状態遷移の回帰検査を行う。
- 状態遷移検査は有効・無効な状態と入力の組合せを定義して試す方法を使用。参考 https://github.com/Unicus-International/ISTQB-CTFL-rewrite/blob/master/1/4/2/1.Black_Box_Testing.md 。今回の範囲は仕様と参照モデルの観測可能状態・コマンドに限定する。

## 12. 入力イベント・回転時間境界の追加監査（2026-12-16）
従来の64件だけではポーズ要求の新規押下、回転の時間境界、再接地回数、tick未満の押下を十分に検査していなかった。01-Aの完了判定を保留し、次の仕様を正本に追加する。物理キー割当て・端末固有入力は01-Dを維持。
- 論理入力は現在の保持集合、当該tickの新規押下集合、解放集合の3種類を区別する。同一操作の複数押下は1tickにつき1要求に集約し、短い押下・解放がtick間に完結してもそのtickの新規押下を失わない。回転とポーズは新規押下のみ。横移動とソフトは保持または新規押下が有効。同一tickの左右・回転両方向は相殺。横方向の新規押下はDASの起点を更新する。
- 入力イベントは単調な時刻の整数μsと受付順を持つ。各tickの終了境界までに受理したイベントを時刻・受付順で一度だけ取り出し、押下・解放を適用する。フレームごとの現在キー状態を過去の複数tickへ一律適用しない。既に処理済みの境界への遅着イベントは過去へ戻さず次の未処理tickへ割り当てる。OS自動反復や重複downは新規押下として扱わない。
- ポーズは新規要求のみ優先。ポーズキーを押し続けたままUIで復帰・再挑戦しても再停止しない。通常復帰・新規組・新セッションでは以前から保持した操作を解放まで無効にする。解放→再押下が同じtickにある場合も新規押下として扱う。READYや演出で受けた操作要求を次のFALLINGへ転送しない。
- 非表示・フォーカス喪失、250ms超のフレーム空白はその時点でポーズし、未処理操作要求を破棄。フォーカス喪失で物理保持の観測が途絶えた場合は保持をクリアし、復帰後の自動反復を無視して新規非反復入力から再開する。通常停止では保持操作を解放まで無効とする。時計の端数位相は保持、停止中の経過時間は加算しない。実装・実ブラウザのイベント配送・フォーカス挙動は後続検査の対象。
- クイックターンの15tick期限、保持時不成立、逆方向の失敗、両回転相殺、下降・ポーズ時解除を検査。接地累計30または再接地8の両条件同時成立でも固定は一度。固定時点の接地累計と再接地数を記録して次組初期化後の値と区別する。
- 根拠：MDN KeyboardEvent.repeat https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/repeat 、Unity固定tickのイベント時刻処理 https://docs.unity.cn/Packages/com.unity.inputsystem@1.13/manual/timing-optimize-fixed-update.html 、GameDev.netの固定tick入力イベント方式 https://gamedev.net/tutorials/programming/general-and-gameplay-programming/asynchronous-keyboard-input-for-fixed-time-step-games-r3959 、Bevyの入力消失/重複の報告 https://github.com/bevyengine/bevy/issues/6183 、DS/通のクイックターン差 https://www.ne.jp/asahi/root/inoue/p11_109.htm 、接地回数 https://www.ne.jp/asahi/root/inoue/p11_103.htm 。本文・資料を2026-12-16確認。15tick期限、再接地8回、押下集約の仕様は原作完全再現ではなく本作の判断。
- 証拠：rotation-contact-input-edge-recheck-20261216.json（旧155件、失敗3：保持ポーズ2・固定後カウンタ参照1。保持ポーズ修正後154/155）、rotation-contact-input-edge-final-20261216.json（固定イベント観測へ修正、155/155）、input-event-cadence-reference-20261216.json（イベント時刻割当て個別13/13、200イベント列×5描画周期1000/1000、フォーカス停止の独立参照モデル）、integrated-input-pulse-reference-20261216.json（166/166、105591tick呼出し、24状態遷移維持）。ゲーム本体・実入力検査ではない。
- 上記の接続監査は第13節で実行済み。

## 13. 時刻付き入力・固定時計・停止復帰の統合監査（2026-12-16）
- 時計は各フレームで整数μs×60の位相を加算し、1000000単位ごとに論理tick。処理するtickごとに時刻順（同一時刻は受付順）の入力イベントを消費し、保持・新規押下・解放集合を渡す。既処理境界への遅着は次の未処理tickで処理。16666μsと16667μsの境界を区別する。時刻逆行時は基準を更新し未処理操作を破棄、負の経過を加算せず端数を維持する。
- キーによるポーズがcatch-up中に成立した場合、当該tickの物理処理と残るcatch-upを中止する。停止成立境界の位相を0とし、未処理の入力を破棄する。外部のフォーカス停止・250ms超の空白では、最後に確定した時計位相を保持し未処理の時間・入力を破棄する。復帰時は時計基準を更新。描画フレームの分割によって未処理だった時間が違う場合まで同一になるとは保証しない。時刻逆行も同様に未処理イベントを破棄する。
- タイトル復帰時はプレイ固有の状態を破棄するが、入力アダプタの物理保持状態を別に保持し、再開始に持ち越されたキーは解放まで無効。旧参照コードではタイトル経由の再開始時に保持ポーズを新規押下と誤認した。参照再現1件を修正し再検査した。物理保持状態はゲームの盤面や記録と区別する。
- 統合参照再生：通常seedの7連鎖経路1件＋指定配ぷよの19連鎖7件を20/30/60/120/144Hzで40/40。さらに共通確定tick境界でREADY/FALLING/ERASE/GRAVITYを停止して復帰した40/40（停止合計160回）。各tickの論理盤面・状態・得点・乱数消費・イベントを停止なしの基準と比較して一致。意図した停止と入力破棄の検査を含むが、任意の実時間におけるフォーカスイベント配送や実機入力遅延の保証ではない。
- 乱数20シードの合成入力列（短押下・同時操作・OS反復相当）を5周期で100/100、独立した時刻割当てオラクルと全tick照合。通常seed=1の7連鎖から敗北まで5/5（7218処理tick、14129点、57乱数出力、結果記録要求1回）。全371/371（前回166件を含む、追加205件）、累計1143894回の参照tick呼出し。24定義済み遷移を維持。状態空間全体の証明ではない。
- 証拠：test_data/integrated-frame-clock-recheck-20261216.json（修正前219/220、修正後220/220）、integrated-frame-pause-recheck-20261216.json（266/266）、integrated-clock-regression-20261216.json（371/371、最終）。今回の接続監査を実行済み。実ブラウザ・端末・表示・音声・保存の検査は02等で行う。
- 根拠再確認（2026-12-16）：Unity Input System固定時間の入力割当て https://docs.unity.cn/Packages/com.unity.inputsystem@1.15/manual/timing-optimize-fixed-update.html 、固定ステップと描画の分離 https://gafferongames.com/post/fix_your_timestep/ 、MDN rAF時刻 https://developer.mozilla.org/en-US/docs/Web/API/Window/requestAnimationFrame 、反復入力 https://developer.mozilla.org/en-US/docs/Web/API/KeyboardEvent/repeat 、表示状態 https://developer.mozilla.org/en-US/docs/Web/API/Document/visibilitychange_event 。固定時間の入力割当てには遅延とのトレードオフがある。今回の設計は再現性を優先し、端末入力の実測遅延は未確認。

## 14. 外部資料から新たに発見した仕様差・欠陥と追加データ（2026-12-16）
本節は第1～7節の比較根拠を追加し、明記した修正を優先する。先行判定を保留する。ゲーム本体ではなく01-A仕様調査・参照検査。

| 調査対象 | 資料で確認した相違点 | 本作への判断 |
|---|---|---|
| 13・14・15段目 | DS版とことん系の一時領域と通の領域は異なる。通では14段目への軸の移動制限・上部に残留する障害物が報告される。 https://www.ne.jp/asahi/root/inoue/p11_104.htm 、https://w.atwiki.jp/puyowords/pages/339.html 、https://w.atwiki.jp/apes_puyo2/pages/15.html 、https://puyo-camp.jp/posts/65520 | 軸はy>=-1、子はy>=-2。14段目に固定した子だけ破棄する独自仕様。残留障害物・15段目は採用しない。 |
| 得点の悪用 | 20th等で床際の回転と高速落下による加点・固定遅延の問題が報告される。 https://puyonexus.com/wiki/Scoring | 1組の軸の到達済み最深段よりさらに下へ実下降したソフトtickだけ1点。通常下降・回転で到達した深さも記録する。 |
| 接地・ちぎりキャンセル | DS版の通ととことんでは接地・ちぎりの演出省略可否に違いがある。 https://www.ne.jp/asahi/root/inoue/p11_103.htm | 操作中の接地解除は従来通り。LOCK後のちぎり・消去は操作でキャンセル不可、確定移動の演出を維持。 |
| 長期配ぷよ | 128手周期、色均等、初手2/3手の補正、16手色均等の作品差。 https://puyo-camp.jp/posts/108647 、https://puyo-camp.jp/posts/104263 、https://puyo-camp.jp/posts/108652 、https://puyo-euphonic.com/puyo-word-tumo-correction 、https://puyotsumo.oiu-piponeer.com/ 、https://inosendo.hatenablog.com/entry/2013/03/03/003958 | 初手分布だけでは長期偏りを評価できなかった。5方式を実計算。均等化の強さで同色ペア確率も変わる。従来の生成器を比較基準として維持し、配ぷよの採否を再評価対象とする。 |
| とことんの操作・助け | セガのテトリス2Sマニュアルではとことんでクイックドロップ使用可。携帯版ではNEXT2組の例、DS版には着地点・発火候補のアシストがある。 https://manual.sega.jp/puyopuyotetris2/S/jp/index.html 、https://www.ne.jp/asahi/root/inoue/p13_105.htm 、https://www.ne.jp/asahi/root/inoue/p16_103.htm | 作品差を明記。既存NEXT1・ハードドロップなしを比較基準として維持。ゴースト・連鎖予告・先行操作の採否とルールへの影響は01-Aで比較し、採用時の画面・操作条件は01-Dへ渡す。 |
| 連鎖の検証盤面 | 公開19連鎖コンテスト（3色、同色連続、ゴースト、GTR等） https://w.atwiki.jp/puyo20th/pages/145.html と別の練習資料 https://www.puyo.gg/drills/ | コンテストの盤面コード7件を取得し参照解決。後者は公開メニュー・説明の確認のみで、盤面の取得・実行は未実施。 |

### 実際に再現した2種類の仕様欠陥と変更
- 旧ルールの軸もy=-2へ移動可能という条件で、5種類の構成盤面のうち3種類に侵入経路が存在した。3ケースで7tickの論理入力列を実行し、全3件で侵入を再現。軸y>=-1制限後は0/3、子の破棄は維持。作成済みの境界盤面からの検査であり、通常seedから当該盤面への到達証明ではない。
- 旧ソフト加点は床際の回転補正後に同じ深さへ戻るだけで5点。最深到達段管理後は0点、未到達段への3マスソフト下降は3点。最深段は組出現時の軸yで初期化、通常下降/成功移動/回転後の到達値を記録し、軸の実下降時に新記録となるソフトtickだけ加点。上昇・再下降で過去の深さを再加点しない。既存の落下時計・固定閾値は維持。
- 既存371件を含む374/374参照検査に一致。別の時刻付き操作検査は上端3ケースと子破棄を確認。実機未実施。

### 長期配色の比較（採用未確定）
4096シード、各方式で初手後1040個。20個ずつの整列窓を評価し、重なり窓ではない。商用128手の4色256個を5色へ拡張した研究候補は260個であり、実製品の正確なアルゴリズムではない。
| 方式 | 各列の最大欠色長の99百分位 | 観測最大 | 20個窓の欠色率 | 同色ペア率 |
|---|---:|---:|---:|---:|
| 現行独立 | 51 | 67 | 5.7157% | 19.9719% |
| 20個均等 | 27 | 31 | 0% | 15.7742% |
| 80個均等 | 40 | 51 | 2.8245% | 19.0109% |
| 260個均等・更新 | 47 | 61 | 4.7006% | 19.7092% |
| 260個均等・反復 | 41 | 52 | 4.7025% | 19.7397% |
- 各方式212992窓。短い袋では偏りを抑える一方、同色ペアが減る。反復方式は全4096シードで同じ260個の列が繰り返された。長期公平性・ゲーム性を同一視せず、プレイ条件への影響を比較するまで生成方式は変更しない。

### 追加の盤面収集
- 公開コンテストの盤面コード7件（著者名・出典・符号・盤面・段階別正解を保存）。7/7が19連鎖・全消し、3色2件、4色5件。6件175080点、3色ゴースト1件176780点（77個、8連鎖目5連結）。過去の7盤面と合わせ14盤面。旧19連鎖データとは別の形を検査可能になった。
- この7盤面から1014挿入条件も探索したが185500点の実現盤面は得られなかった。従来の観測最大184560点と算術上界185500点を維持。公開データの再現は実プレイ経路の成立を意味しない。
- 証拠：test_data/upper-row-drop-bonus-research-20261216.json、upper-row-timed-action-oracle-20261216.json、long-run-color-balance-comparison-20261216.json、public-contest-chain-oracles-20261216.json、contest-maximum-score-search-20261216.json。
- 採用値と未決定事項を区別し、01-Aの完了判定を保留。14段目の制限・最深段加点は原作の資料差と参照欠陥をもとに選んだ本作の設計判断で、ユーザーが個別の値を指定したものではない。01-B以降には進まない。

## 15. 外部ルール資料・既存検査データの収集（2026-12-16）
[外部資料の比較台帳](EXTERNAL_RULE_SOURCE_COLLECTION_20261216.md) に26調査項目を登録。公式説明・開発者解説・研究抄録・実測報告・公開シミュレーター・公開実装を区別した。固定版puyoaiのMIT対象原本13ファイル（ライセンス含む）、既存テスト定義109件、符号化盤面の連鎖数/得点の期待値12件を実取得。原本のBlob SHA一致。期待値のうち4件は色のみで長さが適合、8件は妨害等を含み本作へそのまま適用しない。テスト実行や採用ライブラリ決定はしていない。
- 配ぷよ：対戦128組色補正・チャレンジ8組単位補正・初手の色制限の違いを資料で確認。現行5色一人用の長期独立生成は維持し、強制均等化・周期反復を初期不採用とする。4色対戦のデータを5色一人用へ無条件に転用しない。前節の比較値は保管。人間の遊びやすさや方式間優劣の実証ではなく、現行設計維持・追加機能不採用の判断。
- NEXT1、自然落下・ソフト落下、保持入力の解放待ちを維持。NEXT2、先行入力、瞬間落下、HOLD、発火・最適手予告、巻戻し・手順共有、同配色再挑戦、追加の記録項目は初期ルールに加えない。影の表示は既存IMG-031の調査対象として着地点の資料を01-C/Dに引き渡す。着地点予告は盤面や得点を変更しない。準備/接地演出、NEXT2表示遅延、軸点滅、連鎖得点内訳、手数・消去数・最大連鎖記録の作品差を収集し、既存要件を変えない。
- この節は前節の長期配色・操作補助の「採否再検討」に対する初期範囲の整理。原作再現や実機適合・全外部資料網羅を保証しない。65536配ぷよ全行、外部5連鎖全消し資料の本体は未取得。権利未確定の外部データを勝手に転載しない。収集先と取得条件を台帳に記載。追加の資料探索を継続し、今回の調査件数をもって01-A合格としない。独自参照コード・本体の制作なし。01-B以降には進まない。

## 16. 別公開原本による係数・適用境界の追加確認（2026-12-16）
[取得・照合記録](EXTERNAL_RULE_ORACLE_ACQUISITION_20261216.md) にMITのgym_puyopuyo固定版原本9点、既存テスト18関数、配ぷよ原配布ZIPの公開ハッシュと取得状態を記録。保存原本のC係数表を第3節と機械照合し、連鎖19/19、群8/8、色5/5、合計32/32一致。原本の全消し8500、窒息マスなし、離散操作を本作へ転用しない。原本テスト実行・製品実行なし。従来仕様の変更なし。配ぷよ全行および5連鎖外部データの本体・利用条件は未確定、01-A継続。

## 17. 01-A 最終設計確定（2026-12-16）
[最終仕様照合](RULE_FINAL_SCOPE_AUDIT_20261216.md) と [実行証拠](test_data/external-rule-oracle-execution-20261216.json) に基づき、既存設計値を確定。第14節の配ぷよ採否保留は第15節の決定で解消。原配布65536行は現行5色生成器に導入しない。5連鎖全消しは既存盤面由来の代替7件で検査済み。外部正解盤面4件とPon2の唯一解1件も一致。最大得点185500は算術上界、通常seedの19連鎖到達は未実証として保持し、到達を製品仕様として約束しない。01-Aの設計判定合格。02実機検証は未実施。

## 18. 再監査で確定した着地点・準備時の表示（2026-12-16）
- 既存IMG-031のゴーストは現在組の向きと列を固定して通常下降できる最終接地姿勢を求め、その2セルを複製盤面へ仮固定し、初期重力（ちぎり）終了時の軸・子の着地点を色ID別に表示する。消去の予測・最適手・自動操作は追加しない。実盤面、乱数、得点、固定時計、イベントを変更しない。軸y=-1と子y=-2の境界は本書と同じ。破棄セル・隠し段・現在組と重なって見えないセルは影を描かない。FALLINGでのみ表示、ポーズ中は保持したFALLING画面を凍結する。無効姿勢・組なしは影なし。描画alpha等は01-C。接地点とちぎり後の場所を混同しない。
- READY開始〜59処理tickは現在組・NEXTとも未生成、乱数出力0。NEXT枠は空または「準備中」。READY停止/再開もこの状態を保持する。60tick完了時に初手2組を生成し、FALLINGの最初の描画から現在組・NEXTを同時表示する。リトライで旧NEXTを残さない。初手生成を早めない。
- [ゴースト・READY参照検査](test_data/ghost-ready-reference-20261216.json)：縦上下、左右ちぎり、相手列高、隠し段、子破棄、無効姿勢9/9、旧統合参照モデルでREADY開始/59tick/停止中100tick/60tickの4/4。合計13/13。段差例では接地点の子(3,7)とちぎり後(3,11)を区別した。ユーザーが指定した着地点方式ではなく既存影要件を満たす設計判断。実ゲームは未制作。資料：[セガWEBマニュアル](https://manual.sega.jp/puyopuyotetris2/S/jp/index.html)、[ゴーストの説明](https://puyo-camp.jp/posts/69446)、[ちぎりの説明](https://puyo-camp.jp/posts/65995)。
