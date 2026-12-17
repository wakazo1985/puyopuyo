"""02-L additional Linux browser-engine diagnosis, NOT physical Windows/macOS.
Runs the same test bodies without modifying their thresholds or swallowing fails.
Chromium-only extension zoom and CDP quota tests stay in the original full CI.
"""
import argparse
import importlib.metadata
import json
import os
import platform
import subprocess
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from browser_backend import ENGINES

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = "http://127.0.0.1:8000/puyopuyo/"
CASES = [
    "environment_probe.py",
    "run.py",
    "navigation.py",
    "keyboard.py",
    "render.py",
    "se.py",
    "se_integration.py",
    "se_signal.py",
    "se_realtime.py",
    "bgm.py",
    "bgm_fallback.py",
    "assets.py",
    "asset_ui.py",
    "asset_acceptance.py",
    "storage.py",
    "storage_ui.py",
    "storage_acceptance.py",
    "storage_route_errors.py",
    "route_closure.py",
    "gamepad.py",
    "gamepad_settings.py",
    "accessibility.py",
    "input_latency.py",
    "image_display_integration.py"
]

def run(engine):
    env = dict(os.environ, CHAIN_PUZZLE_TEST_ENGINE=engine)
    with sync_playwright() as p:
        browser = getattr(p, engine).launch()
        try:
            version = browser.version
        finally:
            browser.close()
    metadata = {"engine": engine, "browserVersion": version,
                "playwright": importlib.metadata.version("playwright"),
                "os": platform.platform(), "python": platform.python_version(),
                "scope": "Linux/headless actual engine; not a physical PC or controller"}
    print(json.dumps({"stage": "02-L", "crossEngineEnvironment": metadata}), flush=True)
    results = []
    for name in CASES:
        command = [sys.executable, str(HERE / name)]
        if name == "run.py":
            command += ["--browser", engine, "--url", BASE]
        print(f"=== {engine} / {name} ===", flush=True)
        completed = subprocess.run(command, cwd=ROOT, env=env, check=False)
        results.append({"test": name, "exitCode": completed.returncode,
                        "result": "PASS" if completed.returncode == 0 else "FAIL"})
        print(json.dumps({"stage": "02-L", "engine": engine, "case": results[-1]}), flush=True)
    failures = [r for r in results if r["result"] == "FAIL"]
    print(json.dumps({"stage": "02-L", "crossEngine": metadata, "results": results,
                      "pass": len(results)-len(failures), "fail": len(failures),
                      "chromiumOnly": ["browser_zoom.py", "storage_capacity.py"],
                      "physical": "NOT_RUN"}), flush=True)
    return 1 if failures else 0

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--engine", required=True, choices=ENGINES)
    sys.exit(run(parser.parse_args().engine))
