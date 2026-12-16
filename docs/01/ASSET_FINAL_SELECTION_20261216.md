# 01-C 最終素材仕様判定（2026-12-16）

対象は01-Cのみ。01-A/Bの合格を維持し、ゲーム本体・公開設定・後続工程は変更しない。

## 実収集・実検査
- 新規バイナリ28件（PNG5、通常/連鎖SE21、BGM2）。新規28/28再取得・完全性合格。PNG全CRC・IDAT/tRNSの原形保持、OGG全ページCRC・BOS/EOS・連続ページ・終端・寸法/時間、元Blob/保存先の一致を検査。旧素材20件の検査は履歴を引継ぎ、現在のGitHub一覧で全48件のファイル名/Blob/サイズ一致を実確認。
- 差し替え枠38：連鎖SE19（異なる19 Blob）、通常SE11、画像5、BGM3（標準2曲）。38/38の元素材メタデータは設計上限内。各枠に用途・形式・数/寸法/時間・入手/制作方法・権利・差し替え画面・保存キー・例外処理・既存テスト参照を設定。UI制作仕様15項目、参照した既存テストID欠落0。
- 原典のライセンス資料3件を追加保存し元Blob一致：`assets/licenses/kenney-interface.txt`、`assets/licenses/qubodup-mirror-LICENSES.md`、`assets/licenses/qubodup-mirror-SHA256SUMS.txt`。SHA256SUMSはミラー資料の原本であり、当該ハッシュを今回再計算したとは扱わない。Kenneyおよびqubodupの原典CC0表示と保存元の対応を確認。
- 確定資料の再取得時点のBlob：
  - ASSET_REGISTER.md : bc5afbb04dd25777b6cfc60564f07b1453120982
  - AUDIO_AND_CHAIN_SPEC.md : 19a34950bb2492d472d3617f8d3b2db955ef9a05
  - IMAGE_AND_SKIN_SPEC.md : a9e318c734cd37c93d07938470b7fb4951936d5d
  - ASSET_REPLACEMENT_SPEC.md : 33b5bb1dbd7102268e081c138ddbeb26e4bd1240
  - assets/ASSET_MANIFEST.json : e5c0a0cbfe91875b2d1f09688f4ad71f01d933d4
  - assets/licenses/kenney-interface.txt : 1fc5acf8243a8ac899403e7297f8c5efdc4258f2
  - assets/licenses/qubodup-mirror-LICENSES.md : 3daf00676567d4a56c7c0e4c8c1a2207fbbaffb9
  - assets/licenses/qubodup-mirror-SHA256SUMS.txt : 1cd39fa153dc1e539732d0736ff11c34ab87067f

## 既存ロードマップの01-C判定との照合
| 対象 | 決定内容 | 成果 | 判定 |
|---|---|---|---|
| 連鎖SE | chain.1～19個別、19異なる実素材、未指定/共通/無音/破損/範囲外、試聴・初期化・一括割当て、通常SE11枠、音量・重なり・優先・形式/尺/容量・自動再生と演出同期 | AUDIO_AND_CHAIN_SPEC.md／ASSET_REPLACEMENT_SPEC.md／ASSET_MANIFEST.json | 設計合格 |
| BGM | 3個別枠・標準2曲、全画面状態割当て、初回操作・停止再開・ループ・試聴・復元・無音・フェード採否、2曲の原本取得 | AUDIO_AND_CHAIN_SPEC.md／ASSET_MANIFEST.json | 設計合格 |
| 色別ぷよ画像 | 5個別ID・同一128×128形状と透明度・共用状態・影・色識別、PNG/寸法/容量、contain、プレビュー・一括割当て・標準戻し・エラー | IMAGE_AND_SKIN_SPEC.md／ASSET_REPLACEMENT_SPEC.md／ASSET_MANIFEST.json | 設計合格 |
| その他UI全素材 | 15種類の用途・数量・寸法/レスポンシブ・作成方式・権利・例外、ロゴ仮称、CSS/DOM/Canvas等、素材の差替え採否、フォント・favicon・OG | IMAGE_AND_SKIN_SPEC.md／ASSET_MANIFEST.json | 設計合格 |
| 権利・取得・保存 | 公式CC0原典、ミラー固定版・原本/派生SHA・保存/再取得、48件一覧一致、38枠のID別保存・例外、旧MP3非採用 | ASSET_REGISTER.md／assets/PROVENANCE.md／ASSET_MANIFEST.json | 設計合格 |

元の01-C判定条件「全ての必須音源・画像について用途／形式／数・寸法／入手・作成方法／著作権／差し替え画面／保存方法／例外時の扱いが決まっている」を維持。標準素材・候補または制作仕様を全用途に確保したため素材選定・仕様判定合格。16ゲートのうち01-Cに該当する連鎖SE・色別画像・BGM・素材確保の4項目を合格にする。01-A/Bを含め6/16。画面全体の導線、操作、全設定保存と移行、追加機能採否、横断照合、実環境、02ロードマップ等のゲートはまだ未達。

## 限界と設計判断
標準BGMは2つの音源を3枠に割当て（タイトル/結果は同じ標準曲、各枠の独立差し替えは可能）。5色パレット、初期音量、入力上限、音声優先順位、UIの自作制作仕様はユーザーが数値指定したものではなく今回の設計判断。ボイス、移動SE、個別UI背景・テーマ差し替え、BGMフェードは初期不採用。既存必須機能を削除していない。48件の構造・SHAと38枠の設計検査は、実際の聴感、ループ継ぎ目、音声/画像の全実デコード、標準素材のWAV変換、ゲーム同期、永続保存の合格ではない。02の検証で実行する。旧Level Theme原典アクセス失敗、raw直接取得DNS失敗、ボードゲーム5色の人型形状不適合を別経路（固定ミラー、CC0灰色球のパレット派生）で解消。原典から直接バイナリ取得・比較は未実施。完成ゲーム未制作。次は01-D。


## 01-C再照合・現行判定（2026-12-16）
- 01-B再選定後、既存成果を再照合。現在のGitHub treeにて素材48/48件のSHA・サイズ、差し替え枠38/38の参照元SHA・サイズ・用途/形式/制作方法/権利/画面/保存キー/例外/試験参照、UI制作15/15項目の必要欄、試験ID欠落0を確認。19連鎖SEは19異なるBlob、画像5、通常SE11、BGM3枠/2曲。3権利資料の既存SHAを再照合。製品実行試験は0件。
- CC0原典表示を検索取得本文で再確認： https://kenney.nl/assets/puzzle-pack-2 、https://kenney.nl/assets/interface-sounds 、https://opengameart.org/content/two-simple-game-music-loops 、https://creativecommons.org/publicdomain/zero/1.0/ 。素材サイトの直接openはアクセス不可だったため検索取得本文と保存済み権利資料を使用。原本直接ダウンロード・聴取・復号は今回未実施。代替候補の旧MP3は配布しない。
- 現行PC専用範囲に合わせIMAGE_AND_SKIN_SPECのモバイル文言、AUDIO_AND_CHAIN_SPECのタップ、素材manifestのタッチUI説明を訂正。キーボード・PCゲームパッドの両方を維持、画像/音/BGMの差し替え数・上限・他仕様は変更しない。
- 既存01-Cの全4ゲート合格。合計6/16。次は01-D。標準素材の最終デザイン・実音質・製品動作は02の既存検証対象。


## 追加補強
[素材制作補強](ASSET_PRODUCTION_REFERENCE_20261216.md)・[照合台帳](ASSET_PRODUCTION_REFERENCE_20261216.json)に変換・UI/演出参照を追加。原本12件、素材48/48再照合、試聴・製品試験なし。01-C設計条件維持。
