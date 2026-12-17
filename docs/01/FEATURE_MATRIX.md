# 01 機能・制作準備台帳（01-F確定、2026-12-16）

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
| RULE-008 | 難易度 | 速度推移、入力受付、固定猶予 | 採用 | 固定36/3tick・固定猶予30tick。速度上昇・難易度選択は不採用。／[RULE_SPEC.md](RULE_SPEC.md)・[MODE_SCOPE.md](MODE_SCOPE.md) | 01設計・資料確定、製品未実施 |
| RULE-009 | モード | とことん・時間制限・練習 | 採用 | 一人用とことんのみ。時間制限・練習・特殊モードなし。／[RULE_SPEC.md](RULE_SPEC.md)・[MODE_SCOPE.md](MODE_SCOPE.md) | 01設計・資料確定、製品未実施 |
| RULE-010 | 対戦 | ローカル対戦・AI対戦・オンライン・おじゃま | 不採用 | 対戦・AI・オンライン・おじゃまなし。／[RULE_SPEC.md](RULE_SPEC.md)・[MODE_SCOPE.md](MODE_SCOPE.md) | 01設計・資料確定、製品未実施 |
| UI-011 | タイトル | ロゴ、背景、BGM、スタート、設定、ヘルプ | 02必須 | 現行仕様・資料で確定／[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| UI-012 | ゲーム画面 | 盤面、NEXT、得点、連鎖数、ポーズ | 02必須 | 現行仕様・資料で確定／[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md)・[RULE_SPEC.md](RULE_SPEC.md)・[MODE_SCOPE.md](MODE_SCOPE.md) | 01設計・資料確定、製品未実施 |
| UI-013 | ゲーム結果 | ゲームオーバー、リトライ、タイトル戻り、ハイスコア | 02必須 | 現行仕様・資料で確定／[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md)・[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md) | 01設計・資料確定、製品未実施 |
| UI-014 | 設定画面 | 音声、画像、操作、保存、初期化への導線 | 02必須 | 現行仕様・資料で確定／[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md)・[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md) | 01設計・資料確定、製品未実施 |
| UI-015 | 説明画面 | 操作説明と実際のキー割当て同期 | 02必須 | 現行仕様・資料で確定／[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md)・[CONTROL_SPEC.md](CONTROL_SPEC.md) | 01設計・資料確定、製品未実施 |
| UI-016 | エラー画面 | 破損素材・容量不足・拒否・読み込み失敗時の通知 | 02必須 | 現行仕様・資料で確定／[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md)・[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md) | 01設計・資料確定、製品未実施 |
| UI-017 | アクセシビリティ | コントラスト、色の識別、演出軽減、フォーカス | 02必須 | 現行仕様・資料で確定／[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| UI-018 | 多言語 | 日本語以外の切替 | 不採用 | 日本語のみ。／[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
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
| AUDIO-029 | ボイス | 読み上げ・掛け声・個別差し替え | 不採用 | 専用ボイス・読み上げ・移動SEなし。ユーザー音源差し替えは維持。／[AUDIO_AND_CHAIN_SPEC.md](AUDIO_AND_CHAIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| IMG-030 | 色別ぷよ | 各色画像、ファイル選択、プレビュー、復元 | 02必須 | 現行仕様・資料で確定／[IMAGE_AND_SKIN_SPEC.md](IMAGE_AND_SKIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| IMG-031 | 状態別ぷよ | 落下・連結・消去・影・NEXTへの適用方式 | 02必須 | 現行仕様・資料で確定／[IMAGE_AND_SKIN_SPEC.md](IMAGE_AND_SKIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| IMG-032 | 画像品質 | 透過、比率、拡大、描画補間、負荷 | 02必須 | 現行仕様・資料で確定／[IMAGE_AND_SKIN_SPEC.md](IMAGE_AND_SKIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| IMG-033 | 画像エラー | 巨大・破損・不正形式・欠損時代替表示 | 02必須 | 現行仕様・資料で確定／[IMAGE_AND_SKIN_SPEC.md](IMAGE_AND_SKIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| IMG-034 | タイトル素材 | ロゴ・背景・メニュー・UI・結果画面 | 02必須 | 現行仕様・資料で確定／[IMAGE_AND_SKIN_SPEC.md](IMAGE_AND_SKIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json)・[SCREEN_FLOW.md](SCREEN_FLOW.md)・[UI_WIREFRAMES.md](UI_WIREFRAMES.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| IMG-035 | 演出素材 | 消去、連鎖、全消し、落下エフェクト | 02必須 | 現行仕様・資料で確定／[IMAGE_AND_SKIN_SPEC.md](IMAGE_AND_SKIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| IMG-036 | 一括テーマ | プリセットやスキン一括差し替え | 不採用 | テーマプリセットは非採用。38枠の明示一括割当ては必須として維持。／[IMAGE_AND_SKIN_SPEC.md](IMAGE_AND_SKIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| IMG-037 | ユーザー背景 | 背景画像の差し替え | 不採用 | 背景画像は標準UI制作のみ、ユーザー背景変更なし。／[IMAGE_AND_SKIN_SPEC.md](IMAGE_AND_SKIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json) | 01設計・資料確定、製品未実施 |
| INPUT-038 | PC操作 | 左右・回転・落下・ポーズ・決定・キャンセル | 02必須 | 現行仕様・資料で確定／[CONTROL_SPEC.md](CONTROL_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| INPUT-039 | キー設定 | キー再割当て、重複防止、デフォルト復元 | 02必須 | 現行仕様・資料で確定／[CONTROL_SPEC.md](CONTROL_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md)・[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md) | 01設計・資料確定、製品未実施 |
| INPUT-040 | 連続入力 | 長押し、左右同時、連打、回転中入力 | 02必須 | 現行仕様・資料で確定／[CONTROL_SPEC.md](CONTROL_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| INPUT-041 | フォーカス | タブ移動・キー押下保持・テキスト入力との競合 | 02必須 | 現行仕様・資料で確定／[CONTROL_SPEC.md](CONTROL_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| INPUT-042 | スマホ操作 | スマホ・タブレット・タッチ専用ゲーム操作 | 不採用 | スマホ・タブレット専用操作・仮想タッチパッドなし。／[CONTROL_SPEC.md](CONTROL_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| INPUT-043 | ゲームパッド | 十字キー・スティック・ボタン、接続、再割当て、再接続、複数台 | 02必須 | 現行仕様・資料で確定／[CONTROL_SPEC.md](CONTROL_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md)・[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md) | 01設計・資料確定、製品未実施 |
| SET-044 | 設定保存 | 変更、プレビュー、確定、再起動復元、初期化 | 02必須 | 現行仕様・資料で確定／[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md)・[AUDIO_AND_CHAIN_SPEC.md](AUDIO_AND_CHAIN_SPEC.md)・[ASSET_REPLACEMENT_SPEC.md](ASSET_REPLACEMENT_SPEC.md)・[ASSET_MANIFEST.json](assets/ASSET_MANIFEST.json)・[IMAGE_AND_SKIN_SPEC.md](IMAGE_AND_SKIN_SPEC.md) | 01設計・資料確定、製品未実施 |
| SET-045 | 画像・音声保存 | ブラウザ内バイナリ保存方式、容量管理 | 02必須 | 現行仕様・資料で確定／[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| SET-046 | 破損時復旧 | 無効ストレージ、容量超過、マイグレーション | 02必須 | 現行仕様・資料で確定／[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
| SET-047 | 設定輸出入 | JSON/zip等のエクスポート・インポート | 不採用 | 自動輸出入・端末同期なし。手動バックアップ説明。／[SETTINGS_AND_STORAGE_SPEC.md](SETTINGS_AND_STORAGE_SPEC.md)・[UI_PC_SUPPLEMENT_20261216.md](UI_PC_SUPPLEMENT_20261216.md) | 01設計・資料確定、製品未実施 |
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
