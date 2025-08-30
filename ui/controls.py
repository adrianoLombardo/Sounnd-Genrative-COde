"""UI controls module."""

from engine import Engine


class Controls:
    """Placeholder UI controls."""

    def __init__(self, engine: Engine):
        self.engine = engine

    def render(self) -> None:
        print("UI initialized with preset:", self.engine.settings.preset)
