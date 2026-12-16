# 01-C 素材制作補強（2026-12-16）
## 変換と権利
FFmpeg n7.1.4（9abe92e3af7fa7becc8f7f742b1457b4c28220a6）を制作時外部CLIの固定参照版とする。最新版という意味ではない。既存Howlerを維持。公式配布ページ https://ffmpeg.org/download.html から02実行環境向けビルドを選び、配布元・版・SHA256・ffmpeg -version/-buildconf・ffprobe -versionを記録。CLIはゲームへ同梱しない。LGPL/GPLの構成差は https://ffmpeg.org/legal.html と収集済LICENSE/COPYINGに従う。追加費用なし。原本6件は[台帳](FFMPEG_REFERENCE_COLLECTION_20261216.json)。
- 入力確認: `ffprobe -v error -select_streams a:0 -show_entries stream=codec_name,sample_rate,channels,duration:format=duration -of json INPUT.ogg`
- SE: `ffmpeg -nostdin -v error -xerror -n -i INPUT.ogg -map 0:a:0 -vn -c:a pcm_s16le -ar 44100 OUTPUT.wav`
- BGM: Ogg原本は無改変で同梱、WAV fallbackは同コマンドに `-ac 2` を追加。PCM16化・リサンプルを記録し、既に非可逆のOggから無損失原音復元とは表現しない。
- 出力: ffprobeでPCM16/44100Hz/1～2ch（BGM 2ch）・尺・サイズ、`ffmpeg -v error -xerror -i OUTPUT.wav -f null -` で全復号、`ffmpeg -hide_banner -i OUTPUT.wav -af astats -f null -` でピークを記録。必要時だけ02でゲイン調整・再検査。既存0.95理論ゲインと2周以上のループ検査を維持。出力予定WAV 32パスはJSONの一覧を参照。原本38枠の独立割当ては維持。
## 連鎖音
19段階をmaximize(1～9)、confirmation(10～12)、pluck(13～14)、glass(15～19)の候補群として維持。カテゴリ・秒数・SHAはJSON。原本の用途分類は https://soundza.com/packs/interface-sounds およびKenneyの既存権利資料に対応。音高順・聴感の上昇は断定しない。02で全19段の個別試聴・隣接比較・同時消去/連鎖同期・停止・上昇感・音圧を確認し、問題があれば権利条件を維持して調整/差替え。厳密な音高単調増加は必須にしない。実試聴は未実施（raw取得DNS失敗）。01の範囲で試作・製品試験を行わない。
## UI/演出原本と用途
Jeweled固定版のMIT原本6件を[台帳](JEWELED_UI_REFERENCE_COLLECTION_20261216.json)へ保存。title.js drawBrandTitle/drawHitButton/drawSettingsOverlay、result.js computeResultLayout、sceneCommon.js wireCascadePresentation/tickEffects、render.js setupCanvas/resize/drawBoard/drawGemWithEffects/drawFlash、test/sceneCommon.test.js を参照。既存NEON-RUSH Menu.js/index.html/style.cssとsergiss描画、Jeweled animations.js/particles.jsを維持。全ゲーム・他ゲーム画像/ルール・ランキング等は非採用。
15項目の適用：ロゴ/タイトル背景/ボタン/設定/ポーズ/結果/説明＝画面階層・状態・共通UI、盤面枠/背景/NEXT/数字/影＝Canvas配置・表示分離、演出＝既存12tick消去と6tick/セル重力、連鎖数字と全消しテキスト（軽減時も情報維持）、フォント＝system-ui、favicon/OG＝独自5色丸。粒子は参考のみ。外部画像/フォント追加なし。設計意匠の最終制作は02。具体寸法は01-D。
## 判定
今回素材48/48 SHA・サイズ再照合、連鎖19枠、変換手順・UI参照補強。新規公開原本12件（2台帳に上流SHA）。元の01-Cの4ゲートの設計条件は維持。試聴・復号・実変換・製品動作は未実施。01-Dの不足再照合へ。
