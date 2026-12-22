# 01-E｜Windows配布・検査用成果物・費用・安全

**作業位置：01-E｜検証資料・公開環境・非機能要件の収集（2026-12-22 JST）。** 現行対象 Windows 11 x64 .exe、B「紙とインクの絵本庭園」、プレイヤー対CPU、採用した固有能力・論理合体・全残存機能。01-A～Dの承認範囲・既存原本/数値/旧54テストID維持。オンライン/LAN、人対人、ローカル大会、お気に入り、協力/チーム/3人以上、多言語/解放条件、CPU対戦途中終了後復元、スマホ専用は混入防止のみ。資料と検査データのみ。製品・CI・既存試験ソース・ロードマップ変更なし、02/03停止。

正式配布は03のみ。02ではWindows標準runnerで配布候補をpackager生成→検査（exe・同梱DLL・資産・ライセンス・manifest SHA256・OS・実版本体）→Win11実機へ内部artifactとして引き渡す。公開repoの利用条件と標準runner/保存の現在の料金を実行前に確認し、追加契約/課金や署名購入はしない。

- 旧本体・ビルド固定方式を継続、同梱runtimeとゲーム内容/初回読込容量を分ける。配布物に研究原本・QA fixture・ユーザーBlob・機密/ソースマップを混入させない。権利確認済み素材・必要ライセンス/NOTICE・操作説明だけ含める。
- custom scheme chainpuzzle://local/puyopuyo/ の許可パスのみ、異常URL/encoded traversal/range/host/外部navigation/権限/Nodeアクセス・CSPを[ E-WIN-SECURITY ](qa-20261222/case-extension.json)で検証。実exeのオフライン起動と保存再起動、フォーカス/音/入力を検査。
- 署名未契約・未署名を正確に記録、利用者のセキュリティ設定を無効化しない。SmartScreen/Smart App Controlで実行阻止ならBLOCKED、許諾された署名/配布手段の判断が必要。正式配布前の説明/操作/再取得確認も03。
- 既存GitHub Pages方法、外部ブラウザ対応は現行対象外の履歴。課金/サーバ外部通信0、アカウント不要。既存本体・CI・配布設定の実変更なし。

外部根拠：[Electron automated testing](https://www.electronjs.org/docs/latest/tutorial/automated-testing)、[Electron security](https://www.electronjs.org/docs/latest/tutorial/security)、[Microsoft SmartScreen reputation](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation)、[GitHub Actions billing and usage](https://docs.github.com/en/actions/concepts/billing-and-usage)。料金/署名/認証を保証せず実行前再確認。

---

## 旧仕様・検査証拠（履歴、現行差分と矛盾する場合は上記優先。他は保持）

# 01-E GitHub Pages公開方式・費用・検査方針（2026-12-16確定）

**現行対象の変更（2026-12-17・ユーザー確認済み）：Windows 11 x64用デスクトップ `.exe`。外部ブラウザ（Safari/WebKit・Chrome/Edge/Firefox）とMacは製品対応・必須検証対象外。既存のゲーム本体と固定素材・保存・操作をElectron同梱Chromiumで利用する。旧PCブラウザ/GitHub Pagesの採用記録・実行証拠は履歴として保持し、現行配布/検査の指示として使用しない。現行仕様は [WINDOWS_DESKTOP_TARGET](../02/WINDOWS_DESKTOP_TARGET.md) を優先。**
以下の2026-12-16ブラウザ/Pages関連表・旧実績は歴史資料。現行Windows exeの検査・配布条件は上記仕様を使用し、旧基準の機能・数値・試験回数は維持する。

**対象範囲の訂正（2026-12-16 ユーザー明示）：PC向けゲームのみ。既存のPCブラウザ方式を維持し、スマートフォン・タブレット・タッチ専用ゲーム操作は非採用・検証対象外。PCキーボード、マウスによるメニュー/設定、PCの表示・アクセシビリティは維持。ゲームパッドはユーザー明示によりPC版の必須機能（キーボード操作も維持）。過去のスマホ関連資料・試験は歴史的証拠として保持し、現行必須条件にしない。**

対象 wakazo1985/puyopuyo。2026-12-16にGitHub APIで private=false、default_branch=main、has_pages=false、size=5333（APIのKB）、admin/maintain/push=trueを確認。Pages設定・公開・Actions作成は行っていない。

## 採用方式
| 方式 | 採否と根拠 |
|---|---|
| main root | 不採用。調査資料、研究データ、未採用素材、第三者原本と公開物が混在しやすい |
| main /docs | 不採用。docs/01の研究資料とテストデータを公開サイトへ混入させる |
| GitHub Actions custom | 不採用。専用ビルド/デプロイワークフローは初期不要、追加費用・実行制限を回避。branch Pages自体のGitHub管理デプロイは実行される |
| **gh-pages 専用ブランチ root** | 採用。02ではmain内の dist/ をローカルステージングに用い、03で検査済みdistだけをgh-pages rootへコミットし、Settings→Pages→Deploy from a branch→gh-pages/(root)。.nojekyllを含める。新規branchは03で作る |

想定URL https://wakazo1985.github.io/puyopuyo/ （現在は公開未確認・未有効）。独自ドメイン・有料ホスト・外部API・商用取引・ユーザー登録・データ送信なし。無料公開リポジトリの非商用独自連鎖パズル。公式ゲームをコピーしたサイトではなく独自画面/素材/OSS許諾部品による別作品。公式と無関係と明示、公式ロゴ/キャラ/音声は使用しない。

## 02の構成と03へ渡すファイル
main: src/、tests/、docs/01/（研究のみ）、dist/（検査済み製品候補）。実際の制作ファイルの詳細順は01-G/02で確定。distには index.html、.nojekyll、404.html、assets/（01-C採用素材のみ）、app/（固定版JS/CSS/モジュール）、licenses/、THIRD_PARTY_NOTICES、操作説明/変更履歴/公開バージョンを含む。配布版のHowler2.2.4とidb-keyval6.3.0（固定版TSを5.8.3でESM化）と上流の利用部分のみ。非採用・研究用音/画像・原本リポジトリ一式・テストfixture・ユーザーのローカルBlob・秘密情報をdistへコピーしない。公開物≤32MiB（ゲーム設計値）、同梱資産のSHA256台帳・作者/権利・変更通知・使用版と対応。license一覧をクレジットUIとdistに同梱。
- index.htmlからの参照は ./app/...、./assets/... など相対URL。ES module内部の素材解決は new URL(相対パス,import.meta.url) 等で配信先サブパスを維持。SPAルーティングや外部CDN不要。404画面から ./ または明示のサイト基点へ安全復帰、深いURLを前提にしない。
- JS/CSS・標準素材の公開URLに内容ハッシュまたは統一build versionを付ける（index.htmlはversionごとの一貫した参照）。同一バージョンを変更しない、旧キャッシュ混在による失敗は再読み込み案内。ブラウザHTTPキャッシュはホスト管理、独自Cache-Controlを設定できると仮定しない。Service Worker/PWA不採用。ページ未ロード時の完全オフライン動作は保証しない。起動済みのローカルプレイはネットワーク断で継続、未読込標準素材は代替。
- 02は `python -m http.server 8000 --bind 127.0.0.1 --directory stage` のstage/puyopuyo/にdistを置き、http://127.0.0.1:8000/puyopuyo/ で相対パス、初回/再読込、404、キャッシュ混在、通信断、IDBを検証。現在のChatGPTローカル遷移は管理者制限の既知障害。許可された開発PCで実行し、無断で制限回避/公開しない。02のローカルHTTPはHTTPS公開検証と別、03の実HTTPS試験必須。
- 03でgh-pages作成・版固定・Pages設定→公式デプロイ成功ログ→実URLのHTTPS、全必要ファイル200/304、初回/再読込、404、対象PCブラウザ、音声unlock、IDB、クレジット、ユーザー素材外部送信0、旧版復帰を再検査。新リリース不良時は直近合格の配布コミットに通常のrevert/新コミットで戻す（履歴書換えなし）。公開未成功なら完成扱いしない。

## 無料運用の制約
GitHub Freeの公開repoでPages利用可。公式制限：ソース推奨1GB、公開物最大1GB、デプロイ10分、帯域ソフト100GB/月、branch方式ソフト10build/時、429の可能性。追加契約なしで静的非商用ゲームに使用。32MiBは本作のさらに小さな上限、初回転送3MiBを目標に遅延読込、WAV fallbackは必要時取得。研究repoも肥大化させない。制限到達/障害時に有料サービスへ自動切替しない。大容量生成fixtureは再生成スクリプトとSHA/メタデータを保存し、配布/研究repoに数十MiB単位の同一データを追加しない。
公式資料（2026-12-16確認）：https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site 、https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits 、https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site 、https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages 。TC-P01/P03/P05、TC-S04で検査。現時点の公開URL稼働・HTTPS・ゲーム本体の実行は未検証。



## 現行公開条件再確認
2026-12-16 GitHub API: private=false, default_branch=main, has_pages=false, admin/maintain/push=true。無料の公開repo・専用gh-pages方式を維持。公式Pages制限とbranch設定を再確認。設定・公開は未実施。

---

## 旧調査履歴（上記確定仕様を優先）

# 01-E GitHub Pages公開方式の調査（公開未実施）

更新：2026-12-16。調査対象リポジトリは `wakazo1985/puyopuyo`（public）。**ページ公開設定・Actions作成・ゲーム配置は未実施。**

## GitHub公式資料
https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

確認した選択肢：
1. branchのルートを公開（`main`、`/(root)`）。
2. `main` の `/docs` ディレクトリを公開。
3. ビルド成果物をGitHub Actionsで公開。

ゲーム本体をroot直下に置く場合、資料は `docs/01` に置くことができるが、GitHub Pagesの設定は**03で公開する時点**まで変更しない。ビルド方法未確定のため上記の採否は未決定。

## 02で準備するもの
- `index.html`（または成果物のエントリ）と必要なJS/CSS/画像・音声。
- `/puyopuyo/` 以下への配信を考慮した相対URL設計。
- 開発環境・ビルドの手順、ソース・公開物の配置場所。
- ブラウザが最初の操作前に音を再生できない場合の処理。
- 正規・差し替え済み素材の利用権利とクレジット。
- 404、ローカル保存、キャッシュ更新、HTTPS、対象PCブラウザでの読み込みの検証。

## 禁止・保留
- 01の段階で公開済みと宣言しない。
- オンライン対戦・共有ランキングが静的配信だけで実現するとは断定しない。
- 有料サーバー・独自ドメイン・有料ビルドサービスを勝手に導入しない。

**完了条件**：02で必要な公開用成果物・手順・検証基準を定義し、03の作業内容と分離する。

**2026-12-16 追記：ユーザー指定によりPCコントローラー対応を必須とする。キーボードを維持、スマホ・タブレット専用操作は非採用。旧ゲームパッド非採用判断は履歴であり現行の合格条件ではない。**
