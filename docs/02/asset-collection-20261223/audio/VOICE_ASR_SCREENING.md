# 音声72点の独立認識検査
元WAVを変更せず、日本語指定・台詞ヒントなしでfaster-whisperのsmallモデル（固定リビジョン536b0662742c02347bc0e980a01041f333bce120）へ入力。72/72処理完了、正規化文字または読み49一致、23件再検査対象。短い感嘆詞も含むASR認識誤りと合成音声の実際の読み違いを区別。主観聴感検査ではない。
失敗 run 51269560354: PyAV API metadata_errors 非対応。FFmpeg 16kHz mono float PCMへ変更し、再検査 [run 51269891063](https://github.com/wakazo1985/puyopuyo/actions/runs/51269891063)成功。
コード verify_voice_asr.py、全行の原文/認識/読み/原WAV SHA256/判定 voice-asr-screening.json。ユーザー指定キャラ/声/台詞は維持。

## 第2認識モデルで23件の再検査
固定mediumモデル08e178d48790749d25932bbc082711ddcfdfbc4f、[run 51270696616](https://github.com/wakazo1985/puyopuyo/actions/runs/51270696616)成功、23件中12件追加一致、11件要確認。通算厳密一致61/72。11件中「1,2」「良い音」「街中」など表記・読み辞書の揺れ候補あり。発音/音質の不良を断定せず、元WAVは変更しない。voice-asr-medium-review.jsonに全23件の逐語認識・入力SHA。

## 明示読み・速度0.90の比較音声
未解消11件中、表記揺れ3件を除いた8件に、同じ話者ID・同じNemo 0.26.0・明示的読みを指定して比較音声8点を作成。元WAVは変更なし。medium認識器で1/8点一致、7/8点要確認。候補の採用は聴感とゲーム内テンポの確認が必要。全認識結果・元/新SHA・音声クエリを保存。[run 51271500532](https://github.com/wakazo1985/puyopuyo/actions/runs/51271500532)。
