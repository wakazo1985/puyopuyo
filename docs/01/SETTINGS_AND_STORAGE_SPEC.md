# 01-D｜設定・素材・記録保存仕様（2026-12-22 更新）

**現行対象：Windows 11 x64 デスクトップ .exe（Electron 同梱 Chromium）、日本語、キーボード・ゲームパッド必須、マウスはメニュー・設定等。** [01-A現行承認範囲](APPROVED_SCOPE_RULE_TRACE_20261218.md)・[01-C現行素材仕様](ASSET_FINAL_SELECTION_20261218.md)・[Windows対象](../02/WINDOWS_DESKTOP_TARGET.md)を優先。人対人・オンライン/LAN・大会・お気に入り・その他既確定除外は追加しない。以下は01-Dの資料仕様であり製品実装/実機試験とは異なる。

[10記録分類・92差し替えID・移行/検証/バックアップ](design-20261218/storage.json)が正本。旧38Blob・旧値・最高記録を保持。物理IndexedDB v1、records store、論理schema2、settings/gamepad v2。idb-keyvalの01-B採用版維持、同一transactionで更新。旧外部ブラウザと新Windows origin間の自動移行を主張しない。

| 分類 | 保存対象 |
|---|---|
| meta / settings | 版・revision・容量・epoch / 音量・入力・表示・Bテーマ・条件・前回選択 |
| record / stats | 従来単独最高点 / 条件別戦績・実績 |
| history / replay | 試合結果一回 / seed・論理入力・CPU入力・能力/合体・整合値 |
| story / resume | キャラ別章間のみ / 単独・練習・課題のみ安全境界 |
| problem / asset | 問題と合法解 / 旧38＋追加54 ID候補・個別Blob |

- プレビューは一時候補。検証→適用確認→commit/abort→再読込、成功まで旧状態維持。個別/一括選択と初期化、テーマ初期化と素材、記録epoch分離。unknown schemaは読取専用、保存中の再入禁止、10秒超不明時はDB再取得して再試行の重複を防ぐ。
- 旧素材合計64MiBと旧枠復号制限維持。新記録総量16MiB、1リプレイ2MiB、バックアップ112MiBは初期設計上限（後の実測必須）。新素材のサイズ/時間制限はJSON。記録自動消去なし。厳密なJSON/manifest/base64/実デコード/hash/容量検証後に対象だけ原子的復元。SHA-256は偶発破損検出で署名ではない。
- オフライン・サーバ送信なし。対戦途中の保存なし。日本語・旧音/SE/画像・操作/表示・声/字幕/軽減/背景・全設定カテゴリを保つ。実移行・権限・エラー・初期化/再起動・Windows実試験は02。

---

## 旧設計原本（履歴・回帰参照。上記現行対象と差分を優先）

# 01-D 設定保存・ローカル素材保存確定仕様（2026-12-16）

**対象範囲の訂正（2026-12-16 ユーザー明示）：PC向けゲームのみ。既存のPCブラウザ方式を維持し、スマートフォン・タブレット・タッチ専用ゲーム操作は非採用・検証対象外。PCキーボード、マウスによるメニュー/設定、PCの表示・アクセシビリティは維持。ゲームパッドはユーザー明示によりPC版の必須機能（キーボード操作も維持）。過去のスマホ関連資料・試験は歴史的証拠として保持し、現行必須条件にしない。**

## 技術選定
01-Bのidb-keyval 6.3.0（固定版・Apache-2.0）を維持し、軽い設定・38素材・最高記録とも**同一専用IndexedDB**に統合する。localStorageとの二重管理は不採用（同期/容量/原子的な複数レコード更新の不整合）。OPFS/Cache Storageは今回は不要、外部API/サーバ/アカウントなし。DB名 wakazo1985-puyopuyo-v1、store records、IDB物理version 1。GitHub Pagesの同一origin別プロジェクトとキーを分離。ストレージ削除・ブラウザ別・private modeでは永続性を保証しない。originを変えた場合は別データになる。参考 https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API 、https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction 、https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria 、https://web.dev/articles/storage-for-the-web 。

| キー | 値・初期値 |
|---|---|
| meta | {schema:1,revision:0,totalBytes:0,slotBytes:{}}、レコード更新順序と容量の台帳 |
| settings | {version:1,master:80,bgm:70,se:80,mute:false,keys:CONTROL_SPECのgame/menu初期10枠,gamepad:{version:1,profiles:[]},symbols:true,reducedMotion:"system",textScale:100} |
| asset:<id> | 01-Cの38 ID別 v1 {mode,displayName,mime,blob,bytes,width,height,duration,channels,version}、初期はstandard、Blobなし。未保存キーはstandardと解釈。 |
| record | {version:1,epoch:0,score:0}。安全整数0～Number.MAX_SAFE_INTEGER。単一ルールの最高点のみ。 |

表示設定：symbols true/false、reducedMotion system/on/off（systemはprefers-reduced-motionに従う、論理時間不変）、textScale 100/125/150%。スマホ専用設定キーは非採用。旧研究用データのtouchMode/touchAlignは未知項目としてUIへ反映しない。難易度・言語・対戦は不採用、UIは日本語。音量数値は整数0～100。BGM/SE個別無音は01-Cのmodeを使用。

## 読込・検証・適用・競合
起動時にmeta/settings/record/既知38キーを読み、保存データ型と各IDの許可mode・実Blob.size・形式/寸法/時間・デコードを検証。未指定や不正値は項目単位で既定値。健全な項目まで消さない。未知キーは描画/再生/設定へ取り込まない。旧未適用プレビューを復元しない。長期読込で操作を塞がないよう保存先未応答を10秒で警告・標準でTITLEへ（遅延応答はgeneration tokenで無効化）。書込み可否確認までは保存操作を無効表示、音声/プレイは継続。
- 候補検証・復号・試聴をトランザクション外で済ませる。変更前revisionと対象レコードのスナップショットを取得。適用開始後は重複保存不可。
- idb-keyval createStoreで同じ専用storeを取得し、複合書込みにはcallbackの同一readwrite IDBTransactionでmeta/対象キーのget→同期request callback内putを行う。トランザクション外のawait（File復号、ネットワーク等）を挟まない。純粋な単一record maxはupdateを使用。複数レコードのsetMany相当の原子性に加えrevisionを同一transaction内で照合し、異なるタブの古い変更を拒否。metaの合計は置換対象の旧bytesを引き新Blob.sizeを加算、64MiB以下、対象の全レコードとmeta更新は一括。台帳不正時は同一storeの既知キーと実Blob.sizeをcursorで照合・再計算して修復、異常レコードは標準代替候補として保持し、同意なく有効な旧Blobや未知版を削除しない。上限超過復旧は選択した素材の標準戻しで可能。
- トランザクションcomplete後だけ成功表示・確定設定変更。error/abort/quota/revision競合では候補未適用、旧状態を保持。revision競合時は再読込を案内（無断上書きなし）。同時タブの変更は設定を再度開く/復帰する時にrevision比較、進行中ゲームへ途中で強制反映しない。最高点だけ別keyのatomic max。cross-tabで新規設定取得しても入力を保持したまま切り替えない。
- 10秒超書込み未完は状態不明と表示し、可能ならtransaction.abortを試み、complete/abort確認後のみ再試行可能。成功/失敗を推測で宣言しない。閉じる/再読込後はDBを再取得して確定状態を採用。Object URLは永続化しない。
- 最高点はRESULT成立一度。保存失敗はセッション内最高点とpendingMaxを維持し次回RESULTでmax更新。record.epochをゲーム開始時取得し、明示記録初期化ではepochを増加させscore=0。旧epochの遅着結果/失敗再送は破棄して新記録を復活させない。別タブで初期化を検知した場合は新epoch値を採用。epochはsafe integerで上限到達時はリセット拒否・警告（無断再初期化なし）。記録以外の設定リセットはrecordを変更しない。

## 上限・移行・復旧
素材個別制限は01-CのPNG2MiB/1～1024px、SE2MiB/5秒、BGM16MiB/180秒、合計64MiB、1～2ch、PCM16 WAV/MP3/Ogg Vorbis。ブラウザquotaは別であり、navigator.storage.estimate()は参考表示、実際はtransactionの例外で判定。ユーザー同意なしに外部へ送らない。DBには更新時のローカルファイル名以外の個人識別情報を収集しない。ファイル内容・名・パスを分析ログ/外部ネットワークへ出さない。
- v0は製品未公開のため実ユーザー旧版は存在確認なし。02テスト用旧形式は schema/versionなしの既知v1互換settings/record/assetフィールドとして定義：型と値を検証、足りない既知項目だけ既定値補完、Blob再検査してv1へ同一transactionで移行。未知/将来版は読取不能項目をセッション標準にし、書込みを禁止して明示リセットを案内（全体の明示確認なしにデータを破壊しない）。物理DBのupgrade blocked/versionchangeでは現接続を閉じ、他タブを閉じ再読込する案内。openエラー・破損・quota拒否は警告し既存/標準でプレイ可能。
- 個別素材、複数選択、分類/全素材を標準へ戻すのは確認付きで該当キーだけ変更。全設定初期化はsettingsのみ、素材と記録は別。キー初期化はkeysのみ、記録は独立確認。すべて成功まで旧値維持。未知版の復旧はユーザーが明示確認した対象DBデータ全削除が必要な場合のみ実行（対象と影響を表示）。ブラウザ設定から削除後は標準と記録0で起動。
- バックアップ方針：初期はプリセット輸出入/ZIP/JSONバックアップ/端末間自動同期を不採用。任意のカスタム原本を利用者が別フォルダに保管し、設定画面の割当て名・値を控えて再指定する手動復旧。自動バックアップがないこと、ブラウザ消去で設定・記録が失われることを設定に明記。64MiBのBlob同梱バックアップ形式・異版検証・アーカイブ処理を追加しない。OSの個人ファイルを無断取得しない。

参照検査は容量境界・置換・一括・abort・revision競合・記録max/epochを10/10一致。実DB操作ではない。[設計検査](test_data/ui-control-storage-design-20261216.json)。01-B環境ではabout:blankでIndexedDB SecurityError、file/HTTP遷移は管理者制限。実保存成功0。02-I/LでTC-S01～S04、TC-I02、TC-A04/A07、TC-C01、TC-U04、TC-P04、TC-P02を実DB・再読込・複数タブ・異常系・実端末で行う。01-Eの実環境/合否基準は未確定。公開設定変更なし。


## PCゲームパッド保存の確定仕様
settings.gamepad = {version:1,profiles:[{signature:{id,mapping,buttonCount,axisCount},game:{left:[token],right:[token],cw:[token],ccw:[token],soft:[token],pause:[token]},menu:{previous:[token],next:[token],confirm:[token],back:[token]}}]}。tokenは {kind:"button",index:整数} または {kind:"axis",index:整数,direction:-1または1}。各操作1～2個、同一コンテキストの重複不可。signatureはブラウザが報告する種類情報の完全一致（個体の永続識別ではない）。標準初期値はCONTROL_SPECから生成し未編集なら保存不要。非標準は全10操作が有効な場合のみ保存・使用可。現在の接続index・保持入力・候補割当て・中立待ち状態は永続化しない。
保存時はスキーマと選択機器の実配列範囲を検査し既存settings+metaの同一transactionでrevision更新。complete後のみ適用・説明更新。旧v1でgamepad欠落ならprofiles空を補完し他設定を保持。破損プロファイルは使用せず警告、未知versionを無断上書きせず明示初期化へ。プロファイル別初期化は対象signatureのみ除去（標準の既定値へ、非標準は再設定へ）、キー初期化はkeysのみ、全設定初期化は両方を含む。素材・記録は変更なし。競合/abort/容量拒否は旧値維持、外部送信禁止。保存完了の根拠 https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/complete_event （2026-12-16）。TC-G01/S01～S04/C01/U04に対応。


## 保存UIの具体的な遷移
[追加設計正本](UI_PC_SUPPLEMENT_20261216.md) の6分類・遅延/状態不明と候補維持を適用。保存完了前に確定表示しない。

---

## 旧調査履歴（上記確定仕様を優先）

# 01-D 設定保存・ローカル素材保存：技術調査結果と仕様案

**状態：保存技術の原典調査済み、採用方式と実機テストは未完。**

## 必須データ
| 区分 | 値 | 候補保存先 | 必須動作 |
|---|---|---|---|
| 音量 | master/BGM/SE・mute | localStorage（案） | タイトル/ゲームで反映・再起動後復元 |
| 操作 | アクション→キー割当て | localStorage（案） | 変更→重複検査→保存→復元・初期化 |
| 個別素材の設定 | 論理IDと対応レコード、更新版 | localStorage + IndexedDB（案） | 画像・音源割当て・標準復元 |
| カスタム画像/音声 | File/Blob、名称、mime、容量、更新日 | IndexedDB（案） | 再起動後もデータが残り、プレビューできる |
| 記録 | ハイスコア等 | localStorage（案） | 意図しない初期化をしない |

## 原典に基づく技術上の制約
- Web Storageは容量が小さい。MDNによれば `localStorage` と `sessionStorage` の合計上限は一般に10MiB。**大きな画像・BGMの実バイトをlocalStorageへ入れない**。https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria
- IndexedDBの保存領域はブラウザ・端末ごとにquota制限があり、容量超過時の例外処理が必要。同じくブラウザ設定から利用者が消去する場合がある。
- File API経由でユーザーが選択したファイルを処理できる。プレビュー用Object URLを適切に解放する。https://developer.mozilla.org/en-US/docs/Web/API/File_API/Using_files_from_web_applications

## 02用の動作要求
- プレビュー中は既存の確定設定を壊さない。適用に成功した場合だけ有効化する。
- 保存に失敗した場合は以前の設定/標準素材を継続し、ユーザーへ具体的な原因を通知。
- キャッシュ・ファイル・索引にバージョンを保持し、旧版からの移行と破損時の復旧を設計。
- オフライン・シークレットモード・ストレージ拒否・容量不足・ブラウザ削除後に初期化されてもゲームが動作できる。
- カスタムファイルはユーザー操作なしに外部サーバへ送らない。バックアップと輸出入は採否判断。
- ほかの端末への自動同期は前提にせず、未対応なら利用者に明記。

## 未確定事項
- 採用する保存方式、DB名とスキーマ、移行版、1ファイル上限、全体上限、エクスポート/インポート方式、整合性回復手順。**今は最終選定・実機確認を行っていない**。

## PCコントローラー設定（必須追加）
現行の具体仕様は上記確定仕様を優先する。
