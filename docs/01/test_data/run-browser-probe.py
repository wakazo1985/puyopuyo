"""工程01-D/01-E: localhost 上のブラウザ素材・保存互換性試験。

ゲーム実装のテストではなく、単独の研究用検証ページを検査する。
Python3/playwright および実行可能な Chromium が必要。
例: python docs/01/test_data/run-browser-probe.py --chromium /usr/bin/chromium --output browser-probe-results.json
"""
import argparse
import json
from datetime import datetime, timezone
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread

from playwright.sync_api import sync_playwright, Error as PlaywrightError

HTML = Path(__file__).with_name('browser-capability-probe.html').resolve()


class SilentHandler(SimpleHTTPRequestHandler):
    def log_message(self, *_args):
        pass


def run(chromium_path: str):
    server = ThreadingHTTPServer(('127.0.0.1', 0), partial(SilentHandler, directory=str(HTML.parent)))
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    address = f'http://127.0.0.1:{server.server_address[1]}/{HTML.name}'
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(headless=True, executable_path=chromium_path,
                                                 args=['--no-sandbox', '--autoplay-policy=user-gesture-required'])
            context = browser.new_context()
            page = context.new_page()
            errors = []
            page.on('pageerror', lambda err: errors.append(str(err)))
            navigation = 'http_localhost'
            navigation_error = None
            try:
                page.goto(address, wait_until='load')
            except PlaywrightError as error:
                # この実行環境ではブラウザのページ遷移自体が管理者制限で
                # ブロックされる。set_contentなら画像・音声処理のみ実試験できるが、
                # opaque originではIndexedDB/localStorageを検証できない。
                navigation = 'opaque_origin_fallback'
                navigation_error = str(error).split('\n', 1)[0]
                # 失敗したナビゲーションで破棄済みの実行コンテキストを再利用しない。
                page.close()
                page = context.new_page()
                page.on('pageerror', lambda err: errors.append(str(err)))
                page.set_content(HTML.read_text(encoding='utf-8'))
            page.locator('#run').click()
            page.wait_for_function("Object.keys(window.phase01Report.tests).length===7 && !document.querySelector('#run').disabled", timeout=15000)
            initial = page.evaluate('window.phase01Report')
            checks = dict(initial['tests'])
            if navigation == 'http_localhost':
                page.reload(wait_until='load')
                page.locator('#restore').click()
                page.wait_for_function("Object.keys(window.phase01Report.tests).length===2 && !document.querySelector('#restore').disabled", timeout=10000)
                restored = page.evaluate('window.phase01Report')
                checks.update(restored['tests'])
            else:
                # 保存テストは失敗ではなく「環境制限により未検証」として区別。
                for k in ('settings_write_read', 'blob_write_read'):
                    checks[k] = {'status':'blocked','reason':'Opaque origin due to navigation being administratively blocked',
                                 'browser_error':initial['tests'][k].get('error','')}
                checks['settings_after_reload']={'status':'not_run','reason':'No permitted persistent document origin'}
                checks['blob_after_reload']={'status':'not_run','reason':'No permitted persistent document origin'}
            passed=[k for k,v in checks.items() if v.get('pass') is True]
            skipped=[k for k,v in checks.items() if v.get('status') in ('blocked','not_run')]
            failed=[k for k,v in checks.items() if k not in passed and k not in skipped]
            result = {
                'phase':'01',
                'tasks':['01-D 画面・操作・ユーザー設定の全調査', '01-E 検証資料・公開環境・非機能要件を集める'],
                'scope':'Only the isolated browser API research probe, NOT game implementation',
                'date_utc':datetime.now(timezone.utc).isoformat(),
                'browser':{'engine':'Chromium', 'version':browser.version, 'headless':True, 'exe':chromium_path},
                'navigation':navigation, 'navigation_error':navigation_error,
                'case_count':len(checks), 'passed':len(passed), 'skipped':skipped, 'failed':failed,
                'cases':checks,
                'format_declarations':initial['meta'].get('canPlayType',{}),
                'page_errors':errors,
                'persistent_after_reload': None if navigation != 'http_localhost' else
                    all(checks[x].get('pass') for x in ('settings_after_reload','blob_after_reload')),
                'note':'canPlayTypeは申告値。ブラウザ別・実際の差替素材・端末・保存の最終検証ではない。',
            }
            browser.close()
            return result
    finally:
        server.shutdown()
        server.server_close()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--chromium', default='/usr/bin/chromium')
    parser.add_argument('--output', default='')
    args = parser.parse_args()
    result = run(args.chromium)
    text = json.dumps(result, ensure_ascii=False, indent=2) + '\n'
    if args.output:
        Path(args.output).write_text(text, encoding='utf-8')
    print(text)
    if result['failed'] or result['page_errors']:
        raise SystemExit(1)
    if result['skipped']:
        raise SystemExit(2)  # 部分検証（完全合格ではない）


if __name__ == '__main__':
    main()
