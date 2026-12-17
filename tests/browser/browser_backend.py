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

# Normal PC profile for WebKit IndexedDB Blob tests. Playwright's ephemeral
# contexts use a private store; do not change the product's documented Blob schema.
# Chromium/Firefox retain their original context behavior.
from tempfile import TemporaryDirectory
from pathlib import Path

class _NormalContext:
    def __init__(self, context):
        self.context = context
        self.initial = context.pages[0] if context.pages else None
        self.closed = False

    def new_page(self):
        if self.initial is not None:
            page, self.initial = self.initial, None
            return page
        return self.context.new_page()

    def close(self):
        if not self.closed:
            self.closed = True
            self.context.close()

    def __getattr__(self, name):
        return getattr(self.context, name)

class _NormalStorageBrowser:
    def __init__(self, engine):
        self.engine = engine
        self.temp = TemporaryDirectory(prefix="chain-puzzle-webkit-")
        self.contexts = []

    def new_context(self, **options):
        profile = Path(self.temp.name) / str(len(self.contexts))
        context = _NormalContext(self.engine.launch_persistent_context(str(profile), headless=True, **options))
        self.contexts.append(context)
        return context

    def new_page(self, **options):
        return self.new_context(**options).new_page()

    def close(self):
        try:
            for context in self.contexts:
                context.close()
        finally:
            self.temp.cleanup()

def normal_storage_browser(playwright):
    engine = selected_engine(playwright)
    return _NormalStorageBrowser(engine) if engine_name() == "webkit" else engine.launch()
