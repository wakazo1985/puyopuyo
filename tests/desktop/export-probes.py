"""Export the exact existing browser probe literals, without importing Playwright.

The packaged Windows runner shares production regression measurement bodies,
but its orchestration starts the actual exe and exercises its local origin.
Missing or ambiguous source expressions fail the test, never skip a probe.
"""
import ast
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "browser"

def literal(file, target):
    tree = ast.parse((root / file).read_text(encoding="utf-8"))
    matches = [
        n.value for n in ast.walk(tree)
        if isinstance(n, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == target for t in n.targets)
    ]
    if len(matches) != 1:
        raise ValueError((file, target, len(matches)))
    expr = matches[0]
    if isinstance(expr, ast.Call):
        if not isinstance(expr.func, ast.Attribute) or expr.func.attr != "evaluate":
            raise ValueError((file, target, "not page.evaluate"))
        expr = expr.args[0]
    value = ast.literal_eval(expr)
    if not isinstance(value, str) or not value:
        raise ValueError((file, target, "not JS string"))
    return value

def setup(file, identifier):
    tree = ast.parse((root / file).read_text(encoding="utf-8"))
    matches = [
        n.args[0].value for n in ast.walk(tree)
        if isinstance(n, ast.Call)
        and isinstance(n.func, ast.Attribute) and n.func.attr == "evaluate"
        and n.args and isinstance(n.args[0], ast.Constant)
        and isinstance(n.args[0].value, str) and identifier in n.args[0].value
    ]
    if len(matches) != 1:
        raise ValueError((file, identifier, len(matches)))
    return matches[0]

print(json.dumps({
    "chainSetup": setup("se_realtime.py", "window.realSE=new"),
    "chain": literal("se_realtime.py", "result"),
    "signalSetup": setup("se_signal.py", "window.signalAudio=new"),
    "signal": literal("se_signal.py", "digital"),
    "htmlSetup": setup("se_signal.py", "window.htmlAudio=new"),
    "bgmSetup": setup("bgm.py", "window.musicTest=new"),
    "bgm": literal("bgm.py", "result"),
    "padInit": literal("gamepad.py", "INIT"),
    "input": literal("input_latency.py", "PROBE"),
}))
