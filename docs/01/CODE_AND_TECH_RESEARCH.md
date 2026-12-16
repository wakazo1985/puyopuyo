# 01-B 公開実装と技術の実コード調査（第1回）

調査日：2026-12-16。取得手段：GitHub接続経由でルート一覧・README・LICENSE・実ソースを取得。コードの動作検証は**未実施**。サイト上の紹介と実ファイルを分けて記録。

## 候補比較

| 候補 / 検査した基準コミット | 取得した実物 | 権利確認 | 確認できた機能 | 未確認・制約 | 現在の採否 |
|---|---|---|---|---|---|
| [sergiss/puyo-puyo](https://github.com/sergiss/puyo-puyo) / `443137de379cb29f46b3c10c69c7d9f4b0a989e8` | LICENSE、index.html、resources/js/grid.js, game.js, pair.js、README | ルートLICENSEにMIT（Copyright 2021 Sergio S.）。再利用時は著作権とライセンス表示が必要。**ゲーム名・付属グラフィック・その他素材の権利は別途確認** | Canvas描画、組移動・回転、盤面、接続消去、スコア、CPUチェック。game.js で `grid.clearList` ・ `score += list.length` を確認 | ユーザー音源/ぷよ画像の差し替え、連鎖別SE、タイトル、設定永続化は確認できず。現状の点数計算では要件未充足 | **有力比較候補／採用未確定** |
| [shjang1007/puyo-puyo](https://github.com/shjang1007/puyo-puyo) / `6814ab86f156e4a7bba46442b924e02c56288f9e` | README、lib/board.js、lib/game.js、libファイル一覧 | 取得したルート一覧にLICENSEなし。**権利付与を確認できないためコードを複製・流用しない** | 6×12盤、BFS連結、Canvas描画、音楽再生、キーボード移動回転・落下を実コードで確認 | board.js の `clearPuyos()` が `forEach` 中の配列を削除する実装。動的ループとゲーム状態の安全性は要検証。画像/音の自由な差し替え未確認 | **構造比較のみ・流用不可（現時点）** |
| [kamoi-kenichi/lumapuyo](https://github.com/kamoi-kenichi/lumapuyo) / `7dff27531424d9a6cdf8f474783f7183b9134044` | README、src/stage.js、game.js、image.js、effects.js、config.js、src一覧 | 取得したルート一覧にLICENSEなし。**コード・付属画像/音の流用は保留** | 状態機械、連鎖表示・得点、多色、NEXT、タッチ対応、ゲームオーバー、色ごと画像、`Sound.playChain` を確認 | `Sound.playChain` は `Math.min(chainCount, 5)` で5段以上を制限。これは今回の「高連鎖の個別差し替え」に未対応。ユーザーファイルの保存/変更UIは未確認 | **方式の参考のみ・流用不可（現時点）** |
| [citrus610/lys](https://github.com/citrus610/lys) / `c44b1eb62db117aaf115a74c0daaec1f098dc12a` | LICENSE、README、test一覧 | ルートMIT（Copyright 2023 citrus610）を確認 | READMEによるとC++のcore/AI、testで連鎖AIを検証 | ブラウザゲームではない。ロジックの検証資料として参考になる可能性。コアソース本文未確認 | **参考候補／採用未確定** |

## 事実に基づく注意点
- **ライセンスのないリポジトリを「OSSだから自由利用可」としない。** 実装のアイデア・アルゴリズムの比較とソースコードの流用は異なる。
- MITでも本プロジェクトへ移植する場合はライセンス通知を保持する。ゲーム原作に由来する名称・音声・キャラ・画像は別の権利を持ち得る。
- 現在の有力候補は `sergiss` だが、必須の画像/音源差し替えを実現するため既存機能がどれほど追加・分離を必要とするか実測できていない。
- 現時点で**「採用済み」「動作確認済み」「コア移植済み」ではない**。

## 技術比較・追加試験（未完）
1. Vanilla JS + Canvas：描画と内部状態が独立しやすく静的配信が可能か実機検証。
2. Phaser：機能、保守性、バンドル・ライセンス、UIファイル選択/IndexedDBとの接続を比較（未取得・未判定）。
3. Web Audio API / `HTMLAudioElement` / howler.js：同時SE、ループ、プレビュー、音量分離、モバイル再生と遅延を比較（未完）。
4. `localStorage`（軽いJSON設定）／`IndexedDB`（Blob候補）：サイズ・失敗時挙動・セキュリティ・バックアップ方法を検証（未完）。
5. GitHub Pages：公式 https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site 。branch / root、docs、GitHub Actions公開を選択可能。**公開設定は未変更**。

**次に行うこと**：候補コードの動作テスト、ゲームパッド・タッチ差分、音声差し替え時の責務分離、依存とライセンスの再確認。採用方式はそれから `TECH_DECISION.md` で確定する。
## 2026-12-16 新たな比較候補：HJOW/puyow
- 取得元： https://github.com/HJOW/puyow 、main基準コミット `c9779394bdf607d4c8c32136b8dda4111fd9e4f6`（2026-12-06）。
- 実際にLICENSE（Apache License 2.0）、README.en.md、package.json（version 0.4.137）、AGENTS.mdを取得して確認。
- READMEには6×12盤、左右回転、ポーズ、タッチ仮想コントローラー、ゲームパッド、2人対戦、AI、GitHub Pagesデモの案内が存在。これはREADMEの記述であり機能の実機証明ではない。
- package.jsonにPlaywrightテストコマンド、ESLint、webpack5等、nodeサーバー、onnxruntime-node/bcryptの依存を確認。静的Pagesでも動作する部分がある一方、全体をそのまま移植すると目的外のサーバー・対戦・ビルド依存が入る懸念がある。
- 結論：**比較候補に追加したが、採用未確定**。必要範囲の実コード・ライセンス通知・静的実行条件をさらに検証して選定。

## 追加技術候補の原典検証（2026-12-16）
| 技術 | 実際に確認した原典 | 使用許可・実装条件 | 判断 |
|---|---|---|---|
| Phaser 4通常版 | [公式Phaserライセンス](https://phaser.io/download/license)、[公式比較](https://phaser.io/news/2026/07/no-you-didn-t-miss-a-3d-update) | MIT・一般Web向け2Dエンジン。Fallerとは別 | 無料の比較候補を継続 |
| Phaser AE + Faller v3.0.0-4 | [公式パック案内](https://phaser.io/packs/faller)と[API](https://phaser.io/packs/faller/api) | **Pro契約必須**。Phaser 4とは別エンジン/別API。2026-10-14公開、10-20更新 | **不採用（追加課金禁止のため）** |
| HJOW/puyow | [Apache-2.0公開コード](https://github.com/HJOW/puyow) | README・package・LICENSE取得。タッチ、パッド、テスト導線がある。依存が大きいため必要部分の実検査前 | 再利用の採否未確定 |
- **重要な切り分け**：有料Pro拡張の存在をもって「無料のPhaser本体にぷよぷよ通のルール実装がある」と報告しない。コード取得・実機評価なしに最適技術を確定しない。
