# B｜紙とインクの絵本庭園：01-D 資料

ユーザー承認日 2026-12-18、最終資料検査/登録 2026-12-22 JST。3案のBを採用、原画・実際のゲーム画面ではなく、02制作用の構図、座標、色、文字、層、個性と素材指示である。

## 画面設計図 30画面（6画面×5枚）

### 1｜起動・タイトル・メイン・モード選択・対戦準備・キャラクター選択

![全画面配置1](B-wireframes-1.png)

### 2｜舞台選択・準備・カウントダウン・とことん・CPU対戦・自由練習・教程

![全画面配置2](B-wireframes-2.png)

### 3｜制限課題・章・会話・勝ち抜き・問題エディタ・日替わり・同seed・リプレイ・戦績・統計

![全画面配置3](B-wireframes-3.png)

### 4｜実績・ポーズ・終了判定・結果・設定・説明

![全画面配置4](B-wireframes-4.png)

### 5｜エラー・権利・終了・バックアップ・確認・単独/練習復帰・章間

![全画面配置5](B-wireframes-5.png)

## 実装参照・検査資料

- [layouts.json](layouts.json)｜画面領域、配色、文字、7舞台、6キャラ
- [state-flow.json](state-flow.json)｜193状態720辺、画面対応、ガード、操作・焦点
- [control.json](control.json)｜16入力アクション・旧割当保持・ゲームパッド
- [storage.json](storage.json)｜10記録分類・92 ID・移行・バックアップ
- [events.json](events.json)｜18演出・60キャラ反応・72声ID・教程14
- [feature-trace.json](feature-trace.json)｜93要件の対応（除外込み）
- [design-audit.json](design-audit.json)｜静的監査・29経路・寸法/DPI候補・色の対比
- [static-recheck.json](static-recheck.json)｜静的再検査ログ
- [verify_design.py](verify_design.py)｜静的再検査ソース
- [render_design.py](render_design.py)｜配置図生成ソース（Pillow/Noto CJK/Linux環境、製品コードではない）

[総合資料](../UI_FINAL_DESIGN_20261218.md)／[素材選定](../ASSET_FINAL_SELECTION_20261218.md)／[現行採否](../APPROVED_SCOPE_RULE_TRACE_20261218.md)。
