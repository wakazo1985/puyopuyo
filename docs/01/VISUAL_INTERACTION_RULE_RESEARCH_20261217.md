# 01-A｜キャラ選択・反応、タイトル演出、視覚接続、背景レイヤーの実コード根拠（2026-12-17）
位置：01-A「ルール・モード・ゲーム進行の仕様収集」。A-F04/05/06/07/08/09/19は既存必須、A-F18/20/28等は未承認候補。A-F17特殊能力/A-F32論理合体は前回取得・別仕様を継承。オンライン対象外。製品の作成・改変・実行、素材制作、01-Bの採用確定は行わない。

## 取得結果
[原本・固定コミット・ライセンス・依存・テスト一覧](third_party/visual-interaction-rule-research/MANIFEST.json)。6独立リポジトリの98ファイルを原本のまま保存。非テストコード54、上流テスト/補助/データ19、ライセンス全文6、設定・型・文書19。合計約1.68MB（上流tree sizeの合計1,678,099 byte、配布容量ではない）。上流とGitHub保存後tree SHA98/98一致、manifest全文一致、収集前既存964/964不変。保存コミット c4b5c98e2baf7c013a847eac4c33301701c86872。
前回の能力・論理合体50原本と合わせ、新範囲の追加収集148点（研究用、採用決定数ではない）。旧third_partyの482関連ファイルと既存製品は維持。

| 独立リポジトリ/固定版 | 原本数 | 原本で確認した動作・上流資料 | 適用と限界 |
| --- | ---: | --- | --- |
| [tweenjs/tween.js](https://github.com/tweenjs/tween.js/tree/09f2a635d7021d4f0c6be50a182ebc5be79ee2ba)・package.json 25.0.0 (固定コミットソース。公開npm版との同一性は未検査) | 21 | タイトルタイムライン、ロゴ緩急、ピースの伸縮/弾み、停止/再入場、画面切替。src/tests.ts and runner: stop, pause/resume, group/timeline not restart stopped tweens, repeat and yoyo; not executed | client rendering candidate; feed visual time explicitly; no change to game tick, no animation blocking UI。MIT; Robert Penner easing copyright retained; metadata NOASSERTION but original LICENSE and package license MIT verified |
| [straker/kontra](https://github.com/straker/kontra/tree/a449fcdf3b1060c35a7cfd0e897e31c0a0e36a48)・10.0.2 | 29 | キャラクターSpriteSheet/Animation、独立コピー、Scene.show/hide、描画順/イベント、背景とUIの描画層。saved unit/integration test definitions cover sprite animation clone, frame corruption, scene/show/hide/game loop, grid and events; not run | reference/partial candidate only; keep current canvas and DOM, no wholesale engine replacement。MIT |
| [syropian/autotile](https://github.com/syropian/autotile/tree/dfaa49e1947cffb48abd1ee5b39b8d0d64dd5404)・1.0.1 | 12 | 色別4方向16マスク・接続画像の決定、同グループのみ連結・局所更新・画像不足の処理。test/autotile.test.ts: 16 masks, group by pathType, missing theme policy, idempotent, local edits, no input mutation; 17 it definitions | strong candidate; group key=color, visible fixed cells only; code never writes game rules, upstream path art not reused。MIT |
| [jakelazaroff/roving-tabindex](https://github.com/jakelazaroff/roving-tabindex/tree/d48757107513b8a1f7dc591c9fab07a318941494)・0.3.3 | 6 | 複数キャラ選択の2Dフォーカス、押下とフォーカス分離、無効項目スキップ。roving-tabindex.test.js: row/column, skips disabled, wrap, focus mutation; not executed | candidate; use existing bindMenu and pad mapping, avoid duplicate key input; test keyboard, pad, mouse and cancel separately。MIT |
| [d3/d3-contour](https://github.com/d3/d3-contour/tree/6e2fa9cd2eaa064ac44a671961d4a375373e5469)・4.0.3 | 14 | スカラー場から補間付き輪郭生成。ゼリー状輪郭/スムーズな接続表現の比較。test/contours-test.js: empty polygon, simple polygon, smoothing switch, thresholds; not run | reference/candidate for optional visual contour only; diagonal bridges between distinct logical groups and masking user art must be prevented; not logical fusion。ISC |
| [nrkn/object-fit-math](https://github.com/nrkn/object-fit-math/tree/e334ec3576e0c2a54b7826c4990454576aa93dbb)・1.0.0 | 16 | 背景のcover/contain・トリミング座標・アンカー、画像差替プレビュー。src/test/index.ts checks exact x/y/width/height; original fixtures.json 2,880 entries; no test execution | candidate compare existing fitToBounds (contain), use cover only for background; portraits/board/piece stay contain; no changing user images。MIT |

調査は英語の複数の異なる検索軸で、bitmask/4-neighbor/autotile、tween/timeline/repeat/stop、canvas sprite/sprite sheet/scene layering、roving tabindex grid/keyboard、contain cover rectangle fit、marching squares/smooth contour を独立探索。公式プログラムの実ファイルとテストを照合した。補足根拠：[MDN キー操作](https://developer.mozilla.org/en-US/docs/Web/Accessibility/Guides/Keyboard-navigable_JavaScript_widgets)、[Kontra Animation API](https://straker.github.io/kontra/api/animation)、[Microsoft XAG 117](https://learn.microsoft.com/en-us/xbox/accessibility/xbox-accessibility-guidelines/117)（既存の動作停止・表示軽減要件）。 
権利：6本分のLICENSE全文を保存（5 MIT、1 ISC）。Tween.jsはGitHub自動判定NOASSERTIONだが package.jsonと実LICENSEのMITおよびRobert Pennerの権利表示を確認。Kontraは選択部品と必要な内部参照を保存したがライブラリ全体の配布ビルド/テスト素材・全依存は含まない。d3-contourのd3-arrayは未収集。SyropianはTSから既存ESMへの接続条件を要検査。Roving tabindexはDOM操作のみでパッド同期なし。object-fit-mathの原本fixture 2,880件をJSONとして数え、試験自身は未実行。これらの採用・実機動作・性能合格は01-B/02で別途判断。

## 現行製品との静的照合
| 現行コード（固定SHA） | 実際の現在 | 候補の利用位置と保持条件 |
| --- | --- | --- |
| render/board.mjs aac0e59888b1e22ac9f824a528644bed111602de | セル単独のPNG containまたは楕円、記号、隠し段除外、DPRと消去/重力 | 固定可視セル用4近傍マスクを描画に追加、画像/シンボル/ゴースト維持。マスクで論理を変えない |
| render/effects.mjs 679a98279a976261e055697d7b5dba71548987af | 12tick消去、6tick/マス重力、軽減、全消し表示 | 効果用の時間軸だけを補間。既存tick基準維持 |
| render/fitToBounds.mjs 4ac75563c7869050513289d8f48c21ee4f1ddeb6 | 画像枠への縮小・contain | 背景cover計算を独立する場合に比較。ユーザー画像・立ち絵の比率維持 |
| ui/screens.mjs 8849c8ae1b52d6bfe3c4c7577a62757027ec4c37 | TITLE固定見出しと四ボタン、一盤面のPLAY、既存設定 | TITLE表示と選択導線を新規要求に合わせて差分、既存操作/設定を壊さない |
| ui/navigation.mjs fd5a0c3ff02083b5c86aee367f3bfe8e3dca81ce | 候補列挙・一次元前後移動・初期focus | 2Dキャラ選択グリッド候補。キー/パッド/マウスが同一選択モデルを更新 |
| ui/flow.mjs 0c148af8ffdecb24367d64c7c5dc0bee95425865 | 既存画面遷移テーブル | モード/キャラ選択/対戦/結果の表示状態とトリガーに対応、旧導線維持 |
| style.css fa65fbcc1253688854d4e824995c80f8f9c865ae | 暗色固定、簡素なタイトル、軽減CSS、現行盤面 | 全画面の背景レイヤー、独自アート/UIの余白対比。48pxボタン/視認性/倍率を維持 |
| main.mjs 962e7cca610c5acc05529fbbb1dc4c6ead82044d | requestAnimationFrame、pad poll、設定/音/軽減処理 | 独立visual clockとScene進入/再入場/解放。入力受付タイミング・ゲーム論理tickを維持 |
| input/actions.mjs 79170965ae1610d3f9679086ad4f557c33fd977e | menu previous/next/confirm/back、game移動/回転等 | 選択の軸方向を既存割当/文脈と照合、ゲーム動作中に漏らさない。勝手に変更しない |
| storage/schema.mjs 7c15d544e09fd4b397c85f8cb523fa333ce73a1e | version1、既存reducedMotion、記録/設定、64MiB | 動き軽減を全視覚場面に共通化。前回キャラ/背景設定は採否確定まで保存スキーマ追加しない |

## 視覚ルール候補の具体化（基本ルール不変、数値は未承認）
### 1. タイトル演出
既存 [採否・仕様具体化案](SCOPE_DECISION_PROPOSAL_20261217.md) の候補時間を保持。TweenのTimeline/Group/stop、KontraのScene.show/hideやイベントの実コードを参照。
- 0〜0.25秒：背景遠景・中景レイヤーが現れる。0.25〜0.9秒：ロゴ。0.4〜1.5秒：独自色粒の移動と合流。0.8〜2.0秒：キャラ立ち絵の登場。メニューはTITLEに入った時点から表示・操作可能。入力を遅延させない。
- シーンに固有のトークンを持ち、enterで一度だけ開始、leaveでイベント/tween/音を解除。演出途中で決定/戻る/設定へ移動しても二重開始しない。復帰時は一回初期化。フォーカス喪失・明示ポーズ・軽減で停止/静止、音量と音許諾は既存設定に従う。
- 待機時の小さな背景・色粒・キャラループ（以前の8秒周期候補）と静止代替を比較。観戦デモの採否は未決定。タイトルのモチーフ・配置・台詞・音楽は他作品から複製しない。世界観3候補に従う。
- Tweenは既存の描画用時刻を明示的に渡す候補（ゲームseedや論理stateに書かない）。CSSアニメを使う候補との比較：CSSは単純なロゴ/背景の遷移軽量化、Tweenは異なる素材/Canvasイベントの時系列管理。混在時は単一の終了/取消管理が必要。最終採否はB/D。

### 2. キャラ選択と個性
既存6仮キャラクターCH01～06と6×8反応候補を保持。P1とCPUの選択フォーカス、未確定選択、確定IDは分離。3列×2行または2列×3行（画面幅との比較）で上下左右、確定、戻る、無効項目のスキップを定義する候補。フォーカス移動だけでは確定・音声多重再生をしない。画像/プロフィール/能力説明を同IDで更新し、開始後はキャラID固定。2人のキャラID・演出・能力・CPU戦術を混同しない。同キャラ選択可否/ランダム/前回選択/ロックは既存候補の採否を待つ。表示はキー・パッド・マウス全て同じ状態に反映する。
反応イベント候補：選択、待機、開始、連鎖、被弾、危機、勝利、敗北。能力発動・合体イベントもA-F17/32に連携し、同時発生は優先反応（勝敗＞能力＞被弾/危機＞連鎖＞開始＞待機の比較案）、一度だけ出力、終了後待機。連鎖回数や攻撃量はキャラの見た目で変更しない。能力視覚化は前回の発動仕様に従う。Kontraのsprite animation cloneの上流試験が示す状態独立をP1/CPU同一画像の場合も求める。勝敗表示を遅延しない。

### 3. 視覚的同色接続・伸縮
論理セルの合体（A-F32）とは別。既存グリッドの表示専用読み取り、北=1/東=2/南=4/西=8、同色かつ可視・固定セル同士のみでmask。上下左右のbit組を5色×16=80ケースで確認する。描画側が論理配列を変更したり、斜め・異色・隠し段・妨害・移動途中の投影座標で誤接続したりしない。
| mask | 接続向き | 表示候補 |
| --- | --- | --- |
| 0 | なし | 孤立 |
| 1 | N | 1方向 |
| 2 | E | 1方向 |
| 3 | N+E | 該当方向の接続のみ |
| 4 | S | 1方向 |
| 5 | N+S | 該当方向の接続のみ |
| 6 | E+S | 該当方向の接続のみ |
| 7 | N+E+S | 該当方向の接続のみ |
| 8 | W | 1方向 |
| 9 | N+W | 該当方向の接続のみ |
| 10 | E+W | 該当方向の接続のみ |
| 11 | N+E+W | 該当方向の接続のみ |
| 12 | S+W | 該当方向の接続のみ |
| 13 | N+S+W | 該当方向の接続のみ |
| 14 | E+S+W | 該当方向の接続のみ |
| 15 | N+E+S+W | 四方向 |
| 比較候補 | 画像差替と演出 | リスク |
| --- | --- | --- |
| 5色×16状態のアトラス | 形状をデザインで完全管理、同色見た目一貫 | 既存5画像だけを差替えても80状態が揃わない。個別素材増加、ユーザー画像の権利 |
| 既存5色PNGを核として、方向別の汎用接続パーツ/輪郭を重ねる | 5画像枠を維持、色とマスクに応じ動的変化。Syropianのbitmaskを参考 | 透明/細長い画像や縁・質感と接続部に段差が生じる。輪郭と記号の視認性、カスタム画像を原形として維持 |
| 閾値輪郭・スカラー場をグループ別に描画 | 輪郭を滑らかに変形できる。d3-contourの描画参考 | 計算/メモリ/斜めの誤接続、カスタム画像が隠れる危険。別グループを混ぜない、描画範囲をclip。依存未収集 |
比較推奨は第2案（差替画像の5枠、論理盤面、DPRを保全）、高品質の標準外観は第1/3案との比較をC/Dで行う。数値や素材は未承認。接地時の小さな伸縮→復元・接続変化を視覚フェンスで管理する。接地候補90ms伸縮（縦0.85/横1.15）、120ms復元（横縦1.0）。既存消去12tickと重力6tick/マスは変更しない。最新スナップショット優先、連鎖中は前のTweenが残らない。動くセルと消去対象の扱いを固定直前/直後で区別し、相互接続の片側だけ残る描画を防止。軽減は変形停止して同一論理時刻に判定結果を表示。合体核の質量/形状ルールは前回01-A資料で比較・採否待ち。

### 4. 背景レイヤーと画面サイズ
既存の全背景8画面群（起動/タイトル、メニュー、キャラ選択、対戦準備/プレイ、結果、ポーズ/障害回復、設定、説明等）と3世界観候補を維持。背景遠景・中景・前景（UI外側）、盤面内の固定レイヤー、キャラ、効果、操作UIを独立。背景とキャラの独自デザインは01-C/Dで素材・構図を決定する。三方向の資料だけで完成としない。
- cover：画像の比率を崩さず利用領域を埋める（背景用）。contain：画像全体が見える（ピース、キャラの全身、差替プレビュー）。アンカーをデザイン仕様に持たせる候補。object-fit-mathの原本テストfixture 2,880件。上流の1例：親320×240、子90×160、contain・中央は135×240、x92.5/y0。新たな例：親1600×900、子1920×1080のcoverは1600×900、親1024×768なら1365.333...×768、中央x=-170.666.../y0。計算上の期待値であり描画検査未実施。
- 背景の大きな動き/光はHUD・盤面・文字の外へ。視認性基準：既存の平均55fps以上/p95≤25ms、セル20px以上、通常文字4.5:1/境界3:1、ボタン48px、増分メモリ512MiB、内容物32MiB/初回3MiB、カスタム64MiBを無断変更しない。二盤面レイアウト, 文字拡大, DPI, 縦横比, トリミング安全域, 画像不足/読み込み失敗, 無音/停止時を後続で評価。
- 背景の差替、ステージ選択、キャラテーマ保存（A-F20）は採否未確定。必須の全画面の完成背景を仮グラデーションで置き換えない。背景原本/許諾、自作/生成/画像仕様・素材量・サイズはC/Dで確定。

## 後続工程で用いる候補検査条件（試験未実施）
| 検査領域 | 入力/条件 | 期待値 |
| --- | --- | --- |
| VT-01候補 タイトル | 初回enter、ロゴ/粒子/背景/キャラ登場、決定を0/0.9/2秒時に行う | 即操作可能、1回遷移、演出残留0 |
| VT-02候補 | 途中設定→戻る、タイトル再入場10回、停止→復帰 | タイムライン・イベント・音二重登録0、正しい静止状態 |
| VT-03候補 | 軽減オン、無音、フォーカス喪失 | 読める静止画、操作可能、ゲームseed未消費 |
| VT-04候補 | 6候補×2Dグリッド、各方向・末端・無効/欠損 | 行列のフォーカス決定、誤選択なし |
| VT-05候補 | P1/CPUカーソル、キー/パッド/マウス/取消/連打/機器切断 | 各IDの確定結果だけ反映、既存切断安全処理・入力重複なし |
| VT-06候補 | 各キャラ×8既存反応＝48組 | キャラ固有画像/動作の対応、同一素材でも状態独立、余計なルール変化なし |
| VT-07候補 | 能力、連鎖、被弾、勝敗が同時、無音/軽減 | 合意した優先反応、勝敗/連鎖/能力数値が一致、残留なし |
| VT-08候補 | 5色×16mask＝80組 | 同色の指定方向だけ接続、各向きと記号識別 |
| VT-09候補 | 隠し段、斜め、敵色・妨害、壁際、孤立セル | 誤接続0 |
| VT-10候補 | 固定→変形復元→消去→ちぎり/重力→再接続 | 最新状態のmask、片側接続/ゴースト/移動セル誤描画なし、論理tick一致 |
| VT-11候補 | 正方形・細長い・透過PNGユーザー差替; 欠損 | 核画像を維持、画像ストレッチなし、標準代替と記号表示 |
| VT-12候補 | 16:9/4:3/ウルトラワイド/調整・DPR/文字拡大 | 画面背景を比率維持、重要要素の安全域、枠とHUDの重複なし |
| VT-13候補 | 2,880上流fit fixture（後続実行） | source/期待値一致、失敗も計測。カスタム例は別に検証 |
| VT-14候補 | 8画面群の背景と明暗、全キャラ・背景組合せ | 同一アート方向、操作と盤面可読性、軽減/静止可 |
| VT-15候補 | 2盤面・重い背景素材・反応/粒子連続 | 既存fps/メモリ/読み込み基準を満たす。計測できない場合未合格 |
| VT-16候補 | 同seed/入力、演出と背景の設定差 | ゲーム論理・得点・勝敗・能力/合体結果が完全同一 |
番号は説明用の候補識別で新しい工程番号/正式テストIDではない。既存54テストおよび既存品質・素材基準は維持。正式検査と対応表はAの採否後、Eまでに定義する。

## 次の未解消領域
今回の保存はA内の仕様・技術根拠。ソース原本を実際に保存し、適用先・非採用リスクを明示した。CPU合法入力探索・対戦キュー/相殺の原本不足、残り17候補の採否、具体ルール/値/世界観/素材、依存の採用判定は未解消。次の調査でCPU・対戦管理のコード根拠を拡張。01-A未合格、Bの正式採用工程に進まず、02/03停止。ユーザー指示のオンライン除外、固有能力・論理合体必須は維持。
