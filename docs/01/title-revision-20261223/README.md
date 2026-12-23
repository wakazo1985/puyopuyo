# ぶよぶよ｜2026-12-23 ユーザー指定のクイック開始削除（現行差分正本）

**決定：クイック開始を採用しない。** タイトルは「ゲーム開始」「設定」「遊び方」「終了」の4項目のみ。普通のゲーム開始はメインメニュー→モード選択へ進む。前回キャラクター選択・設定の保存・結果画面再戦・許可済み中断復帰は維持する。タイトルから前回条件を呼び出して直接開始する専用機能・ボタン・状態・専用エラー復帰は対象外。

- [現行4項目のタイトル画面](../../02/visual-preview-comedy-20261222/title-buyobuyo-four-menu.png)（1672×941、SHA-256 da3f0ccb9cced4adfb14b0dca8b3ffb9694cce002fa20be383f8f3532036e514）。目視で4項目、ひらがな4文字のぶよぶよ、6人とB方向を確認。生成上の細部差はある。
- [現行全画面レイアウト](layouts.json)・[現行状態遷移](state-flow.json)・[現行設計監査](design-audit.json)・[現行画面QA fixture](visual-fixtures.json)・[現行86検査責任](TEST_EXECUTION.json)・[現行13工程責任](STAGES.json)。
- 旧01-A～Gの2026-12-22確定時の原本・ハッシュ監査・旧画面図は変更せず履歴として保持する。この差分と上記の現行ファイルが、旧SCOPE_CONFIRMATION_20261218.md・APPROVED_SCOPE_RULE_TRACE_20261218.md・UI_FINAL_DESIGN_20261218.md・SCREEN_FLOW.md・design-20261218のJSON・qa-20261222の画面fixture・旧TEST_EXECUTION/STAGESにあるクイック開始/タイトル仮称/影響件数に優先する。他の採用機能・要件ID・責任・既存品質基準は維持。
- 追跡93 ID・86検査群・13工程・30画面は変更なし。旧193状態720辺253矩形→現行192状態709辺252矩形。旧TITLE.start→READYはTITLE.start→MAINに変更。クイック開始専用QUICK_REVIEWと出入辺を除外し、旧quick経路を通常開始経路titleStartに差し替える。既存の他28経路と他29画面に変更なし。
- [再現コード](apply_revision.py)・[実行結果](static-recheck.json)を保存。旧正本とローカル入力のGit blob SHA一致を確認し、既存verify_design.pyで現行静的データ192状態/709辺/29経路/252矩形/15対比・16操作・92素材・93要件を検査しエラー0。差分の独立assertで削除対象だけの変更、前回キャラ・再戦維持を検査。製品実行・Win11実機試験は0。
- 02-D/02-LのE-UI-ROUTESで通常開始、クイック開始のボタン・イベント・状態・直接開始の不存在と既存再戦/前回キャラ保持を実際に検査。E-EXCLUDEで非採用確認を追加。02-A未着手、現行02 0/13は維持。工程の順番、合格閾値は変更しない。
