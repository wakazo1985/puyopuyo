# 連鎖パズル（Windowsデスクトップゲーム・制作中）

現在は工程02-L「横断テスト・不具合修正・回帰検証」。Windows 11 x64用。配布候補の `ChainPuzzle.exe` と同梱ファイルから起動します。外部ブラウザ、インターネット公開、Macは製品要件ではありません。キーボード・ゲームパッド、素材差し替え、ローカル保存は維持します。

## 開発・検査
- Node 22.16.0、TypeScript 5.8.3、FFmpeg既存版参照、Playwright 1.57.0。既存Howler 2.2.4/idb-keyval 6.3.0を再利用。
- Electron 45.8.0、@electron/packager 20.3.1。ビルド `node scripts/build.mjs`、内部回帰 `node --test tests/unit/*.test.mjs`、Windows配布候補 `node scripts/package-desktop.mjs`。
- Windows CIは本物のパッケージ済みexeを起動して検査する。現物PC・コントローラー・実音声は別判定。正式配布前。

[現行対象](docs/02/WINDOWS_DESKTOP_TARGET.md)・[ロードマップ](ROADMAP_02.md)・[進捗](docs/02/STATUS.md)。
