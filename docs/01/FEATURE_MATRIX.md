# 01 機能・制作準備台帳（01-F確定、2026-12-16）

**2026-12-18 最新ユーザー指示（以前の承認より優先）：「ローカル大会　キャラのお気に入り　ローカル2人対戦　削除」。** A-F11ローカル2人対戦は全体対象外、A-F25ローカル大会・対戦表/参加者交代は対象外（必須A-F17特殊能力・A-F32論理合体は維持）、A-F28お気に入り登録/表示/保存は対象外（ランダム選択・前回キャラ・全員初期使用可は維持）。対戦はプレイヤー対CPUのみ、従来の一人用・CPUストーリー/勝ち抜き/単戦/2先/再戦、CPUとプレイヤーの二盤面、PCゲームパッド操作、リプレイ/戦績/実績/バックアップ等の残存採用機能は維持する。以前のオンライン/LAN/協力/チーム/同時3人以上/多言語/解放条件/対戦途中終了後復元の除外も維持。追加32ID＝必須14＋残存採用16（部分除外4ID、8機能）＋全体対象外2（A-F11/A-F24）、合計93追跡ID・旧61ID維持。採否未決定0。削除対象の実装、UI、保存項目、素材、追加コード収集・製品としての肯定検査を行わない。非採用確認のみ行う。既存公開原本・履歴・検査IDは削除せず対象外として管理。01-Aの承認範囲の差分を反映、01-Bの残存採用機能調査を継続。


**2026-12-17 現行範囲再監査：以下は旧一人用範囲の証拠。キャラクター選択・CPU対戦は必須となり、旧不採用・キャラ未登録・対戦なしの判定は現行適用を停止する。既存採用機能を保持して01-Aから全機能網羅の再調査を行う。新規条件・人数・方式・その他候補の採否は未確定。正本は[改訂ロードマップ](../../ROADMAP_01.md)と[STATUS](STATUS.md)。旧台帳の数字・採否は現行完了を意味しない。**

**現行対象の変更（2026-12-17・ユーザー確認済み）：Windows 11 x64用デスクトップ `.exe`。外部ブラウザ（Safari/WebKit・Chrome/Edge/Firefox）とMacは製品対応・必須検証対象外。既存のゲーム本体と固定素材・保存・操作をElectron同梱Chromiumで利用する。旧PCブラウザ/GitHub Pagesの採用記録・実行証拠は履歴として保持し、現行配布/検査の指示として使用しない。現行仕様は [WINDOWS_DESKTOP_TARGET](../02/WINDOWS_DESKTOP_TARGET.md) を優先。**

PC専用、キーボード・マウス・ゲームパッド必須。全61行を02必須／採用／不採用に確定。採用は初期範囲、非採用は混入防止を検査。01資料確定と製品合格を区別する。PLAN-060/061の01-G判定はROADMAP_01と独立照合証拠を正本とする。

| ID | 領域 | 要件 | 採否 | 根拠 | 状態 |
|---|---|---|---|---|---|
| RULE-001 | 盤面 | 6列と12表示段・隠し段・入場禁止領域 | 02必須 | 現行仕様・資料で確定／[RULE_SPEC.md](RULE_SPEC.md)・[MODE_SCOPE.md](MODE_SCOPE.md) | 01設計・資料確定、製品未実施 |
| RULE-002 | 組ぷよ | 2個1組と軸子・NEXT・初手3色集合・乱数・再現シード | 02必須 | 現行仕様・資料で確定／[RULE_SPEC.md](RULE_SPEC.md)・[MODE_SCOPE.md](MODE_SCOPE.md) | 01設計・資料確定、製品未実施 |
| RULE-003 | 操作状態 | 左右移動、左右回転、壁床補正、落下、固定 | 02必須 | 現行仕様・資料で確定／[RULE_SPEC.md](RULE_SPEC.md)・[MODE_SCOPE.md](MODE_SCOPE.md) | 01設計・資料確定、製品未実施 |
| RULE-004 | 消去 | 上下左右4個以上、斜め非連結、同時消し | 02必須 | 現行仕様・資料で確定／[RULE_SPEC.md](RULE_SPEC.md)・[MODE_SCOPE.md](MODE_SCOPE.md) | 01設計・資料確定、製品未実施 |
| RULE-005 | 連鎖 | 消去後の落下、再評価、連鎖数、全消し | 02必須 | 現行仕様・資料で確定／[RULE_SPEC.md](RULE_SPEC.md)・[MODE_SCOPE.md](MODE_SCOPE.md) | 01設計・資料確定、製品未実施 |
| RULE-006 | 得点 | 基礎点、連鎖、多色、同時消し、全消し、端数・安全整数上限 | 02必須 | 現行仕様・資料で確定／[RULE_SPEC.md](RULE_SPEC.md)・[MODE_SCOPE.md](MODE_SCOPE.md) | 01設計・資料確定、製品未実施 |
| RULE-007 | ゲーム状態 | 起動、タイトル、準備、プレイ、連鎖、ポーズ、中断・再挑戦、終了 | 02必須 | 現行仕様・資料で確定／[RULE_SPEC.md](RULE_SPEC.md)・[MODE_SCOPE.md](MODE_SCOPE.md) | 01設計・資料確定、製品未実施 |
| RULE-008 | 難易度 | 速度推移、入力受付、固定猶予 | 採用 | 従来とことん固定36/3tick・接地30tickを維持。CPU難度3・練習4/5色・18/36/60tick・アシストを別ルールに採用。 ／[現行仕様](APPROVED_SCOPE_RULE_TRACE_20261218.md) | 採否確定、製品未検証 |
| RULE-009 | モード | とことん・時間制限・練習 | 採用 | とことん維持。CPU対戦・練習・チャレンジ・ストーリー・課題編集・日替わりを採用。ローカル2人・ローカル大会は対象外。 ／[現行仕様](APPROVED_SCOPE_RULE_TRACE_20261218.md) | 採否確定、製品未検証 |
| RULE-010 | 対戦 | ローカル対戦・AI対戦・オンライン・おじゃま | 部分採用 | CPU対戦、攻撃/妨害/相殺・勝敗・固有能力/論理合体採用。ローカル2人・大会・オンライン/LAN・協力・チーム・3人以上同時は対象外。 ／[現行仕様](APPROVED_SCOPE_RULE_TRACE_20261218.md) | 採否確定、製品未検証 |
| UI-011 | タイトル | ロゴ、背景、BGM、スタート、設定、ヘルプ | 02必須 | 現行仕様・資料で確定／[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| UI-012 | ゲーム画面 | 盤面、NEXT、得点、連鎖数、ポーズ | 02必須 | 現行仕様・資料で確定／[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md)・[RULE_SPEC.md](RULE_SPEC.md)・[MODE_SCOPE.md](MODE_SCOPE.md) | 01設計・資料確定、製品未実施 |
| UI-013 | ゲーム結果 | ゲームオーバー、リトライ、タイトル戻り、ハイスコア | 02必須 | 現行仕様・資料で確定／[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md)・[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md) | 01設計・資料確定、製品未実施 |
| UI-014 | 設定画面 | 音声、画像、操作、保存、初期化への導線 | 02必須 | 現行仕様・資料で確定／[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md)・[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md) | 01設計・資料確定、製品未実施 |
| UI-015 | 説明画面 | 操作説明と実際のキー割当て同期 | 02必須 | 現行仕様・資料で確定／[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md)・[CONTROL_SPEC.md](CONTROL_SPEC.md) | 01設計・資料確定、製品未実施 |
| UI-016 | エラー画面 | 破損素材・容量不足・拒否・読み込み失敗時の通知 | 02必須 | 現行仕様・資料で確定／[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md)・[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md) | 01設計・資料確定、製品未実施 |
| UI-017 | アクセシビリティ | コントラスト、色の識別、演出軽減、フォーカス | 02必須 | 現行仕様・資料で確定／[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| UI-018 | 多言語 | 日本語以外の切替 | 対象外（ユーザー承認） | 日本語維持。多言語対応対象外。 ／[現行仕様](APPROVED_SCOPE_RULE_TRACE_20261218.md) | 採否確定、製品未検証 |
| AUDIO-019 | 連鎖別SE | 1連鎖から高連鎖、各段階個別割当て | 02必須 | 現行仕様・資料で確定／[AUDIO_AND_CHAIN_SPEC.md](AUDIO_AND_CHAIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| AUDIO-020 | SE管理 | 着地・消去・全消し・決定・取消・警告・開始・終了 | 02必須 | 現行仕様・資料で確定／[AUDIO_AND_CHAIN_SPEC.md](AUDIO_AND_CHAIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| AUDIO-021 | SE差し替え | ファイル選択、プレビュー、割当て、復元 | 02必須 | 現行仕様・資料で確定／[AUDIO_AND_CHAIN_SPEC.md](AUDIO_AND_CHAIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| AUDIO-022 | 高連鎖時 | 音源未設定・上限超過時のフォールバック | 02必須 | 現行仕様・資料で確定／[AUDIO_AND_CHAIN_SPEC.md](AUDIO_AND_CHAIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| AUDIO-023 | 多重再生 | SE競合、優先度、同時発音制限、遅延 | 02必須 | 現行仕様・資料で確定／[AUDIO_AND_CHAIN_SPEC.md](AUDIO_AND_CHAIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| AUDIO-024 | BGM | タイトル、プレイ、結果など画面別曲 | 02必須 | 現行仕様・資料で確定／[AUDIO_AND_CHAIN_SPEC.md](AUDIO_AND_CHAIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| AUDIO-025 | BGM差し替え | プレビュー、ループ、停止、フェード採否、初期化 | 02必須 | 現行仕様・資料で確定／[AUDIO_AND_CHAIN_SPEC.md](AUDIO_AND_CHAIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| AUDIO-026 | 音量 | マスター・BGM・SE別音量、ミュート | 02必須 | 現行仕様・資料で確定／[AUDIO_AND_CHAIN_SPEC.md](AUDIO_AND_CHAIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json)・[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| AUDIO-027 | 自動再生制限 | 操作前無音、解除、再生拒否の通知 | 02必須 | 現行仕様・資料で確定／[AUDIO_AND_CHAIN_SPEC.md](AUDIO_AND_CHAIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json)・[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| AUDIO-028 | ファイル検証 | 対応形式・コーデック・容量・長さ・破損・無音 | 02必須 | 現行仕様・資料で確定／[AUDIO_AND_CHAIN_SPEC.md](AUDIO_AND_CHAIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| AUDIO-029 | ボイス | 読み上げ・掛け声・個別差し替え | 採用 | 6キャラ独自ボイス/台詞/字幕・個別音量/無音・差し替えを採用、素材は後続。 ／[現行仕様](APPROVED_SCOPE_RULE_TRACE_20261218.md) | 採否確定、製品未検証 |
| IMG-030 | 色別ぷよ | 各色画像、ファイル選択、プレビュー、復元 | 02必須 | 現行仕様・資料で確定／[IMAGE_AND_SKIN_SPEC.md](IMAGE_AND_SKIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| IMG-031 | 状態別ぷよ | 落下・連結・消去・影・NEXTへの適用方式 | 02必須 | 現行仕様・資料で確定／[IMAGE_AND_SKIN_SPEC.md](IMAGE_AND_SKIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| IMG-032 | 画像品質 | 透過、比率、拡大、描画補間、負荷 | 02必須 | 現行仕様・資料で確定／[IMAGE_AND_SKIN_SPEC.md](IMAGE_AND_SKIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| IMG-033 | 画像エラー | 巨大・破損・不正形式・欠損時代替表示 | 02必須 | 現行仕様・資料で確定／[IMAGE_AND_SKIN_SPEC.md](IMAGE_AND_SKIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| IMG-034 | タイトル素材 | ロゴ・背景・メニュー・UI・結果画面 | 02必須 | 現行仕様・資料で確定／[IMAGE_AND_SKIN_SPEC.md](IMAGE_AND_SKIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json)・[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| IMG-035 | 演出素材 | 消去、連鎖、全消し、落下エフェクト | 02必須 | 現行仕様・資料で確定／[IMAGE_AND_SKIN_SPEC.md](IMAGE_AND_SKIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| IMG-036 | 一括テーマ | プリセットやスキン一括差し替え | 採用 | キャラ・ステージ・外観テーマ差替えと旧38枠一括割当てを維持/拡張。 ／[現行仕様](APPROVED_SCOPE_RULE_TRACE_20261218.md) | 採否確定、製品未検証 |
| IMG-037 | ユーザー背景 | 背景画像の差し替え | 採用 | 標準全画面背景＋ユーザー背景の選択・プレビュー・保存・差替え。 ／[現行仕様](APPROVED_SCOPE_RULE_TRACE_20261218.md) | 採否確定、製品未検証 |
| INPUT-038 | PC操作 | 左右・回転・落下・ポーズ・決定・キャンセル | 02必須 | 現行仕様・資料で確定／[CONTROL_SPEC.md](CONTROL_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| INPUT-039 | キー設定 | キー再割当て、重複防止、デフォルト復元 | 02必須 | 現行仕様・資料で確定／[CONTROL_SPEC.md](CONTROL_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md)・[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md) | 01設計・資料確定、製品未実施 |
| INPUT-040 | 連続入力 | 長押し、左右同時、連打、回転中入力 | 02必須 | 現行仕様・資料で確定／[CONTROL_SPEC.md](CONTROL_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| INPUT-041 | フォーカス | タブ移動・キー押下保持・テキスト入力との競合 | 02必須 | 現行仕様・資料で確定／[CONTROL_SPEC.md](CONTROL_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| INPUT-042 | スマホ操作 | スマホ・タブレット・タッチ専用ゲーム操作 | 不採用 | スマホ・タブレット専用操作・仮想タッチパッドなし。／[CONTROL_SPEC.md](CONTROL_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| INPUT-043 | ゲームパッド | 十字キー・スティック・ボタン、接続、再割当て、再接続、複数台 | 02必須 | 現行仕様・資料で確定／[CONTROL_SPEC.md](CONTROL_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md)・[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md) | 01設計・資料確定、製品未実施 |
| SET-044 | 設定保存 | 変更、プレビュー、確定、再起動復元、初期化 | 02必須 | 現行仕様・資料で確定／[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md)・[AUDIO_AND_CHAIN_SPEC.md](AUDIO_AND_CHAIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json)・[IMAGE_AND_SKIN_SPEC.md](IMAGE_AND_SKIN_SPEC.md) | 01設計・資料確定、製品未実施 |
| SET-045 | 画像・音声保存 | ブラウザ内バイナリ保存方式、容量管理 | 02必須 | 現行仕様・資料で確定／[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| SET-046 | 破損時復旧 | 無効ストレージ、容量超過、マイグレーション | 02必須 | 現行仕様・資料で確定／[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| SET-047 | 設定輸出入 | JSON/zip等のエクスポート・インポート | 採用 | ローカルファイルの設定/記録/許可素材輸出入・バックアップ。外部同期なし。 ／[現行仕様](APPROVED_SCOPE_RULE_TRACE_20261218.md) | 採否確定、製品未検証 |
| SET-048 | 個人データ | 外部送信有無・プライバシー・権限 | 02必須 | 現行仕様・資料で確定／[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| TEST-049 | 盤面テスト | 固定入力から消去・重力・連鎖・得点の期待結果 | 02必須 | 現行仕様・資料で確定／[TEST_CASES.md](TEST_CASES.md)・[QUALITY_CRITERIA.md](QUALITY_CRITERIA.md)・[COMPATIBILITY_MATRIX.md](COMPATIBILITY_MATRIX.md)・[EXECUTION_CASE_CATALOG.json](test_data/EXECUTION_CASE_CATALOG.json)・[RULE_SPEC.md](RULE_SPEC.md)・[MODE_SCOPE.md](MODE_SCOPE.md) | 01設計・資料確定、製品未実施 |
| TEST-050 | 表示テスト | タイトル～結果、PC、ズーム、色識別 | 02必須 | 現行仕様・資料で確定／[TEST_CASES.md](TEST_CASES.md)・[QUALITY_CRITERIA.md](QUALITY_CRITERIA.md)・[COMPATIBILITY_MATRIX.md](COMPATIBILITY_MATRIX.md)・[EXECUTION_CASE_CATALOG.json](test_data/EXECUTION_CASE_CATALOG.json)・[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| TEST-051 | 音声テスト | SE段階、BGM遷移、消音、再生ブロック | 02必須 | 現行仕様・資料で確定／[TEST_CASES.md](TEST_CASES.md)・[QUALITY_CRITERIA.md](QUALITY_CRITERIA.md)・[COMPATIBILITY_MATRIX.md](COMPATIBILITY_MATRIX.md)・[EXECUTION_CASE_CATALOG.json](test_data/EXECUTION_CASE_CATALOG.json)・[AUDIO_AND_CHAIN_SPEC.md](AUDIO_AND_CHAIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| TEST-052 | 差し替えテスト | 画像・音源、プレビュー、復元、保存 | 02必須 | 現行仕様・資料で確定／[TEST_CASES.md](TEST_CASES.md)・[QUALITY_CRITERIA.md](QUALITY_CRITERIA.md)・[COMPATIBILITY_MATRIX.md](COMPATIBILITY_MATRIX.md)・[EXECUTION_CASE_CATALOG.json](test_data/EXECUTION_CASE_CATALOG.json)・[AUDIO_AND_CHAIN_SPEC.md](AUDIO_AND_CHAIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json)・[IMAGE_AND_SKIN_SPEC.md](IMAGE_AND_SKIN_SPEC.md) | 01設計・資料確定、製品未実施 |
| TEST-053 | 操作テスト | キーボード、マウスによるメニュー/設定、ゲームパッド | 02必須 | 現行仕様・資料で確定／[TEST_CASES.md](TEST_CASES.md)・[QUALITY_CRITERIA.md](QUALITY_CRITERIA.md)・[COMPATIBILITY_MATRIX.md](COMPATIBILITY_MATRIX.md)・[EXECUTION_CASE_CATALOG.json](test_data/EXECUTION_CASE_CATALOG.json)・[CONTROL_SPEC.md](CONTROL_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| TEST-054 | 障害系テスト | 不正形式、404、容量不足、破損・拒否 | 02必須 | 現行仕様・資料で確定／[TEST_CASES.md](TEST_CASES.md)・[QUALITY_CRITERIA.md](QUALITY_CRITERIA.md)・[COMPATIBILITY_MATRIX.md](COMPATIBILITY_MATRIX.md)・[EXECUTION_CASE_CATALOG.json](test_data/EXECUTION_CASE_CATALOG.json)・[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| TEST-055 | 回帰テスト | 変更後に既存のゲーム機能が正常か確認 | 02必須 | 現行仕様・資料で確定／[TEST_CASES.md](TEST_CASES.md)・[QUALITY_CRITERIA.md](QUALITY_CRITERIA.md)・[COMPATIBILITY_MATRIX.md](COMPATIBILITY_MATRIX.md)・[EXECUTION_CASE_CATALOG.json](test_data/EXECUTION_CASE_CATALOG.json) | 01設計・資料確定、製品未実施 |
| SHIP-056 | 公開方式 | Windows exe・同梱資産・ローカル起動・SHA・復帰 | 02必須 | 現行仕様・資料で確定／[DEPLOY_PLAN.md](DEPLOY_PLAN.md)・[TEST_AND_RELEASE_TEMPLATES.md](TEST_AND_RELEASE_TEMPLATES.md)・[TECH_DEPENDENCIES.md](TECH_DEPENDENCIES.md) | 01設計・資料確定、製品未実施 |
| SHIP-057 | 権利 | 公式ブランド・画像・音声無断流用防止・ライセンス台帳 | 02必須 | 現行仕様・資料で確定／[DEPLOY_PLAN.md](DEPLOY_PLAN.md)・[TEST_AND_RELEASE_TEMPLATES.md](TEST_AND_RELEASE_TEMPLATES.md)・[TECH_DEPENDENCIES.md](TECH_DEPENDENCIES.md)・[PROVENANCE.md](assets/PROVENANCE.md) | 01設計・資料確定、製品未実施 |
| SHIP-058 | 操作マニュアル | PCの操作、素材差し替え、初期化 | 02必須 | 現行仕様・資料で確定／[DEPLOY_PLAN.md](DEPLOY_PLAN.md)・[TEST_AND_RELEASE_TEMPLATES.md](TEST_AND_RELEASE_TEMPLATES.md)・[TECH_DEPENDENCIES.md](TECH_DEPENDENCIES.md) | 01設計・資料確定、製品未実施 |
| SHIP-059 | 無料運用 | 追加課金禁止・サーバ依存機能の採否 | 02必須 | 現行仕様・資料で確定／[DEPLOY_PLAN.md](DEPLOY_PLAN.md)・[TEST_AND_RELEASE_TEMPLATES.md](TEST_AND_RELEASE_TEMPLATES.md)・[TECH_DEPENDENCIES.md](TECH_DEPENDENCIES.md) | 01設計・資料確定、製品未実施 |
| PLAN-060 | 02詳細ロードマップ | 実装順、依存関係、成果、検証、修正、03引継ぎ | 02必須 | 現行仕様・資料で確定／[HANDOFF_TO_02.md](HANDOFF_TO_02.md)・[TECH_RESELECTION_FINAL_20261216.json](TECH_RESELECTION_FINAL_20261216.json)・[ROADMAP_02.md](../../ROADMAP_02.md) | 01-G判定はROADMAP_01と独立照合証拠を参照、製品未実施 |
| PLAN-061 | 01証拠と照合 | 原典、素材、テスト、仕様、02の行対応 | 02必須 | 現行仕様・資料で確定／[HANDOFF_TO_02.md](HANDOFF_TO_02.md)・[EVIDENCE_LOG.md](EVIDENCE_LOG.md)・[DECISIONS.md](DECISIONS.md)・[TECH_RESELECTION_FINAL_20261216.json](TECH_RESELECTION_FINAL_20261216.json) | 01-G判定はROADMAP_01と独立照合証拠を参照、製品未実施 |

## 現行のユーザー指摘要件（2026-12-17・01-Aの調査開始台帳。全行未確定/未検証）
上記61行は旧範囲の記録として保持。下表は追加指摘を明示する行であり、01-Aの独立機能棚卸しで不足項目を増補してから正式な機能台帳・テスト追跡へ統合する。未登録＝不要の判定は禁止。能力差、個別音源の数、画面デザイン、具体実装方式は未決定。

| 追加要件 | 関連旧ID | 必須範囲・再調査 | 状態 |
| --- | --- | --- | --- |
| CPU対戦 | RULE-009/010 | 人間とCPUの対戦、両盤面、難易度/戦術/攻撃/勝敗・再戦 | 必須、仕様/実コード未確定 |
| キャラクター選択 | UI-011/012/013 | 複数の独自キャラを選択、CPU側、キャンセル、プレイ/結果/保存反映 | 必須、仕様/素材未確定 |
| タイトル画面演出 | UI-011、IMG-034/035、AUDIO-024 | ロゴ/背景/Piece/キャラのアニメーション、決定・場面転換、BGM/SE、待機/スキップ/軽減 | 演出必須、具体方式は要調査 |
| ピース接続・合体表示 | RULE-004、IMG-031/035 | 同色上下左右の全16マスク、隣接変化への追従、異色/斜め誤接続防止、既存5枠差し替え対応 | 視覚的接続必須、方式未確定 |
| ピースらしい動き | IMG-031/035 | 接地の変形/弾み、連結/分離、消去・落下・連鎖、軽減。論理ルール変更は別途判断 | 具体演出の調査必須 |
| キャラ固有の個性 | AUDIO-029、IMG-034/035、RULE-010 | 各キャラ別プロフィール・性格・画像・表情・待機/選択/連鎖/被弾/危機/勝敗の固有反応、ボイス/SE/エフェクト候補 | 個性の表現必須、台詞/ボイス等の具体仕様未確定 |
| キャラごとの戦術・能力差 | RULE-008/010 | CPU戦術傾向、特殊能力/能力差/強さ・ゲームバランス・公平な記録を調査 | 採否未決定、無断で採用/除外不可 |
| 全場面の演出 | UI-011～017、IMG-035、AUDIO-019～029 | 起動・選択・開始・プレイ・攻撃/警告・結果・再戦・設定/終了までのトリガー/時間/画面と音同期/入力/軽減/復帰 | 演出仕様・全イベントの網羅調査必須 |
| 背景・ゲーム全体のビジュアルデザイン | UI-011～017、IMG-034～037 | 世界観、ロゴ、配色、タイポグラフィ、全画面の独自背景、盤面内背景/枠、キャラ/ステージ背景、遷移、明暗・視認性、素材/権利/解像度、背景差し替え/選択/保存の採否。[全体ビジュアル仕様](VISUAL_DESIGN_SCOPE.md) | 標準デザイン/全画面背景の設計必須、デザイン方向・個別素材・追加カスタマイズの採否未確定 |

## 現行01-A 独立比較による追加追跡（2026-12-17）
**2026-12-18 ユーザー承認の履歴（今回の削除指示前）：** 「除外確定の6項目とオンライン対戦以外は、前回提示した採用案（ローカル2人対戦・練習・ストーリー・背景変更・リプレイ等）で進めてよろしいですか？」に「はい、その採用案で進める」と回答。追加32ID＝必須14＋採用17（A-F25/29/30は承認済みの部分除外付き）＋全体対象外1（A-F24）。旧61ID保持。採用範囲は[採用仕様](SCOPE_CONFIRMATION_20261218.md)、初期実装値・ルール境界と対応は[現行ルール・追跡](APPROVED_SCOPE_RULE_TRACE_20261218.md)。設計数値をユーザーが個別に指定した、素材を制作した、実機試験済みとは扱わない。

**2026-12-18 ユーザーの明示承認の履歴（今回の削除指示前）：** 協力プレイ、チーム対戦、3人以上の同時対戦、多言語対応、キャラクターの解放条件（全キャラクターを最初から使用可能）、対戦途中のセーブ・終了後の復元の6項目を製品対象外とする（A-F25/29/30内の部分除外）。CPU対戦、同一PCローカル2人対戦候補・参加者交代式のローカル大会候補、既存日本語表示・ローカル実績候補、プレイ中のポーズ/再開、単独/練習の中断保存候補・ストーリー章間進捗候補、リプレイ・戦績・即再戦候補、固有特殊能力・新規論理合体はこの除外に含めない。 A-F24オンライン/LAN対戦・対戦ルーム・オンラインランキングの既確定除外も維持。他の採否・具体数値・世界観は今回の承認範囲外。

旧61 ID・ユーザー指摘9行はそのまま保持。この32 IDは現行の機能追跡を増補するもので、既存IDの削除・旧不採用の再採用確定・工程の細分化ではない。必須/既存必須拡張は現行要件、候補・推奨候補は採否未決定。外部根拠・条件・新規機能の詳細は [独立比較原典と19領域照合](FEATURE_SCOPE_RESEARCH_20261217.md)。製品本体変更なし、検証未実施。

| ID | 機能 | 扱い | 対応旧ID | 根拠（S番号は独立比較） | 必要性・機能範囲 | 追加条件・未決定点 |
| --- | --- | --- | --- | --- | --- | --- |
| A-F01 | CPU対戦・対戦用進行 | 必須 | RULE-010/UI-012/013 | S01/S02/S05 | 同時進行、合法入力、勝敗・同時敗北、両盤面と再戦。 | CPUの弱/中/強の尺度と実測分布、攻撃式等は未確定。 |
| A-F02 | モード選択・対戦準備 | 必須 | UI-011/RULE-009/010 | S01/S02/S05 | とことん/CPUを選び、相手・設定・選択状態を保持し開始/取消。 | 既存起動の分岐を追加する影響を02で検証。 |
| A-F03 | 対戦妨害・攻撃管理 | 必須範囲 | RULE-004/006/010 | S01/S04/S05 | 消去/連鎖→攻撃キュー→予告→受け渡し/相殺→安定盤面反映。 | 交換型とスコア競争型の差を比較。換算/落下量/タイミングは判断待ち。 |
| A-F04 | 複数キャラ選択と情報 | 必須 | UI-011–013 | S01/S02/S03 | P1/CPU別のキャラID、プロフィール・プレビュー・戻る・決定・選択反映。 | 人数、同キャラ対戦/ランダム/解放は要判断。 |
| A-F05 | キャラごとの固有表現 | 必須 | IMG-034/035/AUDIO-029 | S02/S03 | 外見・性格・各イベントの固有反応、選択/対戦/結果の一致。 | 固有BGM・声・アニメ時間・実素材は要決定。 |
| A-F06 | タイトルの動的演出 | 必須 | UI-011/IMG-034/035/AUDIO-024 | S04/S07 | ロゴ・背景・独自ピース/キャラの動き、音連動・開始・遷移、スキップ/軽減。 | 待機デモ、尺・具体表現は比較。 |
| A-F07 | ピース同色接続・動き | 必須 | IMG-031/RULE-004 | S09/S05 | 4方向16形状、異色/斜めの誤接続なし、落下/接地/消去で更新。 | 形状アトラス/パーツ/手続き描画の選定はB/C。 |
| A-F08 | 全画面の背景・デザイン | 必須 | IMG-034/UI-011–017 | S02/S04/S06/S07 | 独自世界観に沿う全背景、盤面/外枠/文字、選択と結果で統一、動き抑制。 | 作品固有画像複製不可、3方向比較・素材はC/D。 |
| A-F09 | 全イベント演出・プレイヤー対CPU HUD | 必須 | UI-012/013/AUDIO-019/020/024 | S02/S04/S07 | 開始/消去/攻撃/被弾/危機/全消し/結果/再開、二者を識別、無音でも情報表示。 | 対戦専用SEとキャラ反応のイベント役割を確定。 |
| A-F10 | 対戦・キャラ設定とセーブ | 必須範囲 | SET-044–046/UI-013 | S05/S06/S07 | 選択設定復元・結果確定重複なし、旧データ移行、別ルール記録の分離。 | 永続化する履歴/リプレイ範囲は別候補。 |
| A-F11 | ローカル2人対戦 | 対象外（ユーザー明示削除） | RULE-010/INPUT-043 | 2026-12-18最新ユーザー指示 | 同一PCの人対人対戦・二人の入力割当なし。 | CPU対戦・単独ゲームパッド維持、非採用確認のみ。 |
| A-F12 | 連鎖・初心者練習／対話型チュートリアル | 採用（ユーザー承認） | RULE-009/UI-015 | S01/S02/S05/S07 | 初期盤面/ゴール、手順ガイド、失敗・やり直し、自由練習。 | 課題作成・解答検算、通常記録と分離。 |
| A-F13 | 時間制限・手数制限・スコア競争 | 採用（ユーザー承認） | RULE-009/UI-013 | S01/S04 | 異なる終了条件・別記録で反復性。 | 終了tick、解決中タイムアウト、同点・残手数。 |
| A-F14 | キャラ別ストーリー・勝ち抜き・ラウンド戦 | 採用（ユーザー承認） | RULE-010/UI-013 | S01/S02/S03 | 難度推移、対戦順、キャラ別会話、連続進行。 | 原創シナリオ/絵/曲の増加、進捗保存・敗北/再挑戦。 |
| A-F15 | 速度・色数・アシスト切替 | 採用（ユーザー承認） | RULE-008/009 | S05/S07/S08 | 練習の難度を個別に調整。 | 既存通常記録の固定5色・速度を維持し別設定扱い。 |
| A-F16 | 動的難度調整・キャラ別CPU戦術 | 採用（ユーザー承認） | RULE-008/010 | S01/S08 | 判断速度・探索深度・攻守の好み等を分け、学習を支援。 | 同一seed比較、合法性、同じ難度における極端な強弱、無断適応なし。 |
| A-F17 | キャラ固有の特殊能力 | 必須（ユーザー明示） | RULE-010 | S02・2026-12-17ユーザー指示 | 各キャラに独自の発動条件とゲームプレイへ影響する効果を持たせ、選択・発動・効果表示・CPU使用・勝敗に反映する。 | 効果内容・ゲージ/回数・優先順・公平性・適用モード・記録区分は調査確定。 |
| A-F18 | ボイス、字幕、キャラ別音楽 | 採用（ユーザー承認） | AUDIO-024/026/029 | S02/S03/S07 | キャラの個性・聞き取り・盛り上がり。 | 権利/自作・個別音量、無音でも意味が伝わる。 |
| A-F19 | 背景停止・演出軽減・情報アクセシビリティ | 既存必須拡張 | UI-017/AUDIO-026/INPUT-038–043 | S07/S08 | 読みやすい二盤面・色以外の識別と字幕/表示、全メニューのキー/パッド。 | 旧軽減設定を維持。背景停止/点滅/動き・音なし条件の試験。 |
| A-F20 | ステージ／背景選択、キャラ・外観テーマ差し替え | 採用（ユーザー承認） | IMG-036/037/SET-045 | S04/S06 | 別背景・素材を選び、好みの見た目で遊ぶ。 | UI/盤面形状の可読性、容量/形式、欠損/リセット/互換。 |
| A-F21 | 問題エディタ・自作問題共有コード | 採用（ユーザー承認） | RULE-009/SET-047 | S01/S06 | 自作課題、オフライン交換、検証用盤面再利用。 | 不正入力・解答不可能盤面・上限・ファイル形式。 |
| A-F22 | 日替わり課題・同一seed挑戦 | 採用（ユーザー承認） | RULE-002/009/SET-044 | S05/S10 | パズルを継続して遊ぶ動機、公平な出題。 | 日付・seed・ルールver固定、オフライン動作。S10は未発売。 |
| A-F23 | リプレイ・戦績／統計・記録比較 | 採用（ユーザー承認） | SET-044/047/UI-013 | S06/S10 | seed＋入力履歴で再現、改善箇所を確認。 | CPU判断も保存/再現、保存版互換・容量、表示/早送り。S10は未発売。 |
| A-F24 | オンライン対戦・ルーム・オンラインランキング | 対象外（ユーザー明示） | RULE-010/SHIP-059 | 2026-12-17ユーザー指示 | ネット経由の対戦は採用しない。過去の比較資料は履歴保持。 | CPU対戦、ローカル記録・オフライン共有は維持。A-F11同一PC対人戦も対象外。 |
| A-F25 | 協力・チーム・大会・特殊ルール | 採用（部分除外確定） | RULE-010/009 | 2026-12-18最新ユーザー指示 | 協力・チーム・3人以上同時・ローカル大会/参加者交代は対象外。必須特殊能力/合体のCPU対戦は維持。 | CPU戦のルール切替・勝敗、対象外の大会導線なし。 |
| A-F26 | 保存データ・素材・設定の輸出入/バックアップ | 採用（ユーザー承認） | SET-047/IMG-030 | S06 | PC移行、ユーザー素材の保護。 | 個人情報・パス横断・破損/重複・容量・旧形式。 |
| A-F27 | サウンドのモノラル／個別音量・字幕細分化 | 採用（ユーザー承認） | AUDIO-026/UI-017 | S07/S08 | 聴取条件の対応、キャラ音声の分離。 | 既存3音量を維持、追加チャンネル/字幕採否・無音試験。 |
| A-F28 | キャラクターランダム/前回選択（お気に入り対象外） | 採用（部分除外確定） | UI-011/SET-044 | 2026-12-18最新ユーザー指示 | ランダム選択・前回キャラは維持、お気に入り登録/一覧/保存なし。 | 有効IDのみランダム、欠損時代替、seed分離。 |
| A-F29 | 多言語・実績・アンロック要素 | 採用（部分除外確定） | UI-018/SET-044 | S03・2026-12-18ユーザー承認 | 多言語対応・キャラ解放条件は対象外。日本語維持、全キャラ初期使用可能、ローカル実績候補。 | 進捗保存。外部サービス/季節DLCは採用未決。 |
| A-F30 | 失敗後の中途再開／即時再戦・同条件再挑戦 | 採用（部分除外確定） | RULE-007/SET-044/UI-013 | S05/S06・2026-12-18ユーザー承認 | 対戦途中のセーブ・終了後の復元は対象外。単独/練習中断候補、ストーリー章間進捗候補、ポーズ/即再戦候補は維持。 | 旧ポーズ再開維持。同seed再挑戦の記録区別。 |
| A-F31 | 安全な設定復帰とディスプレイ・入力確認 | 既存必須拡張 | UI-016/017/INPUT-039/043/SET-046 | S06/S07/S08 | 新画面でも設定誤り・切断・不適切ファイルで詰まらない。 | 新規入力は旧復旧導線と回帰試験。 |
| A-F32 | 論理セルの新規合体ルール | 必須（ユーザー明示） | RULE-004/IMG-031 | 2026-12-17ユーザー指示・S09 | 同色接続の視覚演出とは別に、合体によりピースの論理状態が変わる新ルール。 | 合体条件・形状/サイズ・占有・落下/分離・消去・得点/攻撃・能力との関係・CPU判断・記録区分は調査確定。 |

## 2026-12-17 未決定20候補の採否判断案（未承認）
[採否・仕様具体化案](SCOPE_DECISION_PROPOSAL_20261217.md) に、当初の追加候補20 ID全ての採用推奨15/一部採用推奨2/保留推奨3（当時の案。後記のユーザー指示を優先）、価値、外部根拠、具体条件と試験境界を保存。既存61 IDと12必須拡張の採否を維持し、候補の採否はユーザー確認前に確定しない。

| ID | 提案（未確定） |
| --- | --- |
| A-F11 | 対象外（ユーザー明示削除） |
| A-F12 | 採用（ユーザー承認） |
| A-F13 | 採用（ユーザー承認） |
| A-F14 | 採用（ユーザー承認） |
| A-F15 | 採用（ユーザー承認） |
| A-F16 | 採用（ユーザー承認） |
| A-F17 | 必須採用（具体仕様未確定） |
| A-F18 | 採用（ユーザー承認） |
| A-F20 | 採用（ユーザー承認） |
| A-F21 | 採用（ユーザー承認） |
| A-F22 | 採用（ユーザー承認） |
| A-F23 | 採用（ユーザー承認） |
| A-F24 | 対象外（ユーザー承認済み） |
| A-F25 | 採用（部分除外確定） |
| A-F26 | 採用（ユーザー承認） |
| A-F27 | 採用（ユーザー承認） |
| A-F28 | 採用（お気に入り除外） |
| A-F29 | 採用（部分除外確定） |
| A-F30 | 採用（部分除外確定） |
| A-F32 | 必須採用（具体仕様未確定） |

**現行採否訂正（2026-12-17ユーザー明示）**：A-F17（固有特殊能力）・A-F32（新規論理合体）を必須とし、A-F24（オンライン対戦）を対象外。現行32 ID＝必須14・対象外1・その他候補17。以前の「12必須、20候補」は履歴。既存61 IDは保持。

**01-A追加根拠（2026-12-17）**：[能力・合体ルールおよび公開原本](ABILITY_FUSION_RULE_RESEARCH_20261217.md)をA-F17/A-F32、A-F01/A-F03/A-F04/A-F05に対応。6能力候補・4合体方式・26期待値と50公開原本を揃えたが、具体仕様・採用技術・テスト実施は未確定。必須14／対象外1／候補17、既存61 IDに変更なし。オンライン対戦除外維持。

**01-A追加根拠（2026-12-17）**：[実コード原本・仕様比較](VISUAL_INTERACTION_RULE_RESEARCH_20261217.md)・[原本台帳](third_party/visual-interaction-rule-research/MANIFEST.json)。タイトル演出、キャラ選択/反応、同色4方向16mask/変形、背景レイヤーとcover/containの仕様根拠。6固定リポジトリ98原本（コード54、上流テスト/補助/データ19、LICENSE6、その他19）、全98保存後SHA一致。背景fitの上流fixture 2,880件原本取得。既存6キャラ/48反応候補・5色×16接続・背景8群・タイトル時間候補を継承。候補比較と原本取得であり実装/ライブラリ採用/上流テスト実行/素材制作・完成デザインではない。 A-F04/05/06/07/08/09/19及び候補A-F18/20/28へ対応。採否、既存61 ID・新32 ID、オンライン対象外を変更しない。

**01-A実コード根拠（2026-12-18）**：[今回のCPU・対戦管理の仕様根拠と公開実コード](CPU_VERSUS_SOURCE_RESEARCH_20261218.md)・[固定原本台帳](third_party/cpu-versus-rule-research/MANIFEST.json)。原本117点（コード55、テスト/補助32、LICENSE/COPYING7、その他23）、SHA117/117一致、既存との原本SHA重複0、7独立リポジトリ（MIT/ISC/zlib）。合法入力の到達探索、MCTS比較、FIFO/PQ、試合管理と攻撃の相殺/時点、決定的な試験、能力/合体判断を候補として対応。新規20期待値を定義、テスト実行・正式採用は未実施。 A-F01/A-F03/A-F16候補/A-F17/A-F32に対応。旧61 ID／追加32 ID＝必須14・対象外1・候補17を維持。採否未変更。

**最新採否（2026-12-18）**：**2026-12-18 ユーザーの明示承認の履歴（今回の削除指示前）：** 協力プレイ、チーム対戦、3人以上の同時対戦、多言語対応、キャラクターの解放条件（全キャラクターを最初から使用可能）、対戦途中のセーブ・終了後の復元の6項目を製品対象外とする（A-F25/29/30内の部分除外）。CPU対戦、同一PCローカル2人対戦候補・参加者交代式のローカル大会候補、既存日本語表示・ローカル実績候補、プレイ中のポーズ/再開、単独/練習の中断保存候補・ストーリー章間進捗候補、リプレイ・戦績・即再戦候補、固有特殊能力・新規論理合体はこの除外に含めない。 A-F24オンライン/LAN対戦・対戦ルーム・オンラインランキングの既確定除外も維持。他の採否・具体数値・世界観は今回の承認範囲外。 32IDは必須14、全体対象外1、部分除外承認3、その他候補14として照合。旧61 IDは保持。

**2026-12-18 ユーザー承認の履歴（今回の削除指示前）：** 「除外確定の6項目とオンライン対戦以外は、前回提示した採用案（ローカル2人対戦・練習・ストーリー・背景変更・リプレイ等）で進めてよろしいですか？」に「はい、その採用案で進める」と回答。追加32ID＝必須14＋採用17（A-F25/29/30は承認済みの部分除外付き）＋全体対象外1（A-F24）。旧61ID保持。採用範囲は[採用仕様](SCOPE_CONFIRMATION_20261218.md)、初期実装値・ルール境界と対応は[現行ルール・追跡](APPROVED_SCOPE_RULE_TRACE_20261218.md)。設計数値をユーザーが個別に指定した、素材を制作した、実機試験済みとは扱わない。
