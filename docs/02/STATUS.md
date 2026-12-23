# 工程02｜制作・検証の進捗（現行範囲）

**2026-12-22 JST 現行判定：01-A〜G資料16/16再合格。02は現行13工程の再評価・差分制作を02-Aから開始可能（未着手、0/13現行合格）。**
正本：[ROADMAP_02.md](../../ROADMAP_02.md)、[01-G監査](../01/roadmap-20261222/CLOSURE_AUDIT.json)、[実行責任表](../01/roadmap-20261222/STAGES.json)。旧一人用の実装・旧CI・旧02-K等の合格履歴は消さず、最新版の採用範囲の合格に流用しない。

**現在の作業位置：02-A｜01引継ぎ・技術/素材基盤の固定。** 具体作業：固定版・依存・権利・既存ソース/試験証拠と01の93要件/86群/491素材・画面仕様を再現可能な基準へ固定、実ビルド・起動・スモーク検査。今回01-Gでは製品・検査コード・CIは変更せず、製品試験0、Win11物理試験0。実作業は未開始、後続工程・03停止。旧Lの途中失敗/物理端末未検査は履歴保持。

**2026-12-22 ユーザー明示の画像制作：** [タイトル・キャラクター選択・CPU対戦のPNG3枚](visual-preview-20261222/README.md)をImageGenで作成。既存B方向・キャラとD図面を参照したデザイン見本。02-D/E/K実装や合格とはしない。生成上の盤面升目/核表示の差はREADMEに明記。02-Aの状態および本体・CI・検査・ロードマップ不変。

**2026-12-22 ユーザー指摘による画像修正：** [ギャグ寄りのタイトル・キャラ選択・CPU対戦（PNG3枚）](visual-preview-comedy-20261222/README.md)を作成。前回案は履歴保持、プレイ画面下部の操作案内削除、ゲーム名未確定につきロゴなし。合体・盤面の仕様差はREADMEに記録。採用未確定、実装・検査対象外。02-A・現行合格数・製品コード・CIは変更なし。


**2026-12-22 ビジュアル方向の採用・名称/ロゴ案：** ユーザーの「これで」に基づき、ギャグ寄り3画面の方向を採用。タイトルロゴについて追加要望を受け、[「タネまみれ！」のロゴ入りタイトル画面](visual-preview-comedy-20261222/title-with-logo.png)を作成。名称・ロゴは最終確認前、実装・合格扱いなし。02-A未着手、現行0/13、製品コード・CI・ロードマップは不変。


**2026-12-23 ユーザー指定のゲーム名：ぶよぶよ。** [現行タイトル画面](visual-preview-comedy-20261222/title-buyobuyo.png)にロゴを変更し、AGENTS.mdにも正式なユーザー指定を登録。旧タイトル案は履歴保持。ギャグ寄りの3画面デザイン方向を維持。商標確認、製品組み込み、製品試験は未実施。現行02-A未着手・0/13、製品コード・CI・ロードマップ不変。


**2026-12-23 クイック開始削除（ユーザー指定）：** [4項目タイトル画像](visual-preview-comedy-20261222/title-buyobuyo-four-menu.png)制作、[現行設計/QA/工程差分](../01/title-revision-20261223/README.md)に反映。静的検査192状態709辺29経路252矩形、エラー0。正常開始・前回キャラ・再戦維持、旧01の資料・検査証拠を保存。製品実装/試験0、02-A未着手、現行02 0/13。


**2026-12-23 ユーザー指定の不足素材補完：** [原画・個別候補素材・ソースコード・検査結果](asset-collection-20261223/README.md)を保存。個別PNG193点、イベント別OGG18点（既存CC0原本）、80/80マスク方向一致。声72件はエンジン取得/起動不可で0WAV、正式解像度/ポム境界/背景21独立層/実機検査残。02-A未着手、現行0/13維持。本体・CI・ロードマップ変更なし。

**2026-12-23 音声不足補完：** [VOICEVOX Nemo 72WAV・生成/検査コード](asset-collection-20261223/audio/NEMO_PRODUCTION.md)。指定6話者・72台詞一致、runner実生成・無音検査72/72、製品CI変更なし。素材の聴感と実機統合は未検査、02-A未着手、0/13維持。

**2026-12-23 素材補完（続）：** [新規原画19点・実出力PNG101点・独立検査](asset-collection-20261223/upgrade-20261223/README.md)を保存。キャラ72点・背景21層・8合成/タイトル、ポム原画6コマ境界修正。旧反応54点は拡大のみ、ネイティブ高精細再制作・製品組込・Win11聴感/実機検査は残る。02-A未着手、現行0/13維持。

**2026-12-23 独立検査追補：** [候補素材読み込み・合成・音声検査結果](asset-collection-20261223/upgrade-20261223/browser-verification.json)：Chromiumで候補PNG214点・7ステージ合成・既存描画13フレーム・音声90点。さらに接続マスク640対の不透明端重なり検査を実行。実ゲーム新仕様・Win11物理・聴感は未検査、正式02 0/13不変。

**2026-12-23 再制作・音声独立認識（途中）：** [新規原画13点と制作コード](asset-collection-20261223/HIRES_PRODUCTION_20261223.md)、[72音声の独立ASR](asset-collection-20261223/audio/voice-asr-screening.json)（台詞のヒントなしで49点一致、23点は再確認対象。認識違い＝発音不良とは断定しない）。正式02-A開始前の素材補完、現行0/13不変。

**2026-12-23 素材補完追補：** [12新規キャラポーズ](asset-collection-20261223/hires-reactions-20261223/verification.json)、[8新規背景層](asset-collection-20261223/hires-backgrounds-20261223/verification.json)原画と書出しを保存。連鎖6・能力6は1254×1254ネイティブ、遠景7・共通中景1は1672×941ネイティブ。PNG20点の寸法/透過/境界検査を実行。残りキャラ48/60、背景13/21の新規原画未作成。ASR二次照合の通算61/72一致、11は要確認。02-A未着手、現行0/13不変。

---

## 旧進捗・旧一人用範囲の履歴（現行合格ではない）

# 工程02｜制作・検証の進捗

**2026-12-17 現行判定：02制作・進行保留。01-A「ルール・モード・ゲーム進行の仕様収集」を再開する。** キャラクター選択・CPU対戦が旧範囲で不採用/未登録だったため、01の16/16を現行合格から取り下げる。[ROADMAP_01](../../ROADMAP_01.md)・[01 STATUS](../01/STATUS.md)を優先。02-Lまでの旧実装・CI・物理未検査などの証拠は以下に保持し、01-G再確定後、影響差分の制作・全回帰を既存工程順に実施する。旧02-Kの対戦/AI不存在合格は現行には適用しない。02/03の実装・完了扱いは01再合格まで禁止。

## 旧一人用範囲の履歴（旧最新判定は現行判定ではない）

現在の作業位置：**02-L｜横断テスト・不具合修正・回帰検証（02-K合格、11/13合格）**。

**02-L Windows exeリアルタイム検査のランナー修正（2026-12-17 JST）：** [run 50000413474](https://github.com/wakazo1985/puyopuyo/actions/runs/50000413474) package SUCCESS・既存起動/保存/38枠/模擬パッドSUCCESS、新規リアルタイム5検査FAIL（job 154125519181）。連鎖/信号/BGMは検査用ボタン生成されず待機Timeout、入力はevaluate結果undefined、BGM遷移はstring predicateのevaluateがCSPで拒否。固定既存JSリテラルをNode側で関数オブジェクトに変換しPlaywrightへ渡し、waitForFunctionも関数指定に修正。関数8/8のソース完全一致・型・引数転送のローカル試験、既存IIFE1/1・JS構文合格。製品コード/CSP/閾値変更0。失敗はランナー実行不備で、音声/応答の計測自体は未成立。新CIで再検査する。物理未検査、11/13維持。[失敗実ログと処置](test-results/02-L_WINDOWS_REALTIME_RUNNER_REPAIR_20261217.json)。

**02-L Windows exe追加検査合格・リアルタイム検査拡張（2026-12-17 JST）：** [run 49999138188](https://github.com/wakazo1985/puyopuyo/actions/runs/49999138188) Windows job 154121400316 SUCCESS。38素材読み込み・一括保存・実プロセス再起動後SHA照合38/38、個別取消/置換/初期化114/114、不正4/4、Gamepad API注入のメニュー4/4・ゲーム6/6、割当復元・切断/中立/明示再開PASS、error/外部要求/送信/socket 0。[検査用ZIP（1日保持・未署名）](https://github.com/wakazo1985/puyopuyo/actions/runs/49999138188/artifacts/17089039913)。既存F/G/JのJS測定処理9個をPython ASTでそのまま抽出し、実exe上で連鎖19×5（95件、p95≤80ms/max≤150ms）、19段デジタル・HTML5出力、操作200件（既存閾値）、BGM遷移と2曲各2周を検査するCIを追加。BGMの監視AudioWorkletだけ使い捨て検査文書でCSPを一時回避し、製品CSP・遷移検査は変更なし。抽出9/9・JS構文・YAML合格、新CI結果待ち。物理コントローラー/PC/聴感・音声同期/性能NOT_RUN、02-L未合格、11/13。[証拠](test-results/02-L_WINDOWS_ACCEPTANCE_20261217.json)。

**02-L Windows実行ファイル起動・保存検査合格／追加総合検証（2026-12-17 JST）：** [run 49998058173](https://github.com/wakazo1985/puyopuyo/actions/runs/49998058173) 両job SUCCESS。Windows実exe検査6/6：安全な起動、標準画像/音源/範囲応答、実設定・PNG Blob保存、exe再起動復元、ゲーム開始/キー/音声有効化/ポーズ、Gamepad API存在・外部送信/rendererエラー0。パッケージ106/106ファイルSHA一致、18,887,654 bytes、[検査用ZIP](https://github.com/wakazo1985/puyopuyo/actions/runs/49998058173/artifacts/17088484600) 178,401,214 bytes（正式配布なし、1日保持）。前回の起動検査FAIL解消。既存storage_acceptance.py/gamepad.pyのUI経路・原本・判定を参照した実exe追加検査を実装：38枠全batch/実DB再起動SHA・個別取消/置換/初期化114件・不正4件、模擬パッド設定/10操作/切断・中立復帰。JS構文・YAML合格、追加実検査は新CI。実物Windows11/パッド/音声/性能NOT_RUN、54件の物理/総合判定未完。02-L未合格、11/13。[実検査証拠](test-results/02-L_WINDOWS_EXE_SMOKE_PASS_20261217.json)。

**02-L Windows exe初回生成成功・起動検査待ち条件修正（2026-12-17 JST）：** [run 49997541570](https://github.com/wakazo1985/puyopuyo/actions/runs/49997541570) package job 154115674776 SUCCESS、ChainPuzzle.exe SHA256 73db51b76bbe79b524a020093842457e6725bae7c1a46e09e983f7a3eea4dbd4、ゲーム106ファイル・18,887,654 bytesすべてdist一致、Electron/Chromium通知同梱。検査用artifact [17089102934](https://github.com/wakazo1985/puyopuyo/actions/runs/49997541570/artifacts/17089102934) 178,401,214 bytes、正式公開なし。Windows job 154116169729：exe起動後に空の保存通知のVISIBLE待ち30秒Timeout、保存状態・実エラーは旧ログ未記録のため厳密原因未確定。既存storage_ui.pyのdata-loaded=true ATTACHED→data-ready=true検証へ合わせ、失敗時に実ページ状態・console/request/pageerrorを出力。検査条件緩和なし、製品コード変更0、JS構文PASS。新CIにて実Windows検査継続、02-L未合格、11/13。

**02-L 現行対象変更・Windows exe実装（2026-12-17 JST）：** ユーザー確認でWindows11 x64デスクトップを採用。外部ブラウザ/Safari/WebKit/Mac/Pagesを除外。旧run [49994055065](https://github.com/wakazo1985/puyopuyo/actions/runs/49994055065) WebKit23/24・同期波形87/95 FAILは履歴保持、Firefox24/24、Chromium [49994055416](https://github.com/wakazo1985/puyopuyo/actions/runs/49994055416) SUCCESS。既存src/dist変更0、Electron45.8.0/Packager20.3.1の固定Windows exeホスト・同梱照合・安全なローカルscheme・Windows runner実exeスモークを実装。Node v24.24.0 ローカル単体3/3、JS構文3/3、YAML/shell合格。新CIで実exe生成・起動/保存再起動を検査、物理PC/パッド/音声/性能はNOT_RUN。ゲーム機能・54テストID・閾値維持、02-L未合格、11/13。正式配布は03。 [現行仕様・根拠](WINDOWS_DESKTOP_TARGET.md)。

**02-L 横断再検査・音源照合修正（2026-12-17 JST）：** [run 49991202609](https://github.com/wakazo1985/puyopuyo/actions/runs/49991202609) Firefox24/24、WebKit23/24（計47/48）、Chromium [49991202667](https://github.com/wakazo1985/puyopuyo/actions/runs/49991202667) 全回帰SUCCESS。前回の録音範囲エラー解消（2066 packets、313156 samples、描画全域をカバー）、WebKit SE同期はPARARA-1の連鎖3でscore0.562073<0.60。旧録音破棄のため相関低下の厳密な原因は未確定。01収集原本19/19 SHA一致、8kHz解析で連鎖3冒頭50ms RMS561.7 vs 最大50ms RMS2301.7、連鎖4は127.7 vs 5543.6。仮想sinkと同じ48kHz stereo/s16leの直接PCM取得・150ms（短い素材は全長）先頭波形照合へ変更、SciPy正規化相関を使用し0.60、95件、p95≤80ms/max≤150msを維持。全95件の結果と先頭3不合格のPCM/PTSをログ保存し、タイムスタンプはnative PTSのみ。合成95/95、固定原本からの標準音源合成95/95（40ms、最大40.00025ms）、異種波形/無音/範囲不足/破損拒否、Python2/2 YAML・shell6/6。実機・実録音合格ではない。実ブラウザ再検査を新CIで実行。11/13、02-L未合格。[証拠](test-results/02-L_NATIVE_MATCH_REPAIR_20261217.json)。

**02-L 横断再検査・残り1件（2026-12-17 JST）：** [run 49988535539](https://github.com/wakazo1985/puyopuyo/actions/runs/49988535539) Firefox24/24、WebKit23/24、計47/48合格。BGMミュート実サンプル2176 frames/peak0/master gain0、WAV・HTML5共にPASS。Chromium [49988535501](https://github.com/wakazo1985/puyopuyo/actions/runs/49988535501) unit302/302・全回帰PASS。WebKit残りSE同期：実録音が必要なdraw時刻範囲をカバーせず照合前に失敗（旧ログに範囲数値なく、muxer時刻移動と録音開始遅延は未判別）。仮想出力へゼロPCMを供給し、ffprobe Pulse demuxerの実PCM＋native absolute PTS直接取得、実400ms pre-roll検証後にブラウザ起動・650ms post-roll・全時刻範囲/packet連続性照合に修正。波形95件・p95≤80ms/max≤150ms維持、無音は照合不合格。合成PCM 500 packets・256000 samples一致、95件40ms・範囲不足2件/無音/破損拒否を実検査、Python2/2・YAML/shell合格。実Pulseは新CIで確認。11/13、L未合格。[最新失敗・修正証拠](test-results/02-L_PULSE_CAPTURE_RANGE_REPAIR_20261217.json)。

**02-L 横断再検査・残り2件の修正（2026-12-17 JST）：** [run 49985630000](https://github.com/wakazo1985/puyopuyo/actions/runs/49985630000) Firefox24/24、WebKit22/24、計46/48合格。通常WebKit Blob保存5件回復、ephemeral実拒否・旧値維持とプレイ継続PASS。Chromium全回帰 [49985630004](https://github.com/wakazo1985/puyopuyo/actions/runs/49985630004) SUCCESS。残りWebKit SE同期・BGMミュート。Playwright1.57.0 WebKit26.0固定上流 `486de399…` のGStreamer音声時刻二重加算を原典照合・回帰ログで確認。測定時刻の単純補正は最大291msで不合格のため採用しない。実PulseAudio monitor PCM/PTSと標準SE波形を独立照合する診断を追加（95/95、p95≤80ms/max≤150msを維持、raw失敗値保持）。BGMは既存AudioWorklet方式で新規2048フレーム以上・peak≤.0001・master gain0を検査し旧analyser値も記録。構文Python3/3、JS5/5、YAML/shell、合成PCM95件の40ms再計測・無音拒否PASS。物理実測ではない。実録音・ブラウザ再検査は新CI、11/13維持。[実行証拠と原典](test-results/02-L_AUDIO_CLOCK_REPAIR_20261217.json)。

**02-L 横断検査初回FAIL・修正（2026-12-17 JST）：** [run 49982857061](https://github.com/wakazo1985/puyopuyo/actions/runs/49982857061) Firefox13/23、WebKit17/23、計30/46合格・16不合格。Chromium全回帰 [49982857085](https://github.com/wakazo1985/puyopuyo/actions/runs/49982857085) SUCCESS。Firefox音声解除/試聴9件、導線1件、WebKit native IDB Blob保存関連5件とSE同期1件。実ログWebKit UnknownError（Blob/File）、既存persistent保存検査成功。通常プロファイルに保存関連5本を切替（Blob仕様・上述検査条件維持）、プライベートDB実挙動/拒否時UI復旧検査を別途追加、LinuxにPulseAudio仮想出力追加（実機ではない）、SEのraw clock計測・導線失敗ログ追加。測定閾値/既存テスト削減なし。構文Python10/10、JS/YAML/shell、profile mock合格。新CIで実検査、原因仮説の確定・実修正有効性・物理検査は未確定。11/13維持。[実ログ抜粋と修正](test-results/02-L_CROSS_ENGINE_FAILURE_20261217.json)。

**02-L 横断ブラウザ診断準備（2026-12-17 JST）：** 既存22本のブラウザ起動だけを共通化（元へ逆変換22/22一致）、既存run.pyを含む23本×Firefox/WebKit=46本の実エンジン診断CIを追加。Python構文25/25、セレクタ5/5、既存23本、YAML/shell構文、ランナー模擬2/2合格。実ブラウザ結果は新CIのログ待ち、物理PC/パッド/音声/性能は未実施。既存Chromium全CI・閾値・製品本体を維持。11/13、L未合格。[今回の証拠](test-results/02-L_CROSS_ENGINE_PREPARATION_20261217.md)。

**02-K 合格（2026-12-17 JST）：** commit 168eb849eefaf8719609b38bcb59600ff23f3a0c、[run 49966811322](https://github.com/wakazo1985/puyopuyo/actions/runs/49966811322) SUCCESS、job 154015126314。unit302/302（K scope9/9）、実ズーム2倍（1280×813/DPR1→640×406/DPR2、15画面・プレイ中安全停止）、保存異常7/7、追加経路8/8、パッド18/18、設定11/11、全ブラウザJとA～I回帰成功。38 JSONレコード：[証拠](02-K_COMPLETE_CI_20261217.json)。非採用7件、既存38素材・PC入力維持、追加本体変更0。K全ゲート合格。次は02-L、物理PC/パッド/音声実測はLで未実施。

**02-K 回帰検査エラー修正（2026-12-17 JST）：** commit 745d7404b14364d4b1599c91ded0e9f96a8e316a、[run 49965857222](https://github.com/wakazo1985/puyopuyo/actions/runs/49965857222) FAILURE、job 154011988997。unit302/302（K新規9/9を含む）、保存7/7・経路8/8・パッド18/18・設定11/11・視認性27条件・入力200/200は成功。browser_zoom.py:15でserviceworkerイベント待ち30秒timeout。新規拡張ページ方式で起動イベント依存を除去、公開manifest keyの固定ID・実API準備確認・対象タブ指定・chrome.tabs.setZoom/getZoom実行、既存DPR/幅/15画面/プレイ中停止の判定維持。ズームを最初のJブラウザ検査に移し、既存試験は削除しない。Python構文・key→ID照合合格。ローカルChromium実行ファイルなし、実ブラウザは新CIで再検査。エラー後の画像統合・A～I回帰は未実施でK合格保留。[失敗実ログと修正](02-K_ZOOM_CI_FAILURE_20261217.json)。10/13維持。

**02-K 非採用範囲監査（2026-12-17 JST）：** 固定ソース37＋関連4=41/41 SHA照合、01-Fの7非採用項目、単一起動/固定進行/終了、対戦・音声・テーマ・言語・輸出入・タッチ専用混入なし、必須38素材・4一括割当て・PC入力を確認。Node v24.24.0で新規 `tests/unit/scope.test.mjs` 9/9合格（固定ソース、dist実ビルドではない）。[監査](scope-audit.md)／[実ログ](evidence/d458e45284df16cab17f780f18cce4e5d17caf9b/node24-source/02-K-scope/result.json)。repo public、has_pages=false、追加課金/公開設定/本体変更0。既存CIを維持して新規テストを含めた全回帰を実行するため、K最終合格は新規CI実測後。10/13維持。

**02-J 合格（2026-12-17 JST）：** commit ff7e80c89e656ae407ab9b5c48178a3a11c8206e、[run 49963231723](https://github.com/wakazo1985/puyopuyo/actions/runs/49963231723) SUCCESS、job 154003324685。unit293/293、保存異常7/7（容量例外注入＋真正native DB rollback、6 revision競合＋記録epoch、フォーカス・再読込・再試行）、パッド18/18、設定11/11、追加経路8/8、27条件×14画面378/378、200%実ズーム、入力200/200、A～I全回帰成功。全ログ38 JSONレコード：[証拠](02-J_COMPLETE_CI_20261217.json)。TC-C04固定ソース合格、90状態251辺契約と適用経路の実ブラウザ検査・再照合完了。実物のPC・パッド・物理応答はLで未実施（合格としない）。Jのソフトウェア範囲の未解決必須不具合0、次は02-K。

**02-J 全CI成功・保存経路の個別検査補強（2026-12-17 JST）：** commit 7eb580beed145d3b4ff9ad06cb4d4cbc6cf6a76b、[run 49961697406](https://github.com/wakazo1985/puyopuyo/actions/runs/49961697406) SUCCESS、job 153998278883、unit293/293、新規routeClosure 8/8、パッド18/18、設定11/11、実ブラウザ27条件・200%ズーム・入力200/200、全A～I回帰SUCCESS。実ログ37 JSONレコード：[証拠](02-J_ROUTE_CLOSURE_CI_20261217.json)。TC-S02の追加現行条件を照合し、保存6分類＋パッドそれぞれの容量エラー・競合・候補/旧DB・焦点・再読込の individual 検査不足を補うため `tests/browser/storage_route_errors.py` を追加。Python構文1/1成功。QuotaExceededErrorは書込み境界注入＋真正native transaction rollbackを検査（実ブラウザquota試験は既存storage_capacity.pyを維持）。6 revision対象は別接続の実保存で競合を起こし、記録初期化は独立epochと旧epochの再書込み無効を検査。新規試験を既存J CI先頭に追加、既存試験を削除しない。新規実CI未確定のため9/13維持。物理PC/パッドはL。

**02-J TC-C04固定ソース再検査（2026-12-17 JST）：** commit 7eb580beed145d3b4ff9ad06cb4d4cbc6cf6a76b の非切詰めtreeと関連ソース・検査38ファイル（製品37、検査1、2,172行）を全取得・blob SHA 38/38照合。タッチ専用操作・設定の該当コード0、pointerdownは音声許可用途、ビルドの固定依存にもタッチゲーム専用部品なし。TC-C04静的検査PASS。証拠：[固定ソース監査](evidence/7eb580beed145d3b4ff9ad06cb4d4cbc6cf6a76b/source-audit/TC-C04/result.json)（保存・再取得一致）。CI [49961697406](https://github.com/wakazo1985/puyopuyo/actions/runs/49961697406) job 153998278883 はビルド・単体・追加Jブラウザステップ成功、A～I回帰中。J全判定は保留（9/13）。物理PC・パッドはL。

**02-J 未個別検査の適用経路を閉じる（2026-12-17 JST）：** 全CI成功後、90状態251辺の契約と実行源の照合で、4素材分類の一括取消・プレビュー・未割当て拒否・ネイティブIDB abort/再試行・グループ初期化取消/確定と他分類保護、単品プレビュー・初期化取消・abort、キー再捕捉/取消、記録/素材全初期化取消、結果→タイトル、ポーズからタイトル確認取消、ポーズ中の未設定パッド拒否、ネイティブcomplete通知遅延/再読込の個別検査を追加。再捕捉時の無効な旧適用ボタン表示を修正。4構文検査合格、実CI未確定。遅延検査は本物のnative completeイベント通知を保留しJS時間を進めるもので、DB保存成功を捏造しない。保存6分類の実時間10秒検査は先行CI合格済み。9/13維持。

**02-J 全CI成功（2026-12-17 JST）：** commit 896d6b913e9b5b31a3f313542c7c5256eca45842、run [49959078237](https://github.com/wakazo1985/puyopuyo/actions/runs/49959078237) SUCCESS、job 153989567286。unit293/293、ゲームパッド17/17・設定11/11、90状態251辺契約、27条件×14画面=378、実200%ズーム、入力200/200、実DB保存6分類の10秒ロック/abort/旧値保持/焦点/再試行、実素材異常/容量エラーと回復、乱数失敗3状態、A～I回帰全成功。前run [49958388426](https://github.com/wakazo1985/puyopuyo/actions/runs/49958388426) もSUCCESS。証拠：[02-J_FINAL_CI_20261217.json](02-J_FINAL_CI_20261217.json)。J最終照合中、9/13維持。物理パッド・PCはL。

**02-J 旧実行判定（当時実行中）：** commit 896d6b913e9b5b31a3f313542c7c5256eca45842、run [49959078237](https://github.com/wakazo1985/puyopuyo/actions/runs/49959078237)、job 153989567286。厳格ビルド・unit・JブラウザステップSUCCESS（先頭navigationで乱数失敗3状態・焦点、パッド17項目を含む全Jブラウザ試験）。A～I回帰ステップ実行中で全CI未確定、9/13。物理パッド/物理PCはL。未実行を合格扱いしない。

**02-J ダイアログ閉鎖・焦点競合修正：** run [49958130482](https://github.com/wakazo1985/puyopuyo/actions/runs/49958130482) JブラウザSUCCESS、A～I navigation.py:51 HELP遷移30秒待ちでFAIL（TITLE乱数エラー・tick比較は通過）。旧実装はdialog.close()直後ではなく遅延closeイベントで起点へ再focusするため、閉鎖直後の次操作の焦点を奪い得る。閉鎖と同期して一度だけ焦点復帰・確定/取消を実施し、遅延イベントで新規ダイアログを誤閉鎖しない。遅延callback模擬Node 2/2、新規ブラウザの起点復帰を明示検査。ローカルChromium実行ファイル未装備により実ブラウザはCIで再検査。失敗検知短縮のためnavigation.pyを先頭ブラウザ試験に移動（全既存試験・条件維持）。証拠：[02-J_DIALOG_CI_20261217.json](02-J_DIALOG_CI_20261217.json)。実CI未確定、9/13維持。

**02-J 実ブラウザ残存経路・保存通知修正：** 追加のnative quota UI回帰試験でも新しいエラーダイアログを閉じ、適用ボタンへの焦点復帰を検査してから真正な再保存成功を確認するよう調整（既存のDB/候補比較維持、構文1/1）。 run [49957300964](https://github.com/wakazo1985/puyopuyo/actions/runs/49957300964) はJブラウザステップSUCCESS（パッド17/17・非標準11/11・視認性/遅延/画像統合も成功）、A～I回帰navigation.py:39 TITLE乱数失敗時tick比較でFAIL。初回showとruntime初回frameが別でtick未設定を読み得るため、対象状態の実frame初期化待ち・前後値を出すassertへ修正。証拠：[02-J_ROUTE_CI_20261217.json](02-J_ROUTE_CI_20261217.json)。さらにU04とUI_PC_SUPPLEMENTの確認で、保存中断後の状態不明通知残留・非パッド保存操作中のフォームの再入力・素材エラーがダイアログでない不足を修正した。実transaction abort/complete通知、保存中操作ロックと焦点復帰、画像/音素材のエラーダイアログ・候補/旧素材維持。実Native DBの6分類全てで10秒ロック→状態不明→中断→旧データ一致→再試行を検査、既存パッドも中断通知を検査。JS4/Python7構文合格、全CI未確定。9/13維持。根拠 https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/abort_event 、https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/complete_event 、https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/disabled 。

**02-J 準備中・再接続・乱数失敗の残存導線追加検査：** PAUSE↔機器選択戻り、入力保持中の中立待ち取消→明示再開→保持遮断→解除後入力復帰、中立待ち中の切断→再選択、READYの停止/blur/resize/切断・明示再開、TITLE/PAUSE/RESULTの乱数API失敗・閉じる・状態維持を実画面テストに追加。構文2/2合格、実CI未確定。9/13維持。

**02-J 最新全CI成功（2026-12-17 JST）：** commit 0f47ff203e20911b73a5f57c99b9bd282d252346、run [49951862475](https://github.com/wakazo1985/puyopuyo/actions/runs/49951862475) SUCCESS、job 153965472635。unit291/291、J新規ブラウザ+全A～I回帰SUCCESS。API注入パッド13/13、非標準/実DB保存異常経路11/11、27寸法倍率×14画面378/378（48px、8px、4.5:1、3:1、横溢れ/重なり/エラーなし）、DPR3/3、実ブラウザ200%ズーム・15画面遷移・プレイ中安全停止、画像/記号/軽減/mute統合合格（実得点60）。200入力ソフトウェア応答失敗0：キー非soft80 p95 16.9ms/max17.0、soft20 p95 50.1ms、パッド非soft80 p95 33.5ms/max33.8、soft20 p95 66.6ms、全閾値以内。全ログ抽出：[02-J_LATEST_CI_20261217.json](02-J_LATEST_CI_20261217.json)。90状態251辺の構造試験合格、実導線の全適用経路の最終照合を継続（9/13）。物理パッド・物理PC/実画面応答はL。

**02-J 説明同期・実画像/演出軽減統合：** HELPに保存/差し替えの既定導線、変更後のキーとパッドのメニュー4操作を追加同期。既存I04条件に対し、実製品画面で色1のみ32×32 PNGを選択→native DB保存→再読込→記号ON/演出軽減ON/muteを復元、固定seed214の実ゲーム（AA/AA/DB）で落下/GHOST/NEXT/固定/消去/他色の標準画像/記号/無音をCanvasの実呼出しから検査する試験を追加。既存Eの演出スナップショット検査・I保存検査を維持。構文2/2、実CI未確定。02-J継続。

**02-J 応答・コントラスト・実ブラウザズーム検査追加：** 既存QUALITY_CRITERIAの閾値をそのまま使用し、実製品のキーボードevent.timeStamp／API境界パッド押下→論理pose更新→同フレームCanvas描画後まで各100入力（左右・両回転・下、各20）、nonsoft p95≤50ms/max≤100ms、soft p95≤100msを測定する試験を追加。物理機器押下/実画面表示はL判定。9寸法×3倍率の各画面の実ボタン間隔8px・通常文字4.5:1・UI境界3:1も検査。Chromium専用一時テスト拡張chrome.tabs.setZoom(2)でブラウザ200%実ズームを測定・設定導線とプレイ時ズーム安全停止を検査（CSS/ピンチ代替ではない）。テスト拡張は配布しない。既存A～Iの全検査を維持したままJのブラウザステップを分離して合否を早期特定可能に変更。Python構文3/3、実CI未確定。参考 https://playwright.dev/docs/chrome-extensions 。

**02-J 残存導線・非標準機器・保存待ち修正：** 前回CIは全成功だが、パッド個別保存の待機表示・状態不明・機器別初期化/破棄確認・非標準全10手動割当ての実ブラウザ証拠が不足。製品の保存中に入力枠/戻る/適用/初期化を無効化、保存状態不明の実Storage通知をパッド画面にも表示、完了/中断後のフォーカス復帰、保存中の切断による候補画面の無断離脱防止、権限回復後の古い取得エラー消去を修正。実Chromiumで拒否→復旧、非標準の全10操作＋第2軸枠、破棄取消/確認、実Native IDB 10秒ロック→中断→旧設定/候補維持→再試行→復元→対象機器だけ初期化を検査する新規試験をCIに追加。ローカルNode17/17、JS/Python構文5/5、実CI未確定。原典 https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/abort_event 。

**02-J 最新CI成功（2026-12-17 JST、J全ゲートは継続照合）：** commit f44bb2e8fda57bc29d261687fab8d4e7706fca5f、run [49948724239](https://github.com/wakazo1985/puyopuyo/actions/runs/49948724239) SUCCESS、job 153954911840、unit290/290、全A～I回帰とJ実パッドAPI注入13/13、実Chromium9寸法×3倍率27/27、14画面×27=378画面検査合格、13条件でREADY/PLAY盤面表示・14条件で安全調整案内、320幅200%相当文字、可視focus3px、DPR1/2/3=3/3、errors0。旧360×640/125%のはみ出しは盤面最低寸法・最大HUDを満たさない場合の調整案内で再検査合格。実出力：[02-J_CI_RESULTS_20261217.json](02-J_CI_RESULTS_20261217.json)。既存J合格条件のうち、全導線・全操作・表示/コントラスト/入力応答・画像軽減統合の適用範囲を引き続き照合し、不足試験を追加する。物理パッド/物理PCはL、200%相当文字拡大と実ブラウザズームを区別。現在9/13。

**02-J コントローラー実Chromium合格・表示修正：** run [49948195921](https://github.com/wakazo1985/puyopuyo/actions/runs/49948195921) FAILURE、job 153953133089、unit290/290、パッド実ブラウザ全13項目（重複・複数入力拒否、実DB、全操作、切断・中立・明示再開、音声拒否回復等）PASS、errors0。証拠：[02-J_CAPTURE_CI_20261217.json](02-J_CAPTURE_CI_20261217.json)。次のaccessibility.py:54、360×640/125%で盤面131×262・重なりなし・画面下端はみ出し。旧layoutOKは空のREADY/連鎖表示と現得点から固定高を算定し、その後の状態変化を見込まない。READYと連鎖を共通の高さ確保行にし、16桁HUDの最大表示と現在警告を実DOMで事前計測、120～240pxの範囲で収まるサイズを実測選択。画面・警告サイズ変化も監視し、調整不能時は停止して案内。READY/PLAY双方の実位置を検査するよう強化。構文2/2、修正後CI未確定。物理パッド・実機はL。9/13維持。

**02-J 3回の同一不合格を修正（2026-12-17 JST）：** run [49945866415](https://github.com/wakazo1985/puyopuyo/actions/runs/49945866415)、[49946264187](https://github.com/wakazo1985/puyopuyo/actions/runs/49946264187)、[49946489425](https://github.com/wakazo1985/puyopuyo/actions/runs/49946489425) とも `tests/browser/gamepad.py:37` の重複警告assertで停止。最新job 153947425886はunit288/288合格、先行ブラウザ回帰・I実DB通過、J後続試験未実行。旧UIは重複エラー直後の全入力解除で案内を上書きするため、release後に理由を表示し続けない。captureStepへ既存状態遷移を分離し、拒否理由を次の成功または取消まで保持、重複・複数同時押しの旧draft維持、全中立後の再入力を検査。ローカルNode16/16（新規2/2）、JS/Python構文2/2。実ブラウザ試験は保持中→解除後の拒否理由→複数同時拒否→再入力成功を待機条件で確認する。CI内のJブラウザ検査を先頭へ移し、不具合時の検出時間を短縮（全既存検査を残す、試験条件変更なし）。修正後CI未確定、02-J未合格・9/13。

**02-J 音声拒否の検査追加：** run [49945866415](https://github.com/wakazo1985/puyopuyo/actions/runs/49945866415) の厳格ビルド・全unitステップSUCCESS、ブラウザステップ実行中。無音選択中は許可案内を強制しないよう製品通知とパッドの許可試行を修正し、実ChromiumのAudioContext.resume拒否注入からパッドでPLAY到達、拒否通知、信頼されたキー入力で解除を確認する試験を追加。API境界注入でありOS権限・物理入力ではない。構文2/2、最新CI未確定。

**02-J 全10操作・捕捉補強：** パッド捕捉中の通常メニューキーを抑止し、割当てとは独立したEsc取消と捕捉・再描画後の元入力枠へのフォーカス復帰を実装。Node14/14（追加全10操作の個別edge/release・複数同時入力とoff時全解除2/2）、構文3/3。実Chromium試験へ6ゲーム操作・4メニュー操作、Esc取消、動的説明、キー初期化時の実DBパッド設定比較を追加。実ブラウザ再検査未確定、物理パッドはL。9/13継続。

**02-J ビルド回帰試験修正：** run [49945195850](https://github.com/wakazo1985/puyopuyo/actions/runs/49945195850) FAILURE。unit285/286、追加12試験は合格。失敗は旧配布数99の固定assertに対してJの許可済み出力106になった不整合。buildの厳格allowlistを維持し、固定原本22→32・出力99→106・provenance出力98→105、追加10原本の実SHA、追加3モジュールと4ライセンス全文の配布を個別検査するよう更新。修正後CI未確定。

**02-J 追加・PC視認性：** run 49944751554 FAILURE（job 153941557164、dist/app/input/gamepad.mjs ENOENT）。新規ファイルの固定buildコピー一覧漏れを次コミット7a8461eca80529377016d84a8f05eb4e31d87110で修正済み、実再検査中。設定の音量/表示選択にフォーカス移動と決定で操作できる増減ボタン・分かるラベルを追加。48pxボタン、8px間隔、折返し、コントラスト維持のfocus-visible、空通知余白除去と読み上げ用起動通知、軽減環境CSSを接続。実Chromiumで既定9寸法×3文字倍率の各設定画面と盤面/調整案内、320幅200%相当文字拡大・フォーカス・DPR1/2/3を測る試験を追加。200%相当文字サイズと物理ブラウザズームは区別。構文3/3、実CI未確定。物理PC・実パッドはLの担当。原典 https://www.w3.org/WAI/WCAG22/Understanding/reflow 。

**02-J 製品UI接続：** PC機器選択、標準/非標準割当て候補、重複/範囲拒否、2枠編集・削除・中立待ち、取消確認、既存DB保存成功後反映、機器別リセット、説明同期、ポーズ中の明示選択・中立・明示再開、game/menuの選択機器入力、フォーカス喪失・切断の解除、音声許可要求を製品画面に接続。固定原本・ライセンスをビルドコピー一覧に追加。実ChromiumのGamepad APIスナップショット注入＋実DB＋ゲームUI試験をCIへ追加。構文検査済み、製品実CI未確定。物理パッド未検査。残件：実CIによる修正・全PC寸法/操作/アクセシビリティ・全導線・音声拒否回復・既定TC照合、02-J未合格。

**02-J 実装開始**：固定gamepad-managerのradial deadzone・2閾値、starterの入力元OR・edge、bind-managerのprofile/割当、rumble-kitの中立待ちを参照。標準10操作、非標準無推測、signature照合・index非保存、1～2枠重複拒否、NaN/範囲外拒否、切断・再選択・中立、キーボード/パッド独立保持を入力・DBスキーマに実装。固定原典10パスをbuild pinに追加、4 MIT全文の配布必須化。ローカルNode実試験12/12合格（Gamepad APIスナップショット模擬、物理パッドではない）。製品画面・実ブラウザ・PC表示/アクセシビリティはJ継続。原典 https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API/Using_the_Gamepad_API 、https://www.w3.org/TR/gamepad/ 。

**02-I合格（2026-12-17 JST）**：commit 5948066b04021a7a937e98ce29529da7f255b11b、run [49942743330](https://github.com/wakazo1985/puyopuyo/actions/runs/49942743330) SUCCESS、job 153934680757。A～H回帰、unit274/274、実DB13/13、UI13/13、全38Blob再起動SHA一致、個別取消・変更・初期化114/114、異常候補4/4旧データ保持、移行6/6、容量14/14、native quota製品UI4/4、blocked遅延再試行、実ゲーム結果36点・record put/complete各1回・再読込一致、SecurityError注入時もPLAY到達。HTTP151件、外部HTTP・送信・WebSocket各0。64MiB保存p95 6.5ms（同一Blob参照反復）、再取得165ms、製品単品保存最大85.3ms、プレビュー最大430.6ms、復元最大539.7ms（全各10回・閾値以内）。errors0。証拠：[02-I_FINAL_CI_20261217.json](02-I_FINAL_CI_20261217.json)。Iの最終担当10テスト合格、物理PC・パッド等は既定J/L。9/13合格。次は02-Jのみ。

**02-I run [49942376016](https://github.com/wakazo1985/puyopuyo/actions/runs/49942376016) FAILURE**：unit274/274、A/C回帰成功。実プレイRESULTの実DB最高点一致・record put/complete各1回を通過したが、再読込直後TITLE最高点のassert不合格（job 153933426658 navigation.py:108）。`setBest(score)` が内部変数だけを更新しDOM更新は後続rAF依存だったため、既存の最高点描画を共有しDB復元通知時にも即時反映するよう修正。即時TITLE画面表示、DB再読込、同一記録、余分な書込み0を検査し、拒否注入時のPLAY到達も明示判定。構文2/2、修正後実CI未確定。

**02-I 追加の実不具合修正：** job 153921867631の実native quota結果は `QuotaExceededError` でrollback成功だが `message=""`。そのまま製品UIに渡すと拒否理由が空になるため、ネイティブ例外のname/causeを保持して日本語の容量不足・再試行案内を付与。native quotaを制限した製品編集画面で古い実Blob SHA・revision維持、候補とエラー表示・再試行可、制限解除後の実コミットを追加検査。保存先未確認時は開始前のDB再試行を省き標準プレイを妨げない。JS/Python構文3/3、実CI未確定。原典 https://developer.mozilla.org/ja/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria 、https://chromedevtools.github.io/devtools-protocol/tot/Storage/#method-overrideQuotaForOrigin 。

**02-I 最新実行確認（2026-12-17 JST）**：commit 34d6bc76f0882c36e3dc37ca46e140d52eab1e3b、run [49939015856](https://github.com/wakazo1985/puyopuyo/actions/runs/49939015856)、job [153921867631](https://github.com/wakazo1985/puyopuyo/actions/runs/49939015856/job/153921867631) SUCCESS。A～H回帰・unit274/274・実DB13/13・UI11/11・全38実保存再起動SHA一致・個別取消/保存/初期化各38/38（114/114）・移行等6/6・容量14/14・native quota rollback・blocked遅延再試行・実10秒UIタイムアウト・製品UI4種類×3区間×10回（120測定）成功、errors 0。全実測：[02-I_CI_RESULTS_20261217.json](02-I_CI_RESULTS_20261217.json)。64MiB保存p95 2.5ms（同一Blob参照の反復保存）、再取得168.8ms、製品単品保存p95最大69.6ms、プレビュー最大418.5ms。物理PC性能はLで判定。最後のTC-U02実結果の記録complete回数と再読込、TC-S04全38個別操作時の外部HTTP/送信/WebSocketの監視、TC-I03/S01異常候補後に実Blob全SHA・revision維持、TC-A07全音量欄/mute復元、TC-C02実UI重複拒否、SecurityError注入時のプレイ継続を追加。Python構文3/3、追加CI未確定。実環境のブラウザ権限拒否そのものではなくAPI境界の拒否注入。結果確認まではI継続（8/13）。

**02-I 最新判定：検査継続（8/13合格）。** 2026-12-17 JST。run [49867850959](https://github.com/wakazo1985/puyopuyo/actions/runs/49867850959) SUCCESS、274/274 unit、実DB10/10・UI5/5、全38枠（3,012,382 bytes）の保存・Chromiumプロセス終了後再起動・全SHA照合、個別初期化で他37枠維持、既知v0/破損/未知版の実DB6/6、errors 0。run [49868282962](https://github.com/wakazo1985/puyopuyo/actions/runs/49868282962) FAILURE。上記回帰と実容量検査前半は通過し、native quotaで例外が発生せず失敗（job 153671322299: `expected native QuotaExceededError: null`）。容量性能値は失敗時に出力されず未記録。Chromium [bucket_context.h](https://chromium.googlesource.com/chromium/src/+/1c9524c5d3627044b0cf0a0b679978e82b702279/content/browser/indexed_db/instance/bucket_context.h) / [bucket_context.cc](https://chromium.googlesource.com/chromium/src/+/522842bc0684a249c9cdfa42ed47d5d1140b28e1/content/browser/indexed_db/instance/bucket_context.cc) の30秒空き容量キャッシュを確認。原因候補に対応し、DB起動前quota overrideとCDP設定値の実照合、旧設定とBlobのrollback照合へ修正（cf80a587b38869093953db114272367970d09074）。全38個別UI取消/保存/初期化114操作のDB比較を追加（2e61214084d72a9bdf6f662e6e1e4b8f143ca794）。製品設定画面の最大画像/SE/BGM180秒/BGM16MiB各10回の選択→復号・プレビュー→適用→復元実測、64MiB再取得10回を追加（60050d8d7f0f8604a3be1c05b6df5feff25ee2ec）。Python構文3/3検査済み、最新実ブラウザCI未確定。Iの全必須条件の合格を確認するまでJへ進まない。物理PCの性能判定はLの担当。

02-I 追加：保存先未確認・将来版時、設定保存／素材保存／各初期化を無効化（未知版の明示回復のみ許可）。実製品UIに別接続revision競合の候補保持・他接続データ維持・焦点復帰、ネイティブreadwriteロックによる実10秒の状態不明→abort→再試行、設定全/素材全/記録の個別リセットと未変更項目照合、将来版の各保存ボタン無効・取消・明示回復の試験を追加。JS/Python構文4/4、実CI未確定。

02-I 記録の保存・初期化と未知版消去が従来の別トランザクションヘルパー経由で書込み期限を通らないことをコードで確認し、既存のnative complete/abort/10秒期限つきtransactionへ統合。別接続で未知版になった場合も記録の旧接続からの書込みを拒否。実DBの未知版競合、150ms加速期限による記録初期化のnative abort・旧最高点維持・再試行を追加（実10秒UI検査とは区別）。JS/Python構文2/2、実CI未確定。

**02-E合格（2026-12-17 JST）**：commit 203bbb7fe8c92f8ea11cfa3f730c07ea80d97b13、run 49843971760 SUCCESS。266/266 unit、Canvas追加42/42、標準5色、DPR、欠損時代替、描画/非描画960回比較、A〜D回帰合格、errors 0。証拠：[02-E_FINAL_CI_20261217.md](02-E_FINAL_CI_20261217.md)。画像ファイル検証・編集・保存はH/I、実機総合はJ/L。次は02-Fのみ。

**02-D合格（2026-12-17 JST）**：commit 5d03b8524b0b8a2c3104fbbb2db028307754fa89、run 49841653983 成功。254/254 unit、PC入力8/8、HTTP8/8、画面遷移・結果・再挑戦・縮小復帰 PASS、errors 0。証拠：[02-D_FINAL_CI_20261217.md](02-D_FINAL_CI_20261217.md)。90状態251辺は構造照合、後続の実サービス結合は各担当で検証。次は02-Eのみ。

**02-C合格（2026-12-17 JST）**：commit aef3a98c6692899e46df8e6c410f18949b3ce954、run 49830104479 成功。252/252、PCブラウザ操作8/8、HTTP8/8、errors 0。旧17不合格解消。証拠：[02-C_FINAL_CI_20261217.md](02-C_FINAL_CI_20261217.md)。保存UI・実機・画面は後続担当。次は02-Dのみ。

**02-B合格（2026-12-16）**：修正commit a101faf510ddaf368244fbbd9751cb1fc792ac84、CI run 49823997312 成功、212/212（A回帰3を含む）、ビルド/ステージ18/18、HTTP8/8、Chromium起動成功。旧上端fixtureの1不合格を現行仕様で訂正し再検査。証拠：[02-B_FINAL_CI_20261216.md](02-B_FINAL_CI_20261216.md)。時計・入力・READY・画面統合は後続。次は02-Cのみ。

**02-A合格（2026-12-16）**：固定版tsc呼出修正commit f3233eb4630e0872ed8d129ba9c20dae04586b9b。GitHub Actions run 49820487106 / job 153501210719 成功。固定原本5/5、dist/stage各10/10、unit 3/3、再現性一致、HTTP8/8、Chromium起動PASS、errors 0。実ログを[証拠](02-A_SMOKE_EVIDENCE_20261216.md)に保存・再取得一致。次は02-Bのみ。

開始前提：工程01の16/16設計・依存監査合格を docs/01/STATUS.md と ROADMAP_01.md、最終commit db3124b229e26b73622e770f9d24ca6d9fa4d948 で確認済み。

02-Aでは固定原本・権利・TypeScript変換・静的dist・HTTPスモーク・再現性と実ブラウザ検査が必須。合格・BLOCKED・未実施は下記証拠の実測だけで判定し、成功と推定しない。当時、後続02-B以降は未着手。

成果物：固定原本・Apache-2.0全文を含む通知とステージングを用意。src/index.html、src/app/main.mjs、src/app/contracts.mjs、src/app/vendor/README.md、src/THIRD_PARTY_NOTICES.md、scripts/build.mjs、tests/unit/smoke.test.mjs、tests/browser/run.py、README.md。

**最終判定：02-A合格（PASS）**。実環境のビルド、HTTP、Playwrightの証拠を上記に記録。FFmpegの参照n7.1.4に対し確認環境7.1.5、Node 22.16.0、TypeScript 5.8.3。過去の研究記録を02の製品テスト合格として流用しない。

## 02-B実装履歴（上記最新判定を優先）
盤面、得点、乱数、組ぷよ、連鎖解決の5モジュールと既存正解盤面を使う2テスト、MIT通知3件を追加。CI実行結果未取得。02-C以降未着手。時計統合は02-C。02-B全条件の合格は未判定。

02-B 初回CI 33/33、18ファイルビルド・ステージ、HTTP8/8、Chromium起動成功。[証拠](02-B_INITIAL_CI_20261216.md)。追加境界検査・LOCK重複要求防止・敗北時NEXT更新禁止を実装。追加分CI未確認。02-B継続。

## 02-C 初期実装
時計、セッション、入力バッファ、PCキーアダプタ、検査用表示、ユニット・ブラウザ検査を追加。最終画面・保存・パッドは後続担当。CI未取得、全入力再生・境界検査の残件は02-C内で解消する。

02-C追加：通常seedの確定操作列と指定38組×7盤面の再生を5描画周期で比較する検査を追加。指定配ぷよはテスト内注入のみ。実行結果未確認。

02-C 初回223/223とブラウザ入力PASS。[実ログ](02-C_INITIAL_CI_20261216.md)。追加：8経路×5周期の停止復帰、通常seed敗北5周期、合成入力20seed×5周期の外部参照値比較、ブラウザ保持回転/ポーズ、重力対象のリセットを実装。追加分は未検査。

TC-R14失敗 run 49827852951: 234/251、17不合格。seed1 tick167で反対回転保持中の新規回転が相殺されないことを特定。旧integrated-clockモデルは最深到達段加点修正前であるため、原本を保存したまま最終upper-row-drop-bonusモデルとGridの固定SHAを使用し、全tick比較へ強化。修正候補のV8直接実行20seed×960tickで一致。CI再検査待ち。

TC-R14再検査252/252、旧17不合格解消。[証拠](02-C_R14_RECHECK_20261217.md)。PCブラウザ長押し・同時回転/左右・保持ポーズ・入力領域フォーカス喪失の検査を追加。領域focusout安全停止を実装。追加CI未確定。

02-C最終検査合格。過去の未検査記録は履歴であり、冒頭最新判定を正とする。

## 02-D 初期実装
01の90状態251辺・38素材枠を直接継承した契約、DOM主要画面、設定分類、入力/フォーカス、確認dialog、ゲーム進行表示、ライセンスと試験を追加。H/I/J等の後続サービスは無効表示。完成素材/演出・保存・パッドは未実装。初回CI未確定。

02-D追加：旧Cのブラウザ回帰検査が参照するプレイ状態をPAUSE/RESULT/TITLEでも現在値に同期。ダイアログ閉じる/焦点復帰の検査は非同期closeに対応し待機条件で確認。初回CIのunit/build成功、ブラウザ最終結果は別途取得。

02-D 初回run 49838304443: 254/254 unit、PAUSE状態表示の更新不足で旧Cブラウザ回帰失敗。修正run 49838645134: 254/254 unit、PAUSE状態検査通過、外部テキスト入力欄へフォーカスした際にPAUSEの初期焦点が奪うため入力検査失敗。focusout.relatedTargetにより外部焦点を維持しつつ停止・入力破棄するよう修正。プレイ画面全体からの離脱も監視。関連仕様 https://developer.mozilla.org/ja/docs/Web/API/FocusEvent/relatedTarget 、https://www.w3.org/TR/2026/WD-uievents-20260221/ 。再検査未確定。

02-D追加：盤面最小120px/HUD領域の開始・再開ガード、縮小時の案内、固定seedの実ブラウザゲームオーバー→結果→再挑戦、縮小復帰の試験を追加。Playwright仮想時計は試験でのみ使用。実行結果未確定。

- 02-D 回帰失敗 run 49839436092：unit 254/254、HTTP8/8、旧C開始待ちがタイムアウト。通常1000×720でもHUDの拡張幅を必要幅として差し引く計算が不適切。HUD最小160px＋gapを用い、120px盤面を実測して高さの固定部分を差し引く方式へ変更。開始拒否ダイアログを回帰テストの即時診断に追加。実機再検査未確定。

02-D最終CI合格。過去の未検査・失敗記録は履歴として保持し冒頭を正とする。

## 02-E 初期実装
01固定PNG5枚をSHA検査後distへコピー、FilePond原本を利用。Canvas DPR・90% contain、色マーカー、影、NEXT、12/6tick消去重力、全消し表示、欠損丸代替、後続用画像IF。テスト追加。CI未確定。画像編集・保存は後続。原典 https://developer.mozilla.org/en-US/docs/Web/API/CanvasRenderingContext2D/drawImage 、https://developer.mozilla.org/en-US/docs/Web/API/Window/devicePixelRatio 。

02-E 初回265/265、描画PASS。[実ログ](02-E_INITIAL_CI_20261217.md)。FilePondの整数丸めで1:1024画像の短辺が0になる問題を、同原本のresizeFactorを維持し小数寸法に変更。原本SHA検査は維持。追加の実Canvas検査42項目、960tick描画対非描画の論理比較を追加。未実行。MDN drawImage / WHATWG Canvas仕様を確認。後続の選択・保存機能には未着手。

02-E最終CI合格。過去の未検査記録は履歴として保持し冒頭の最新判定を正とする。

## 02-F 初期実装
30固定Ogg→PCM16/44100 WAV変換・全復号/ピーク検査をビルドに統合、Howler単一音声管理、連鎖イベント即時通知・重複防止、通常SE、音声許可、4音優先制御、候補モード、ゲームロジックからの独立、95回の実ブラウザHowler playイベント時刻検査を追加。CI未確定。聴感/物理音声遅延は未測定。BGM・保存UIは後続。

02-F初回CI 49844804021 不合格。原因はFFmpeg実行ファイル未導入(ENOENT)。Ubuntu公式パッケージの導入とffmpeg/ffprobe版・ビルド構成・SHA256確認を変換前に追加。実版と01参照版を分けて記録。[失敗証拠](02-F_BUILD_FAILURE_20261217.md)。初回unit/ブラウザ未実施。再検査未確定。

02-F 初回修正CI成功268/268、30/30、直接95回 p95 8.5ms max 8.7ms。[証拠](02-F_INITIAL_CI_20261217.md)。追加で01の19連鎖盤面5件・2連鎖・1連鎖をSession/Canvas/Howlerで検査、旧START拒否・silent・共通・破損・優先・停止等を補強。音声出力時刻推定はMDN getOutputTimestampに従い物理実測と区別。PCM30原本の波形指標と個別SHA出力。追加CI未確定。聴感評価、物理出力測定は未実施であり未合格のまま維持。

02-F 統合CI 49846920601 SUCCESS。268/268、95/95実連鎖同期、描画差p95 15.8ms、出力推定p95 24.0204ms、30音源峰値<=1、追加12/12。[証拠](02-F_INTEGRATED_CI_20261217.md)。実Web Audioデジタル出力19段の峰値/RMS/スペクトル重心、隣接18比較、同時4音/ミュート、HTML5実再生19段の追加検査を登録。信号測定は聴感・物理音響出力ではない。参照 https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/getOutputTimestamp 、https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode 。物理測定は接続されていない環境では実行不能のため02-F合格宣言なし。

02-F 追加CI 49847630304 成功。実信号19/19、HTML5 19/19、隣接18測定、混音ピーク0.1378137767、mute 0、268/268回帰。[証拠](02-F_SIGNAL_CI_20261217.md)。PCM16変換後の上限付近だけで原信号の過大入力を判定できないため、FFmpeg resample後float PCMの峰値/超過サンプルを取得し、必要時のみ量子化前ゲインを適用。変換前後の峰値・サンプル数を比較。参照 https://ffmpeg.org/ffmpeg-filters.html#volume 、https://www.ffmpeg.org/ffmpeg-resampler.html 。再検査未確定。物理スピーカー/マイクおよび人間聴感の実測なし、合格条件変更なし。

02-F run 49848290211 成功、30/30変換、chain.13の浮動小数点PCMピーク1.050229・上限超過2サンプルを減衰補正し0.999969へ。268/268、95/95加速tick同期、19/19実デジタル信号・HTML5、ブラウザエラー0。[証拠](02-F_PEAK_CI_20261217.md)。先行の加速tick試験に加え、製品Clockをそのまま用いた実時間60Hzの19連鎖×5をCIに追加。描画処理とgetOutputTimestamp推定は実機画面・物理出力の実測ではない。参考 https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/getOutputTimestamp 。物理出力機器・聴感検査は利用できる環境がないため未実施。合格条件を変更せず、次工程へ移さない。

02-F 実時間検査 run 49849160959 SUCCESS、268/268 unit、19連鎖5盤面×19=95/95、出力推定p95 39.5642ms/max40.3078ms、errors 0。[最新証拠](02-F_REALTIME_CI_20261217.md)。自動検査合格。物理出力と人間の聴感は未実施。/dev/snd・/dev/video* が存在しない作業環境であり、無変更CIの反復では解消不能。総合合格保留、02-G未着手。合格条件変更なし。

## 02-G 初期実装
ユーザーの継続実行指示（直前に02-G未着手と物理検査保留を明示）を02-G着手指示として扱った。02-Fの物理同期・聴感合格を宣言せず、ロードマップ・最終合格条件は変更しない。Howler固定版単一BGM、01の2曲OGG/WAV・3独立枠、画面切替、ポーズ位置保持、音量、音声許可、代替読込・試聴用IF、2曲各2周の実時間検査を追加。CI未確定。参照 https://github.com/goldfire/howler.js/tree/v2.2.4 、https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/resume 。

## 2026-12-17 ロードマップ責務訂正
01-G監査の環境責務重複を修正。F/G/Jの物理デバイス依存検査を既存Lの最終ゲートに明記、I実ブラウザDBを維持。13工程順、54テスト担当、既存機能・依存・閾値・試験回数・最終合格条件は維持。自動検査を物理検査合格に変更しない。Fは既存CI 49849160959の実装・自動検査合格、L物理検査NOT_RUN。GはCI 49850837789検査中。過去の未合格記録は履歴として残す。[照合記録](ROADMAP_ENVIRONMENT_CORRECTION_20261217.json)。

02-G 非同期競合の修正：遅延onplay後のpending解除、pause中OGG失敗→WAV準備、停止時タイマー解除、10秒ロード/許可タイムアウト、旧許可Promiseの拒否を検査。決定的異常系5件と実ブラウザOGG遮断/WAV代替・HTML5・4SE+BGMピーク/ミュート検査を追加。初回CI 49850837789は未確定、修正後CI未確定。根拠 Howler 2.2.4固定ソース、https://github.com/goldfire/howler.js/ 、https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay 、https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/resume 。

02-G run 49852257524 SUCCESS：274/274 unit、画面/BGM11/11、2曲各2周、WAV両経路、BGM+4SE peak0.22217476、mute0、errors0。[証拠](02-G_INITIAL_CI_20261217.md)。既存ループイベント検査にAudioWorkletによる全レンダークォンタムの信号採取と元デコード波形比較を追加。原曲休符を除外、連続有音範囲・峰値・余分無音・最大隣接サンプル差を検査する。聴感/物理測定とは区別、02-Lで必須。参照 https://developer.mozilla.org/en-US/docs/Web/API/AudioWorkletProcessor/process 、https://developer.mozilla.org/en-US/docs/Web/API/AudioContext/decodeAudioData 。追加CI未確定。

**02-G合格**：commit 1adda82ad64a39b175af613ab6435abb436fcb92、run 49853815336 SUCCESS。274/274 unit、19/19 BGM、各2周、連続波形一致、余分無音なし、WAV両経路、混音peak0.22217476、mute0、errors0。[証拠](02-G_FINAL_CI_20261217.md)。物理最終判定は02-L。7/13合格。次は02-Hのみ。

02-H 初期実装：01固定PNG CRC、MP3 frame、Ogg page/CRCの選択関数をビルドで再利用。WAV header制約、ブラウザ完全復号、PNG透明/音声無音、サイズ/ch/時間、候補世代、38枠明示割当て/容量/注入commit・abort。製品実DBはI、UI/試聴/反映はH残件。実ブラウザ38標準素材・破損/容量/取消/注入検査を追加。CI未確定。

02-H 全38枠の個別/分類一括編集画面、ファイル選択/ドロップ、明示割当て、候補プレビュー/音声試聴、停止/取消、標準復帰確認、保存前準備→commit成功後のみ稼働反映、Blob URL解放、旧音停止、正規化ゲインを接続。製品は実DB未接続のため保存成功を表示せず、Iで接続。UI実ブラウザ検査を追加。初回CI未確定。参照 https://developer.mozilla.org/en-US/docs/Web/API/File_API/Using_files_from_web_applications 、https://developer.mozilla.org/en-US/docs/Web/API/URL/revokeObjectURL_static 、固定Howler2.2.4。

02-H 初回CI 49856487575 SUCCESS：274/274 unit、38/38素材復号、15/15候補/異常、UI6/6、errors0。[証拠](02-H_INITIAL_CI_20261217.md)。MP3実復号・切断フレーム、無音WAV、候補後着、試聴連打中の読込中Howl解放→URL revoke、BGM試聴復帰を追加。読込中のキャンセルをAbortControllerで修正。保存中の操作抑止、空一括拒否。根拠 https://developer.mozilla.org/en-US/docs/Web/API/URL/revokeObjectURL_static 、https://github.com/goldfire/howler.js/ 。追加CI未確定。

02-H run 49858359022 SUCCESS：274/274、38/38、20/20、UI8/8、errors0。[証拠](02-H_SECOND_CI_20261217.md)。TC-I03/A11/S01/U04/C05のH適用範囲を台帳に照合し、01 boundary_fixture_probe.pyを再利用して12ファイル＋総容量2境界＋置換を実製品で検査する。実DOM全38個別編集画面、実画像/SE/BGMマネージャへ注入commit/abort反映、リセット確認/取消、実フォームキー隔離を追加。テスト注入はテスト専用ページのみ。永続化はI。Pillow 11.3.0は検査専用。参照 https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData 、https://pillow.readthedocs.io/en/stable/handbook/image-file-formats.html 。追加CI未確定。

**02-H合格**：commit a77680254990d5751adf147d255906e346dc03d9、run 49861551956 SUCCESS。274/274 unit、38/38実復号、20/20形式・候補、8/8 UI、15/15境界、38/38個別編集画面、7/7追加反映検査、errors0。[証拠](02-H_FINAL_CI_20261217.md)。Hの保存IFはテスト注入のみ、実DBはI。8/13合格。次は02-Iのみ。

02-I 初期実装：単一DB wakazo1985-puyopuyo-v1/records、固定idb-keyval custom store/entries/update、native versionchange/blocked/complete/abort、schema・Blob再検証、revision競合・実Blob台帳・容量、v0移行、未知版書込拒否、最高点max/epoch、個別リセット。実Chromium DBの原子保存・競合・再取得・SHA・abort・max/epoch・初期化試験追加。製品の設定UI/起動復元接続と全38実保存・性能等はI残件。追加CI未確定。根拠 https://www.w3.org/TR/IndexedDB/ 、https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction 、https://github.com/jakearchibald/idb-keyval/blob/main/custom-stores.md 。

02-I 設定画面接続：起動時DB検証→画像/音声復元・音量/表示/キー反映、素材保存complete後のみ適用、キー捕捉・取消・初期化、最高点epoch/max、設定/記録個別初期化、未知版全削除確認、別タブrevision警告。Hの保存拒否回帰は検査用注入へ変更、製品には模擬成功を残さない。実製品UI保存→reload検査追加。実DB基盤CIは未確定。追加CI未確定。全38実保存・容量・異常・性能の最終検査は残る。根拠 MDN IDBTransaction complete/abort、idb-keyval custom stores。

02-I CI 49864098652 FAILURE：274/274 unit、実DB10/10、A-H回帰合格。storage_ui.py 初回待機が空の通知要素をvisible判定し30秒で失敗。実ログはdata-ready=true/data-loaded=true。初回/再読込の待機2箇所をattached＋ready＋TITLE可視assertへ修正。検査の実質条件維持。証拠 [02-I_CI_FAILURE_20261217.md](02-I_CI_FAILURE_20261217.md)。修正後CI未確定。

02-I run 49866162373 SUCCESS：274/274 unit、実DB10/10、製品UI5/5、A-H回帰、errors0。[証拠](02-I_INITIAL_CI_20261217.md)。全38枠を実製品一括UIで保存→永続Chromiumプロファイルを終了/再起動→全Blob SHA/ID/容量/表示照合、個別初期化で37枠維持、既知v0/破損台帳/破損Blob/未知版/明示初期化の実DB検査を追加。不正revision修復時の比較を正規化しrevision上限も検査。根拠 https://www.w3.org/TR/IndexedDB/ 、https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API/Using_IndexedDB 、https://github.com/jakearchibald/idb-keyval/blob/main/custom-stores.md 。追加CI未確定。64MiB実DB性能・拒否・時限等は残る。

02-I 容量・性能検査追加：既存01境界fixtureの実PNG2MiB/SE2MiB/BGM180s/16MiBを各10回復号計測、単品保存各10回、実11Blob 64MiB原子的保存10回、上限拒否/置換/再接続/初期化。CDP Storage.overrideQuotaForOriginによる実Chromium quota制限（模擬IDB例外ではない）、原子的rollback、ネイティブdeleteDatabase blocked→期限→後着無効→明示再試行。request errorをtransaction errorに優先して原因保持。参照 https://chromedevtools.github.io/devtools-protocol/tot/Storage/#method-overrideQuotaForOrigin 、https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/abort_event 、https://developer.mozilla.org/en-US/docs/Web/API/IDBRequest/error 。追加CI未確定。計測はCI Chromiumであり物理端末Lとは区別。製品UI選択からプレビュー・再読込全区間の性能測定は別途必要。