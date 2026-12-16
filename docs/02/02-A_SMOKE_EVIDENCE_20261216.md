# 02-A 実行証拠（2026-12-16）

対象commit: f3233eb4630e0872ed8d129ba9c20dae04586b9b
実行: https://github.com/wakazo1985/puyopuyo/actions/runs/49820487106
job: 153501210719
結論: success

前回の失敗: グローバルtscの版チェックで停止。固定ローカルtscを直接呼ぶ修正で再実行成功。

## 実ログ抜粋
```
2026-12-16T14:31:13.3830674Z {"stage":"02-A","built":10,"inputs":5,"staged":10,"outputSha256":{"THIRD_PARTY_NOTICES.md":"dfb81a4ab7b8d341a085aa0f6998ff108a39b9bb0f34aa870ce9ead08ece3465","app/contracts.mjs":"4331d2d77e36ef5c28d8ba940951db5bf7ec3e8f9f1db8ab1b1abdac8672aab4","app/main.mjs":"72473955378efcbe01a2db56fb9f30de57a6d87000d8ef2ddc92ac1809b5c3a1","app/vendor/howler.core.min.js":"e7b836445d8c44bddc99b7678fa336a9d5c5ede27cc709c5fae8b1748ba7431b","app/vendor/index.js":"10927134a75f1e68fb3102b8b0e6f4850854dbaf31f81092fe88daa223dd1a20","index.html":"99c20d8312cc83c92790e9fa7449993a20120a0f2237a143d57dc9b2f70e3d29","licenses/Apache-2.0.txt":"c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4","licenses/howler-LICENSE.md":"0ad5aef7beeb552832fe01db1c46933f948dfe5da35017bd0efa0006ffd2ced9","licenses/idb-keyval-LICENCE":"20c27d6339619eeb3113cb865d4e98a3f559e52964fc75caea9cb5fa72674565"}}
2026-12-16T14:31:14.2337759Z ok 1 - single contract per runtime responsibility, no game logic shipped
2026-12-16T14:31:15.8126335Z ok 2 - fixed originals, full notices and only approved static dist files
2026-12-16T14:31:15.8150153Z ok 3 - clean build is reproducible and emitted modules parse
2026-12-16T14:31:15.8241386Z # tests 3
2026-12-16T14:31:15.8243613Z # pass 3
2026-12-16T14:31:15.8244166Z # fail 0
2026-12-16T14:31:32.2779124Z (node:3367) [DEP0169] DeprecationWarning: `url.parse()` behavior is not standardized and prone to errors that have security implications. Use the WHATWG URL API instead. CVEs are not issued for `url.parse()` vulnerabilities.
2026-12-16T14:31:35.7032687Z (node:3378) [DEP0169] DeprecationWarning: `url.parse()` behavior is not standardized and prone to errors that have security implications. Use the WHATWG URL API instead. CVEs are not issued for `url.parse()` vulnerabilities.
2026-12-16T14:31:35.9690348Z (node:3389) [DEP0169] DeprecationWarning: `url.parse()` behavior is not standardized and prone to errors that have security implications. Use the WHATWG URL API instead. CVEs are not issued for `url.parse()` vulnerabilities.
2026-12-16T14:31:39.7757289Z {"stage": "02-A", "browser": "chromium", "http": {"index.html": 200, "app/main.mjs": 200, "app/contracts.mjs": 200, "app/vendor/index.js": 200, "app/vendor/howler.core.min.js": 200, "THIRD_PARTY_NOTICES.md": 200, "licenses/howler-LICENSE.md": 200, "licenses/idb-keyval-LICENCE": 200}, "bootstrap": "PASS", "errors": []}
```

02-A範囲の基盤合格。ゲーム本体、実DB、音声実再生、実機操作、公開は未検査。Playwright依存取得中のDEP0169警告は製品ブラウザエラーではない。FFmpeg制作参照との差は既存STATUS記載を維持。HTTP検査は8ファイル、ビルド許可リスト10ファイル。残りの制作・製品試験はロードマップ担当工程で実施。
