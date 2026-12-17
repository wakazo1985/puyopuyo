# 02-K｜採用した追加モード・ルールの制作と検証（採否による）

2026-12-17 JST／監査入力commit `d458e45284df16cab17f780f18cce4e5d17caf9b`。02-J合格保存・再取得後に着手。追加モードは非採用。ゲーム本体、配布設定、費用に関わる設定を変更しない。

## 実検査
- [MODE_SCOPE](../01/MODE_SCOPE.md)、[DECISIONS](../01/DECISIONS.md)、[FEATURE_MATRIX](../01/FEATURE_MATRIX.md)、[01-F台帳](../01/HANDOFF_TRACE_CURRENT_20261216.json) と固定製品ソースを照合。
- 固定ソース37ファイル・関連資料/ビルド/CI4ファイルのGit blob SHA 41/41一致。
- `node --test tests/unit/scope.test.mjs`（Node v24.24.0、ローカル、固定ソースのコピー／dist製品ビルドではない）9/9合格、0失敗。元の02-B/C実装のSession・色生成・入力などを直接呼び出す。コードの複製や原作の追加実装なし。

| 既存テストID | 検査結果 |
| --- | --- |
| TC-M01 | 単一起動導線、固定落下速度、既存色生成と開始から終了までの固定seed再実行一致。 |
| TC-M02 | 対戦・AI・オンライン・妨害のUI状態/実装識別子なし。単一Session生成、外部ネットワークAPI・対戦専用追加依存なし。 |
| TC-U05 | HTML lang=ja、開始・説明・設定の日本語表示、言語選択経路なし。 |
| TC-A12 | 専用ボイス/読み上げ/移動SEなし、既存SE30・BGM3を保持。 |
| TC-I05 | 38枠、4分類の明示一括割当てを保持、テーマ/ユーザー背景の追加枠なし。 |
| TC-C04（対象範囲） | キー10操作/パッド設定導線保持、タッチ専用入力なし。 |
| TC-S03（対象範囲） | 既存単一DB/パッドprofile、輸出入/端末同期の追加操作なし。 |
| TC-P05（対象範囲） | 固定runtime2依存・ローカルモジュール・静的build、公開用CIなし。GitHub repo public、has_pages=false。Pages専用APIはconnector許可対象外だがrepoメタデータを取得。公開設定/課金を変更していない。 |

全7非採用項目の採否確認も含む9検査。対象はソース・既存ルール呼出し・資料・リポジトリメタデータ。物理端末・コントローラー、L/Mは未実施。実ブラウザに関するA～Jの既存検査は削除せず、追加scope testを通常の全CIに含める。**最新変更のCI結果未確定につきK全体は保留（10/13）。**

[ローカル検査証拠](evidence/d458e45284df16cab17f780f18cce4e5d17caf9b/node24-source/02-K-scope/result.json)
