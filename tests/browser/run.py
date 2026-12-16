"""02-A only: local static origin and browser bootstrap smoke. Server must already run."""
import argparse
import json
from urllib.parse import urljoin, urlsplit
from urllib.request import urlopen
from playwright.sync_api import sync_playwright

EXPECTED = (
    "index.html", "app/main.mjs", "app/contracts.mjs",
    "app/vendor/index.js", "app/vendor/howler.core.min.js",
    "THIRD_PARTY_NOTICES.md", "licenses/howler-LICENSE.md",
    "licenses/idb-keyval-LICENCE",
)

def run(url: str, browser_name: str) -> None:
    errors = []
    responses = {}
    for path in EXPECTED:
        address = urljoin(url, path)
        with urlopen(address, timeout=10) as response:
            responses[path] = response.status
            assert response.status == 200, (path, response.status)
    origin = (urlsplit(url).scheme, urlsplit(url).netloc)
    with sync_playwright() as p:
        engine = getattr(p, browser_name)
        browser = engine.launch()
        try:
            page = browser.new_page()
            page.on("pageerror", lambda err: errors.append("pageerror: " + str(err)))
            page.on("console", lambda msg: errors.append("console: " + msg.text) if msg.type == "error" else None)
            def inspect_request(req):
                parsed = urlsplit(req.url)
                if (parsed.scheme, parsed.netloc) != origin:
                    errors.append("external request: " + req.url)
            page.on("request", inspect_request)
            response = page.goto(url, wait_until="networkidle")
            assert response is not None and response.status == 200
            page.wait_for_function("document.body.dataset.stage !== '02-A-loading'")
            assert page.locator("body").get_attribute("data-stage") == "02-A-ready"
            assert "固定ライブラリと共通契約の読み込みが完了" in page.locator("#status").inner_text()
            assert not errors, errors
        finally:
            browser.close()
    print(json.dumps({"stage": "02-A", "browser": browser_name, "http": responses,
                      "bootstrap": "PASS", "errors": errors}, ensure_ascii=False))

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", default="http://127.0.0.1:8000/puyopuyo/")
    parser.add_argument("--browser", choices=["chromium", "firefox", "webkit"], default="chromium")
    args = parser.parse_args()
    run(args.url, args.browser)
