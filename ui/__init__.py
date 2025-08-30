"""User interface package."""

from engine import Engine
from .controls import Controls


class UI:
    """Minimal UI scaffold."""

    def __init__(self, engine: Engine):
        self.engine = engine
        self.controls = Controls(engine)

    def run(self) -> None:
        """Run the UI (placeholder)."""
        self.controls.render()
