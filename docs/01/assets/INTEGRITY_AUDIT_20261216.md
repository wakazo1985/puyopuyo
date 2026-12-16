# 工程01-C・01-E｜GitHub保存素材の実バイナリ整合性検査（2026-12-16）

**現在の工程：01「調べる・集める」（未完了）**

- **01-C｜素材の全棚卸し・調達・差し替え仕様**：既存のPNGぷよ画像候補9ファイルとOGG SE候補9ファイルをGitHubからbase64として実際に再取得し、構造・内容メタデータ・透過属性を検査。
- **01-E｜検証資料・公開環境・非機能要件を集める**：全PNGチャンクとOGGページのCRCを実バイトから再計算し、全体の境界と終了状態を検査。
- **検査結果：収集済み20ファイルすべて構造検査PASS（20/20、失敗0）。** PNG9件は全チャンクCRC、OGG9件は全ページCRC、MP3 2件は全フレームのヘッダーと長さ・連続性を確認。**MP3の音声ペイロードCRC・音声の実デコードは確認していない**。
- 機械可読の測定結果・Git Blob SHA・検査元のコミット：[`INTEGRITY_AUDIT_20261216.json`](INTEGRITY_AUDIT_20261216.json)。

## 実施した検査（拡張子やファイル名だけの判定ではない）

**PNG 9件**：実データを復号し、PNG署名、各チャンクの境界、全チャンクのCRC-32、IHDR寸法と色タイプ、PLTEおよびtRNSの透過指定、IDATと末尾IENDを確認。全9件は8bitの索引色（color type 3）で、**tRNSにより透明・半透明のパレット項目が存在**。

| PNG | 寸法 | サイズ(byte) | PLTE項目数 | 透過・半透明パレット項目数 | 整合性 |
|---|---:|---:|---:|---:|---|
| puyo-blue.png | 128×128 | 878 | 17 | 16 | PASS |
| puyo-yellow.png | 128×128 | 878 | 17 | 16 | PASS |
| puyo-grey.png | 128×128 | 878 | 17 | 16 | PASS |
| puyo-black.png | 128×128 | 878 | 17 | 16 | PASS |
| polygon-red.png | 48×46 | 1474 | 218 | 15 | PASS |
| polygon-green.png | 48×46 | 1503 | 226 | 15 | PASS |
| polygon-blue.png | 48×46 | 1514 | 229 | 15 | PASS |
| polygon-yellow.png | 48×46 | 1522 | 233 | 15 | PASS |
| polygon-purple.png | 48×46 | 1466 | 217 | 15 | PASS |

**OGG 9件**：OggS識別子、Vorbis識別パケット、各ページの境界・CRC・通し番号・共通シリアル、BOS/EOSフラグ、サンプリング周波数とチャンネルを確認。最終ページのgranule position / sample rateから収録時間を求めた。**音声をデコード・聴取した試験ではない。**

| Ogg Vorbis | ch | sample rate (Hz) | ヘッダー由来の秒数 | 構成ページ | 整合性 |
|---|---:|---:|---:|---:|---|
| click_001.ogg | 1 | 44,100 | 0.100 s | 3 | PASS |
| confirmation_001.ogg | 1 | 44,100 | 0.290 s | 4 | PASS |
| drop_001.ogg | 2 | 44,100 | 0.110 s | 3 | PASS |
| bong_001.ogg | 1 | 44,100 | 0.123 s | 3 | PASS |
| maximize_001.ogg | 1 | 44,100 | 0.258 s | 4 | PASS |
| maximize_002.ogg | 1 | 44,100 | 0.258 s | 4 | PASS |
| maximize_003.ogg | 1 | 44,100 | 0.212 s | 4 | PASS |
| maximize_004.ogg | 1 | 44,100 | 0.418 s | 5 | PASS |
| maximize_005.ogg | 1 | 44,100 | 0.526 s | 6 | PASS |

**MP3 2件**：実バイナリを取得し、ID3v2の位置、4バイトのMPEGフレームヘッダー（同期語・MPEG版・Layer・bitrate・sampling rate・padding）、計算上のフレーム長を1フレームずつ末尾まで追跡。いずれもMPEG-1 Layer III・44.1kHz・stereo・192kbps。ヘッダーに由来する収録時間は推定値（encoder delay/padding調整前）。

| MP3 | 実サイズ | フレーム数 | 推定秒数 | フレーム終端・ギャップ | 構造検査 |
|---|---:|---:|---:|---|---|
| bgm-menu-source.mp3 | 2,634,971 bytes | 4,201 | 109.740 | 末尾一致・ギャップ0 | PASS |
| bgm-level-theme.mp3 | 2,183,627 bytes | 3,483 | 90.984 | 末尾一致・ギャップ0 | PASS |

**重要**：MP3ファイルは全フレーム境界の連続性を検査したが、**音声データ本体の破損検査、ブラウザ復号、再生確認、ループの継ぎ目や音質の評価ではない**。

## 判定・適用範囲

1. 画像9件は**破損のないPNG構造とパレット透過指定を持つ**。PNGの実デコード、視認性、見た目・ルール対応・赤／緑等の標準画像採用は**未確認**。4個の丸い候補は青・黄・灰・黒で、5色のpolygon候補は五角形の画像であり、**最終ぷよ球の標準画像としての採用完了ではない**。
2. OGG9件はページの破損や不整合を検出しなかった。**ブラウザでのdecodeAudioData成功、実際の聴取・音質・連鎖段階としての音の連続感、同時発音は未検証**。連鎖SEの最終採用・高段階フォールバックは引き続き未確定。
3. MP3 2件のフレーム構造は整合したが、特に「Level Theme」の原典ライセンス確認、両曲のブラウザ復号・音圧・ループ適合は未検証。タイトル／ゲーム／結果の画面別BGMの完成・採用や権利確認を意味しない。
4. GitHubに保存された素材の構造検査が進んだことと、01の**16/16完了ゲート合格**は別。工程02・03の実装・公開は未実施。

## 検査方法と原典

- GitHub `fetch_file`（`encoding=base64`）で20件を取得。Base64をバイト列へ戻し、JavaScriptで署名、長さ、CRC32・OggページCRC・Vorbis先頭パケット・サンプル数を検査。PNG9件は別の読み出しでPLTE/tRNSを実査。MP3の各フレームはMPEG1 Layer IIIの固定のサンプル数とヘッダーから算定したフレーム長で連続性を検査。ログ値は隣のJSONに記録。
- PNGの色タイプ、透明指定とCRC：[W3C PNG Specification](https://www.w3.org/TR/png/)。
- Oggページ構成：[Xiph Ogg documentation](https://xiph.org/ogg/doc/ogg-multiplex.html)。
- MPEG Audioフレームヘッダー・サンプル数の参考：[RFC 3119](https://www.rfc-editor.org/rfc/rfc3119.html)、[ChromiumのMPEG Audio parser](https://chromium.googlesource.com/chromium/src/media/+/dc89f9976a40eca5e570fff092f119c7b18777fb/formats/mpeg/mpeg1_audio_stream_parser.cc)。
- 素材配布許諾の原典：[Kenney Interface Sounds CC0](https://kenney.nl/assets/interface-sounds)、既存の[`PROVENANCE.md`](PROVENANCE.md)を参照。

**残件：01-Cで素材の見た目・音声実デコードと権利最終採否、01-Eで実ブラウザの媒体形式・保存復元・端末別検査。今回の調査による01完了宣言はしない。**
