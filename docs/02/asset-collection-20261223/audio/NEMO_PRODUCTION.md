# キャラクター音声72点の実制作（2026-12-23 JST）
指定のVOICEVOX Nemo 0.26.0（Linux CPU/x64）で、既存の全72台詞・6話者IDを変更せず合成。公開リポジトリの標準Linux runner上の独立作業ブランチ `asset-work/nemo-20261223` で実施し、製品CIは変更なし。
- 実行ログ: https://github.com/wakazo1985/puyopuyo/actions/runs/51265280312
- 生成結果ブランチのコミット: a885b2a591d63cf34bc72140ea3ed858df1fe164
- エンジン配布元: https://github.com/VOICEVOX/voicevox_nemo_engine/releases/download/0.26.0/voicevox_engine-linux-cpu-x64-0.26.0.7z.001
- SHA256: sha256:768b7270ee1ef5069ebf8ed61568f63d5715b4831dd4b2b591415263f32de222
- 既存台詞と話者ID照合: 72/72。PCM WAV（24kHz mono, 16 bit）実ファイル72点、全件非無音、0.640〜2.325秒。runnerで実ファイルSHA256・フレーム・ピーク・RMSを保存。
- 確認コード: generate_nemo.py, check_nemo.py、実行用workflow原本: nemo-production-workflow.yml（docs下に保存するため製品CIを発火させない）。
- クレジット：**VOICEVOX Nemo**。利用規約 https://voicevox.hiroshiba.jp/nemo/term/ ／ https://github.com/VOICEVOX/voicevox_resource/blob/main/voicevox_nemo/engine/README.md
- 音声の実発音、固有キャラらしさ、音量・連鎖との同時再生、Windows実機再生の聴感は別検査。現行工程02-A未着手、製品統合を先行しない。
