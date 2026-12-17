"""Select the installed Playwright engine; preserve Chromium as the default."""
import os
ENGINES = ("chromium", "firefox", "webkit")
def engine_name():
    name = os.environ.get("CHAIN_PUZZLE_TEST_ENGINE", "chromium")
    if name not in ENGINES:
        raise ValueError(f"Unsupported browser engine: {name}")
    return name

def selected_engine(playwright):
    return getattr(playwright, engine_name())
