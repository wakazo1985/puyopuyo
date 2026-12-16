# 01-B/C｜連鎖SE技術比較（候補・未採用）

2026-12-16：**ユーザーが任意の音源へ差し替えられることが必須要件**。既製効果音による初期状態だけで完了しない。

## 候補1：既存OGGファイルを段階別に割り当て
- Kenney Interface Soundsから同系統の`maximize_001～005.ogg`を5件取得。公式CC0、SHA一致5/5。
- 0.212～0.526秒、44.1kHz Vorbisとメタデータから確認。聴覚評価未実施。ゲーム内UIで段階1～5と任意ファイルを差し替える検証用。
- 欠点：連鎖段数が5より上ではさらに素材や適切なフォールバックが必要。ゲーム内UIによる差し替え機能は02で別途実装が必要。

## 候補2：plinkfx（生成/再生エンジン）
- https://github.com/maximilianfeix/plinkfx
- `LICENSE` はMIT（2026 Maximilian Feix）、`LICENSE-SOUNDS` は音源定義と生成音声をCC0と明示。README・package.json `v0.3.0` を確認。
- READMEに `play("combo-chain", { rate: 2 ** (n / 12) });` というピッチ変更例。CLIによるWAV/OGG出力、初回操作の音声アンロック、音の過剰重複を抑制する機能を説明。
- 選択すれば高連鎖音を生成できる可能性。ただし実際に実装・生成・音響試験を行っていないので採用未定。エンジン側MIT通知を保持する。
- **ユーザー音源差し替え**は別設計。生成音のみを使う方式では必須要件を満たさない。

## 候補3：Web Audio API / HTMLMediaElement / howler.js
- MDN https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/canPlayType （形式サポート判定）
- MDN https://developer.mozilla.org/en-US/docs/Web/API/BaseAudioContext/decodeAudioData （完全な音声ファイルデコード）
- MDN https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay （初回自動再生制限）
- 保存はBlobを候補とし、ユーザー入力した音声をデコード・試聴してから反映、破損時は旧素材維持。OS/ブラウザでのOGG/MP3互換性が確定していないため「すべて鳴る」と断定しない。

## 01で必要な比較試験
1. 実際にSEをデコード・試聴し、連鎖段階の違いが聴き分けられるか（音圧・長さ・音色）。
2. 1～高連鎖の音源マッピング、未登録段階の扱い、シーン切替時の多重再生。
3. カスタムMP3/OGG/WAVのプレビュー・保存・復元・フォールバックをブラウザ実機で検証する。
4. 性能、ライセンス、採用する音声エンジンとの重複、追加費用の有無を比較。

**現時点の結論：** CC0音源・無料のMIT/CC0生成技術の実候補を発見し、5段階割当て用実素材を確保。**音源適合・高連鎖・ユーザー差し替えが完了したわけではない**。
