# 01-B｜公開コード・技術・ライブラリの再選定実績（2026-12-16）

**現行対象（2026-12-16 ユーザー明示）：PCゲームのみ。スマホ・タブレット・タッチ専用操作は非採用。従来のPCブラウザ、キーボード・マウスによる設定、PC表示・アクセシビリティを維持。過去のスマホ関連の記述・研究結果は履歴であり現行の採用・合格条件ではない。**

対象は工程01-Bのみ。01-A確定仕様を維持。前回のGrid単独採用案を再評価し、未収集だった重力・得点・入力・音声・保存の実ソースを追加した。02ゲーム本体は制作していない。

## 原本の取得と適合比較
| URL／固定版 | 検査ファイル | コード／素材権利 | 機能一致・問題・再現 | Web適合・変更容易性 | 判断 |
|---|---|---|---|---|---|
| [PuyoSim](https://github.com/puyonexus/puyosim/tree/7f009eb6419bb41be5232e016ca3f59081dffe8a) 4.3.0 | LICENSE, package.json, resources/scripts/simulator.js | MIT、付属画像・音声・チェーン集は採用外 | 隠し段除外、同色別群の得点、重力。既存盤面18件で重力・得点一致。単体ではリアルタイムの操作・固定なし | 全体はjQuery 3.5.0・Bootstrap 3.3.7・Clipboard 1.7.1・Webpack 3.8.1、PHP/SQLiteも必要な構成。独立したdropPuyoと得点関数は限定流用可能 | 重力・得点の既存関数を優先再利用候補。全体導入は不採用 |
| [PuyoW](https://github.com/HJOW/puyow/tree/c9779394bdf607d4c8c32136b8dda4111fd9e4f6) 0.4.137 | LICENSE, package.json, src/js/puyow.jsから13関数＋10定数、tests/test01_core.spec.js | Apache-2.0、選択抽出の出典・著作権明示、元のNOTICEは指定パス404、素材権利未確認のため使用しない | findExplosionGroupsOnBoardの隠し段除外・群分離、18盤面全一致。回転6ケース中3件不一致（床蹴り・初回即反転・軸の14段侵入）。音声URL正規化は最大200文字で長いdata URLに不適 | 単体関数には他依存なしのものもあるが、全体は25行、オンライン/AI/音声/各画面が混在する。回転関数は音・通信・リプレイを呼ぶ | 連結検出の再利用候補、回転・保存・音声の無変更流用と全体導入は不採用 |
| [どぱぷよ](https://github.com/pecology/dopapuyo) | README, package.json, 公開構成 | LICENSEの取得404、明示的な再利用許諾未確認、非商用ファン作品 | 通系得点・盤面ロジックの分離、タッチ、PWA、瞬間配置・時間競争・undoが本作と異なる。実行未検査 | TypeScript/Vite/Vitest、ブラウザ向け。権利確認できないコードは移植不可 | 方式比較のみ |
| [JS Puyo](https://github.com/acbullen/js-puyo) | README, package.json | LICENSE取得404、packageのISCは別名JS-Tetrisを参照しているためこの作品全体への適用不明 | ブレーカーぷよで消す別ルール、EaselJS、ピクセル衝突。実行未検査 | 旧Webpack 2依存・仕様差大 | 不採用 |
| [Veltris](https://github.com/fakerhog15/veltris) | README | LICENSE取得404 | 4/6/14色・加速・hold/hard dropの説明。実ソース未取得 | 静的Web候補、流用権利未確定 | 比較のみ |
| [セガ公式教材](https://puyo.sega.jp/program_2020/)／[Monaca](https://edu.monaca.io/puyo) | 公式公開案内、[利用条件掲載のソースコードPDF](https://puyo.sega.jp/program_2020/dl/puyo-programming-code.pdf#page=2)への公開検索結果 | 教材固有の利用条件、未承諾第三者へのコード開示の制限が検索結果に明記。MIT等のOSS許諾ではない | 教材は操作・落下・得点・画像音声の学習用途。公開GitHubへの再配布条件を確定できていない | JavaScriptだが許諾優先 | 公開本体へコピーしない |
| [howler.js v2.2.4](https://github.com/goldfire/howler.js/tree/v2.2.4) | LICENSE.md, package.json, src/howler.core.js | MIT、音源なし | Web Audio/HTML5 Audio、loop、volume、unload、autoUnlock、音声形式明示が可能。実ブラウザ再生比較未実施 | runtime追加依存なし、単体ライブラリ。Blob URLの拡張子なしではformat指定が必要 | 音声管理の有力再利用候補（旧Native限定を保留） |
| [idb-keyval v6.3.0](https://github.com/jakearchibald/idb-keyval/tree/v6.3.0) | LICENCE, package.json, src/index.ts | Apache-2.0、素材なし | setManyの単一readwriteとtransaction完了待機、updateの同一transaction内read→write、Safari接続close後のキャッシュ破棄を原本確認。Blob/再起動/容量失敗の実証なし | runtime依存なしのTS。配布dist又はビルドが必要。Native IndexedDBと比較 | 保存・ハイスコアatomic max更新の有力候補（未確定） |

比較元：PuyoSim、PuyoW、dopapuyo、JS Puyo、Veltris、Sega、Monaca、howler、idb-keyval。先行のsergiss、shjang、lumapuyo、lys、Phaser、idbを上書き削除しない。追加依存0を絶対条件にしない。

## 実際に取得・保存したファイル
- `third_party/puyosim-tech-research/` 3原本：LICENSE eeaf22f20477939325b8a516d93f567f79d66dd0、package.json a3f77c406954c72a806da3092dd0ab793ac45018、simulator.js e999e6d54716a89e5bd00665faae9dcdba96afbe。元Blob一致3/3。
- `third_party/puyow-tech-research/` 原本3件 LICENSE 261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64、package.json e0a7d699eda11af61e66fcfb653f49c07d6165cd、test01_core.spec.js 919b3e8783b870a4c38da38589b766438f8f1fe2。選択抽出1件 selected-functions.js.txt fe78d803e8e14c22ce63f55a2834768fcb22a1a3（原本f5bc31531bf6b895b9a89de2a3e460600e6d378f、出典行を明記）。抽出は全ファイル原本と区別。3原本・抽出1件を再取得確認。
- `third_party/howler-2.2.4/` 3原本 LICENSE.md 29686f511f6fbe01c49365d7cea7469180fe89b3、package.json 82ea2c02f3077bb9a48bbe7b2470c8b7a6dbee3c、howler.core.js 5198bdfcd09ee0cf8ae7135c9e455cc493873fc3。元Blob一致3/3。
- `third_party/idb-keyval-6.3.0/` 3原本 LICENCE e234988309ac5645fdf88a85156381bbb6820dbe、package.json fef939b9ed0388cc13d84296449045ae5ed0194c、src/index.ts 229e9c9e4ed43e05c3e44fbbc6b27f75a26f9084。元Blob一致3/3。
- 計12原本、選択抽出1件。ライセンス本文を保存した。研究用保管であり製品実行依存に追加していない。

## 今回の実行結果
1. [combined-upstream-tech-probe-20261216.json](test_data/combined-upstream-tech-probe-20261216.json)：上流のPuyoW連結検出とPuyoSimの重力・得点関数をV8で実行。アダプタで上下座標変換とFieldアクセスを接続。既存7高連鎖、外部正解4、代替5連鎖7の合計18盤面。段階数・各段階得点・各段階消去数と重力後盤面が18/18一致（19連鎖9件、9連鎖1件、1連鎖1件、5連鎖7件）。PuyoW係数32/32一致。上流のゲーム全体は未実行。最初の得点関数抽出の括弧不足でSyntaxError、抽出範囲修正後成功。
2. [puyow-rotation-compatibility-20261216.json](test_data/puyow-rotation-compatibility-20261216.json)：上流activeCells/canPlace/rotateActiveを実行、音・リプレイ・通信コールバックはstub。普通回転、左右壁蹴りは3/3一致。床蹴り、初回の回転失敗時の即180度反転、軸14段侵入の3/3不一致。無変更での回転流用は不可。上流ソース・アダプタ・入力・期待値・観測値を保存。
3. 実環境でNode v22.16.0、Chromium 144.0.7559.96、TypeScript 5.8.3を確認。raw.githubusercontent.com取得はcurl 6 DNS解決失敗。別経路のGitHub接続で原本取得成功。ローカルHTTPサーバでPlaywright Chromiumを実行し、Page.gotoがERR_BLOCKED_BY_ADMINISTRATOR。IndexedDB実保存に到達せず、ライブラリのバグと断定しない。制限回避はしない。
4. howlerとidb-keyvalの実ブラウザ動作、PuyoW付属テストの実行、全候補の脆弱性監査は未実施。既存の未確認結果を今回合格と扱わない。

## 採用判断の現状と次の作業
Grid単独案に比べて連鎖群・重力・得点の再利用候補を実動作で確保できた。回転の3条件不一致は原本を変えず再現し、回転・固定・入力時計・状態進行に適合する別既存コードを継続探索する。音声・BGM・素材差し替え・保存・描画・PC入力の既存部品の統合容易性、依存・配信・権利・実環境比較を完了後に採用版を確定する。現時点では02のコードは変更していない。01-B未合格、01ゲート1/16を維持。01-C以降に移行しない。
