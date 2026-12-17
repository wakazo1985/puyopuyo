# 01-A｜CPU対戦・合法入力探索・攻撃キューの公開原本と仕様根拠（2026-12-18）
対象：A-F01、A-F03、A-F16候補、A-F17/A-F32必須、既存RULE-002～010・UI/INPUT・記録を維持する。追加対戦はオフライン専用。前回の[対戦ルール比較](VERSUS_RULE_CPU_RESEARCH_20261217.md)、[能力・論理合体](ABILITY_FUSION_RULE_RESEARCH_20261217.md)、[視覚・UI](VISUAL_INTERACTION_RULE_RESEARCH_20261217.md)を継承。追加機能の採否や設計値、実測の合否は未確定。01-Bの正式採用と02の実装には進まない。

## 実コード原本・試験資料
[上流固定版・SHA・依存・ライセンス・各ファイル対応台帳](third_party/cpu-versus-rule-research/MANIFEST.json)。
収集コミット b832e61b81d3cc38e49fb9983a45d1b87f70ba5b。原本117点（非テストコード55、テスト/補助32、LICENSE/COPYING7、その他23、791,355 byte）。固定コミットのtree→取得ファイル→保存treeのSHA117/117一致、manifest本文一致、追加時点で旧1064/1064ファイル不変。今回より前に取得した実コードのSHAと重複0。前回までの148点と合わせ、新範囲の追加原本265点。旧原本482点は保持。テストを実行していないため実行合格ではない。

| 独立上流（固定版） | 原本点数 | 原本の役割 | 適用判断案 |
| --- | ---: | --- | --- |
| [panel-attack/panel-game](https://github.com/panel-attack/panel-game/tree/f069c68c2a466cb8a5f0c86652bf83899171f0e3) | 16 | local match responsibilities, staged/delayed outgoing queue and delivery, incoming/telegraph state, replay/queue rollback tests | reference only. Do not copy title, rule-specific timings/shapes, network rollback, scoring or game assets. Local match and separate queue architecture compared; cancellation/attack counts require our own approved rules. |
| [boardgameio/boardgame.io](https://github.com/boardgameio/boardgame.io/tree/47adef2b46e375999931209ba7b41e9654c506e1) | 28 | enumerate legal actions, seeded bots and MCTS/random candidate comparison, state reducer and active players, bot objectives | reference/candidate for AI method and action enumeration, not turn-based engine or network; no Math.random fallback allowed; fixed iteration budget, use existing pair/ability rules and observed information. |
| [trekhleb/javascript-algorithms](https://github.com/trekhleb/javascript-algorithms/tree/85293e3e2b88f4d2ce330d956b139cf628aa1e82) | 28 | generic BFS, Queue, graph adjacency, linked list/hash table/comparator; actual legal transition graph as adapter | reference candidate. Default BFS does not pre-mark start visited; previousVertex not actual per-node parent. For legal input reconstruction explicitly store predecessor and full time-dependent state; avoid using as-is. |
| [mourner/tinyqueue](https://github.com/mourner/tinyqueue/tree/6f4349d466d79c6ccd3d243f26356efd65ac5b05) | 6 | priority ordering of search frontier, bounded best-first/beam candidate queues and scheduled events | candidate. Explicit stable tie key (priority,tick,canonical action order/path); heap equal priority does not guarantee stable insertion order; not attack rules. |
| [sindresorhus/yocto-queue](https://github.com/sindresorhus/yocto-queue/tree/72a8fa96a9d389765cdf2bb9c6daba8302fc375d) | 7 | FIFO legal-state frontier and committed attack queue, clear/size/peek/drain | candidate; FIFO only, incoming partial cancellation and simultaneous commit need explicit match-level rules. |
| [ezhao1/Guideline-Tetris-AI](https://github.com/ezhao1/Guideline-Tetris-AI/tree/d105c553924cebb464f9e54ef04ce24bdc17d784) | 11 | C++ pathfinder actual reachable path candidates, greedy BFS multi-step candidate evaluation and priority queue | reference only. Different piece geometry, rotation and evaluation; do not transfer original game's rule values, artwork or exact mechanics. Evaluate reachable inputs before heuristic, not as-is adoption. |
| [glideapps/determined](https://github.com/glideapps/determined/tree/3f0cfd987b547d47006e70000a46bfedf2c7c722) | 21 | test-only deterministic scheduling, entropy replay, virtual-time and trace; interleaving/reversal/replay verification | test-method reference only. Our single-threaded common tick deterministic ordering is not async scheduling; compare later and no extra runtime dependency. |

検索経路：CPU legal move/graph BFS and path reconstruction、MCTS bot/enumerate/seed、garbage queue/staging/rollback、FIFO/PQ、deterministic scheduling。七つの独立プロジェクトの実ソース、権利原本、試験定義で比較した。権利は5 MIT・1 ISC・1 zlib。Panel AttackのCOPYINGは素材とコードを区別しており、ゲーム固有アート・音・ネット通信部品・既存作品の完全再現は対象外。別の落ち物ゲームの数値・形状・回転仕様を移植しない。Boardgame.io全体はオンライン依存を持つためライブラリ導入不可とする候補、AIの考え方・ローカルreducerの研究のみ。C++・Luaの直接採用ではない。全候補の依存関係・性能・利用可否はB/02の正式確認を要する。

## 現行実コードの追加発見
- pair.mjs (0505c440cbeeca9cd465e987e908cf5e09782b95)：有効座標だけでなくphase、接地30tick・再接地8回、quickの向き・tick差1～15、deepest、soft/通常下降ピクセルではない論理tick等を持つ。盤面＋最終x/y/rだけでは到達可能性を判定できない。
- input/actions.mjs (79170965ae1610d3f9679086ad4f557c33fd977e)：InputBuffer.frameは同tickのedge、保持・blocked・direction/age、左右DAS10/ARR3、回転edge、同時のcw/ccw、soft、pauseを扱う。CPUがstepPairのboolを毎tick無制約に立てると人より速い横移動/連続回転になる。CPUにも仮想デバイスの押下/解放を通し、既存入力と同じ制約を適用する候補。
- session.mjs (5703cf2bfa6a81f74170d0f02dfd4fa47b8e50a8)：finishは即advancePairかRESULT。対戦には両盤面の確定イベント・受信キューの適用・勝敗の共通フェンスを独立させる必要があり、そのまま2つのSessionを順に呼び出すだけでは不十分。通常ルールのfinishは維持。
- random.mjs (6a725835b9cc3820fadeffed119a6ce6d24b816a)：同一seedの独立generator、開幕3色プール、以後5色。state/words getterはあるが完全スナップショット復元/複製APIはない。CPUは見えるcurrent/NEXTのみ使用、生成器の先の値を盗み見ない。星図能力候補のNEXT追加は正当な観測情報として別定義（乱数消費列を変えない方式はA/Bで確定）。
- board.mjs (65ff77c22c14981a158a5e22f0e4f537f8047d09)：通常セルは.ABCDE、単セル重力・4近傍。妨害、論理合体核の占有/質量は別モード候補で、既存表現を無条件に差し替えない。
- clock.mjs (a513a906cc45e34070c3ca8ef49d2da531c839ce)：整数マイクロ秒/60Hz。停止や長いgapを制御。両者のtick境界を同じ時計に統一、片側だけ高速進行やCPU時間切れで論理を変えない。
- rules.mjs (82873ce70c18e58cfbed5e6763b4732384242204)、score.mjs (663d1893db4dc0830306b4b83cb14a6021207575)：純粋な盤面解決＋消去得点。仮候補評価はコピー盤面、攻撃計数は通常点と分離。旧テストとデータ維持。
- contracts.mjs (417b27de492a557253ef2bf853050de0ac06dd58)：時計、入力、音等の既存境界を保持。Session分離と共通match stateは採用後の02で差分実装/検査。

## CPU方式の比較候補と判断根拠
| 方式 | 比較内容 | 注意・用途 |
| --- | --- | --- |
| 幾何的候補位置だけ評価 | 方向・列・落下/ちぎり結果を走査 | 高速。途中の壁蹴り・操作間隔・接地/再接地回避を証明しないため合法手確定には不可 |
| 状態グラフBFS＋既存入力を再生 | 仮想デバイスの押下/解放→InputBuffer→stepPair→合法LOCK。到達状態と前状態・操作列を保存 | trekhlebのBFS/queue参照。startの既訪問登録、前回訪問頂点と真の前駆を区別。時刻依存状態を省略しない |
| 優先度付き枝刈り/有限先読み | 合法経路を作った候補だけ、局面評価+見てよいNEXT、固定探索予算で比較 | tinyqueueの比較器、C++ AIの探索と評価の分離を参照。安定tie-breakとCPUの操作速度制約 |
| MCTS | 同じ合法行動列挙と局面の評価、固定iteration/深さ、別seed | Boardgame.ioはターンベース別ルール。MCTSの強さ・性能保証なし。Math.random fallbackを使わず、実測後の比較候補 |
推奨候補はBFSで合法経路を確認してから有限先読み・評価（必要に応じ優先度付き）。状態キーにはboard version、pairのx/y/r/colors、phase、quick（相対経過）、contact、recontacts、grounded、ever、deepest、lockPending、入力のheld/blocked/DAS age・edge、必要な論理tick（tick上で動く能力/相殺の有効期間）を含める。評価対象は実際に合法入力で到達できたLOCKのみ。幾何候補・途中の仮判定は候補として区別する。実行時に計画した状態と現状態が異なれば破棄し、合法な再探索あるいは自然落下。CPUでも直接盤面への書込、妨害の飛ばし、隠し乱数の閲覧、非表示NEXT利用を禁止する候補。

弱/中/強は旧候補の24/12/6tickの反応時刻比較を維持（0.40/0.20/0.10秒、最短目安）。弱は現組・短い探索、中と強は見えているNEXT、強は探索幅/深さを有利にするが未公開配列を参照しない。探索予算は処理件数で制限、壁時計時間を勝敗に混ぜない。比較用初期値例として総展開512/1024/2048、1tick当り64/128/256。強は6tickで全2048展開が終わる保証なし、最短反応時刻に有効計画がなければ安全に待ち/暫定合法手とし、リプレイの決定性を優先。これらは性能測定・強さの実測なし、採用値ではない。既存fps/minimum frame rateの基準を維持する。
評価候補：通常消去/連鎖からの攻撃、出現列の高さと孤立、近接同色群、解決後の高さ/空き、受信予告と残量、能力使用のコスト、論理合体を行って得る占有減少/次の消去可能性。係数を既存別ゲームから移植しない。各キャラ/難度に対する比較データが必要。
能力/合体の行動は通常入力と同じ列挙モデルへ分岐。ゲージ0/未満、有効期限切れ、トークン0、対象無効・隠し段・異色、先の自然消去で消滅、合体モード対象でない場合は選択肢から外す。M2候補では能力/合体予約の「行う/行わない/対象」を評価し、CPUだけ有利な即時実行や消費免除を禁止。発動/合体と通常LOCKの同時候補はルール決定順を共有。出す手はCPU入力ログで記録する。特殊能力・合体を含む完成実装そのものは存在しない（原本の汎用部品は取得済み）。

## オフライン対戦の攻撃キュー・相殺・勝敗の候補
Panel Attackの入出キュー/予告/対戦管理の分離は参考にするが、そのゲーム固有の遅延や形状・ルールの採用ではない。前回の攻撃候補B、通常色の消去質量Nと連鎖段数Kによる max(0,floor(N/4)-1)+2×max(0,K-1)、一度の波12、余りを保持の案を継承（未確定）。合体核の消去質量と物理セル数の違い、特殊能力の追加攻撃・防御、残り妨害の消去を別イベント。この新規攻撃式を既存一人用得点へ混入させない。
- P1・CPU別の盤面・現在組/NEXT・ゲージ・トークン・論理tick・入力・受信/自分の確定攻撃・勝敗フラグ。共通の試合管理が所有。双方の入力を同一tick開始時に確定する。
- 両盤面の処理から連鎖終了の確定攻撃と発動効果、既存キュー相殺、勝敗候補を集めてから、順序に依存しない共通処理。まずそれぞれの旧受信予定を自身の確定攻撃でキャンセル（最古/確定IDからFIFO、部分消費）、残った両者攻撃を相殺して新受信登録。新受信は同tick中の連鎖・盤面に割り込まず、次の安全境界以降に適用する候補。両者のキューは常に非負。新規攻撃のID、個数・時刻・所有者・対象・受信可能tickを切り分け、予告表示は論理状態から派生。
- 波12以下（残りは繰越候補）、6列に公平な独立乱数又は決定的ローテーションで配置。盤面の空き不足なら上書き/盤外は不可。溢れ時に残量保持して既存出現判定を使う案、追加で即敗北にする案を比較、決定前に実装しない。通常の色なし妨害は同色連結・通常スコア/能力ゲージに含めない候補。隣接消去の4近傍を別処理。
- 両者の決着は同tick共通フェンスで一度だけ判定。両敗北は引分候補、片側敗北は反対側勝利候補。終了瞬間の未配送攻撃は結果後に適用しない候補。通常ゲームの終了後乱数消費停止を遵守。ポーズ/復帰/再戦・相手キャラ変更では試合の2盤面とCPU入力状態を一緒に制御する。

## 追加の候補期待値（静的仕様、後続試験未実施）
前回V01–16を削除せず、CPU・対戦相互作用の境界を次の20条件で追加する。正式テストIDは後工程で決める。
| 条件 | 期待値 |
| --- | --- |
| CPU最終座標は幾何的に有効だが道中壁衝突 | 経路なしとして候補除外 |
| 回転壁蹴り、quick1/15/16tick、接地29/30、再接地7/8 | 人と同じ既存入力・境界判定 |
| CPU左右保持9/10/13tick、回転保持/新規edge | DAS10・ARR3、edge制約、両回転の扱いが同一 |
| 同一座標/向きでもphase/remaining/quick異なる | 探索キーで区別、前駆の正しい操作列 |
| 初期頂点が再出現する循環経路 | 再登録無限ループなし、合法候補だけ保存 |
| 優先度が等しい複数候補 | 固定キーで同一順位、探索順変更なし |
| 探索予算を使い切る・有効な候補なし | 非合法な強制配置なし、自然落下/再計画 |
| 自然落下で計画スナップショット不一致 | 古い入力列を破棄、再妥当性確認 |
| CPUと人の同seed/同入力を比較 | 盤面、消去、得点、能力/合体、乱数語数一致 |
| NEXT条件、星図未発動/発動 | 見える配列だけ評価、乱数消費列は不変 |
| 能力ゲージ不足/満タン、受信予定0/あり | 同じ発動条件、合法成立時のみ消費 |
| 合体トークン無効/有効、対象が先に消滅 | 人と同じ不発動・消費無し又は合法合体 |
| 合体核2＋核2の通常消去 | 前回候補では質量4/物理2、正しい攻撃候補N |
| A/B新攻撃5/3・旧受信0、順序反転 | B受信2、A0、順序に非依存 |
| A攻撃5・旧受信7 | 受信旧残2、B新受信0、負数0 |
| 受信17・上限12・十分な空き | 12適用、5繰越、予告一致 |
| 同tick双方確定と新受信 | 次の安全境界以降、新規割込なし |
| 複数攻撃、満杯/隠し段・終了 | 上書き/範囲外なし、採用した敗北/残量規則と一致 |
| 同tick両敗北、片側敗北、再戦 | 決着1回、旧データの漏れ0 |
| 停止、切断、設定変更、CPU探索中に再戦 | 両者時計停止、予約/入力/探索の残留無し、同seed再現 |

## 残る01-Aの確定条件
現在の追加原本265点はユーザー追加要件の能力/論理合体、キャラ選択/タイトル/視覚接続/背景、CPU/攻撃/再現の根拠を実物で増強した。原本の量を01合格の代替にせず、最終仕様・全採用機能の対応・依存/上流テスト・素材/全画面設計はロードマップ通り確認。01-Aの残る17候補と具体ルール・キャラ・世界観・難度/モード値はユーザー判断待ち（採用/不採用の無断確定はしない）。01-Bの正式採用・実改変・製品検査は未実施、02/03停止。
