# 工程01-D／01-E｜ブラウザ画像・音声・保存の実証記録（2026-12-16）

**現在の工程：01「調べる・集める」（16項目の完了ゲート未達）**
- **01-D｜画面・操作・ユーザー設定の全調査**：画像／音声差し替えに使うブラウザAPI、設定保存と再読込後復元の検査。
- **01-E｜検証資料・公開環境・非機能要件を集める**：有効・破損した画像・音声と保存方式について実行可能な研究テストを作成・検証。

## GitHubに作成した成果
- [browser-capability-probe.html](browser-capability-probe.html)：PNG・WAVの処理、破損素材拒否、localStorage設定、1MiB BlobのIndexedDB保存と再読込後の復元を試験する検証用HTML。**ゲーム本体ではない**。
- [run-browser-probe.py](run-browser-probe.py)：Playwright Chromiumによる試験ランナー。HTTPオリジンが管理者制限された場合、ページコンテンツを設定し画像・音声のみ実行して保存関連は未検証に分類する。
- [browser-probe-results-20261216.json](browser-probe-results-20261216.json)：実際の実行ログ。

## 実行環境・合否
- Linux、headless Chromium **144.0.7559.96**、Playwright。外部課金なし。
- 実行コマンド：python docs/01/test_data/run-browser-probe.py --chromium /usr/bin/chromium --output probe.json
- localhost HTTPページへの遷移が net::ERR_BLOCKED_BY_ADMINISTRATOR で拒否されたため、about:blank の不透明オリジンでHTMLを設定して画像・音声のみ実行。
- **検証対象9件：5件PASS、4件は環境制限で未検証、実際に試せた5件の失敗0件**。終了コード2は部分検証。
- HTML内JavaScriptのNode構文検査、Pythonスクリプトのコンパイル検査は**2/2成功**。

| 検査ID | 実測内容 | 合否 |
|---|---|---|
| png_decode | 16×16 PNG画像を生成・デコード（119 bytes） | PASS |
| corrupt_image_rejected | 不正画像をEncodingErrorで拒否 | PASS |
| wav_decode | 0.1秒PCM WAVデコード | PASS |
| audio_source_onended | AudioBufferSourceNode再生終了イベント受信 | PASS |
| corrupt_audio_rejected | 不正音声のデコード拒否 | PASS |
| settings_write_read | localStorage設定保存・読戻し | 環境制限で未検証 |
| blob_write_read | IndexedDBの1MiB Blob保存・読戻し | 環境制限で未検証 |
| settings_after_reload | ページ再読込後の設定復元 | 未実施 |
| blob_after_reload | ページ再読込後のBlob復元 | 未実施 |

## 注意と残件
- canPlayTypeのMP3／OGGはprobably、WAVはmaybeという申告値のみ。実サンプルの音声再生、音質、実スピーカー出力を確認したわけではない。
- PNGは研究ページ内で生成したもの。保存済みぷよ画像をゲーム内で表示した試験ではない。
- 不透明オリジンの制約で保存APIが拒否されても、通常のHTTP(S)ページにおける非対応とは断定できない。
- **01-D残件**：許可された実オリジンにおける設定・Blobの保存／復元試験、実際の素材を用いた差替え仕様の確定。
- **01-E残件**：Firefox／Safari／Windows／スマホでの実測、破損・容量不足時の復旧、性能・対象ブラウザ条件の確定。
- 01完了ゲート16項目は未達。工程02・03へは進行していない。ブラウザ研究用テストのPASSをゲーム本体のPASSと混同しない。

## 参照元
- MDN IndexedDB：https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API
- MDN容量上限：https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria
- MDN画像decode：https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/decode
- MDN Web Audio：https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API/Best_practices
- Chrome自動再生：https://developer.chrome.com/blog/autoplay
- Playwright Python：https://playwright.dev/python/docs/api/class-page
