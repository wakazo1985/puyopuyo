# 01-E｜検証資料・公開環境・非機能要件（2026-12-22 JST）

現行B方向・21層の舞台・PC用独自ゲーム全残存89機能＋4対象外確認。旧54テストIDを維持して32追加検査群、計86、93要求対応。製品テストは0。

- [全検査群・93追跡](case-extension.json)
- [対戦・能力・合体・教程・CPU・モード入力と期待値](rule-fixtures.json)
- [全画面・舞台・固有反応・演出・接続形状・92素材・表示144条件](visual-fixtures.json)
- [バックアップ・不正値・旧版復旧データ](storage-fixtures.json)
- [正常/破損/異常画像・音声原本7点](test-media-manifest.json)
- [静的検査36/36](qa-audit.json)・[実行出力](qa-audit-console.txt)
- [01-B固定版113原本参照再照合＋Electron/Playwright公式原本13点（新7、既存同SHA6）](SOURCE_REFERENCE_INDEX.json)。上流試験はテスト設計参照であり依存の完全導入/実行は未実施。
- [ルールfixture生成](generate_rule_fixtures.py)、[画面/検査カタログと媒体生成](generate_catalog.py)、[保存fixture生成](generate_storage_fixtures.py)、[独立静的検査](verify_qa.py)、[再生成再現スクリプト](reproduce.py)。
- [品質](../QUALITY_CRITERIA.md)、[環境](../COMPATIBILITY_MATRIX.md)、[配布](../DEPLOY_PLAN.md)、[テスト仕様](../TEST_CASES.md)。

再生成（リポジトリcheckout、PythonとPillowが必要、既存原本を直接参照、製品やCIを変更しない）：
```bash
python docs/01/qa-20261222/reproduce.py
```
ローカル再生成13/13ファイルSHA一致。検査コードの出力は実動作/音/Windows実機/CPU性能ではない。新規閾値（難度差の勝率55%、試行数）や具体fixtureは01-Eの設計判断であり、個別にユーザー承認された値ではない。

## 外部資料（参照・適用の範囲）
- [Electron automated testing](https://www.electronjs.org/docs/latest/tutorial/automated-testing)、[Playwright Electron](https://playwright.dev/docs/api/class-electron)、[Playwright issue 8208](https://github.com/microsoft/playwright/issues/8208)：実パッケージ・ウィンドウ・lifecycle・trace。試験サポートの制約を把握した上で既存版を維持。
- [Electron security](https://www.electronjs.org/docs/latest/tutorial/security)：sandbox/CSP/外部権限/Node境界を実検査。
- [fast-check model-based tests](https://fast-check.dev/docs/guides/model-based-testing/)：固定seed/失敗再現の考え方、追加依存採用無し、既存node:testと格子fixtureへ適用。
- [Xbox Accessibility Guidelines 102](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/102)、[107](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/107)：対比・全入力到達。旧値維持。
- [MDN Using Gamepad API](https://developer.mozilla.org/en-US/docs/Web/API/Gamepad_API/Using_the_Gamepad_API)、[Microsoft XInputGetState](https://learn.microsoft.com/en-us/windows/win32/api/xinput/nf-xinput-xinputgetstate)：標準mapping・接続/切断・物理機器。ネイティブXInputと同梱APIを区別。
- [Microsoft SmartScreen](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation)：未署名警告・実行阻止を認識し、追加費用/セキュリティ無効化無し。
