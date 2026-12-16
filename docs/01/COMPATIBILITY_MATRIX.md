# 01-E ブラウザ・端末互換性調査台帳

状態：**全環境未検証**。この表は確認対象候補であり正式サポート表ではない。

| 対象候補 | ルール/Canvas | キー操作 | タッチ | SE/BGM | File選択 | IndexedDB | 実機試験 |
|---|---|---|---|---|---|---|---|
| Windows 11 / Chrome | 未 | 未 | 対象外 | 未 | 未 | 未 | 未 |
| Windows 11 / Edge | 未 | 未 | 対象外 | 未 | 未 | 未 | 未 |
| Windows 11 / Firefox | 未 | 未 | 対象外 | 未 | 未 | 未 | 未 |
| macOS / Safari | 未 | 未 | 対象外 | 未 | 未 | 未 | 未 |
| Android / Chrome | 未 | 外付け時確認 | 未 | 未 | 未 | 未 | 未 |
| iOS / Safari | 未 | 外付け時確認 | 未 | 未 | 未 | 未 | 未 |

**調査対象**：音声の自動再生ポリシー、コーデック互換、ストレージの上限・消去、モバイルの画面向き、バックグラウンド停止、キー・ゲームパッドの差。最終サポート環境と版は01で確定する。

資料：
- https://developer.mozilla.org/en-US/docs/Web/Media/Guides/Autoplay
- https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API/Using_the_Gamepad_API
- https://developer.mozilla.org/en-US/docs/Web/API/Storage_API/Storage_quotas_and_eviction_criteria

**完了条件**：サポート候補を最終決定し、02で試験できるOS・ブラウザ・バージョン・端末・操作方法・合格基準にする。