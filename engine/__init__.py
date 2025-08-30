"""Core sound engine package."""

from config import Settings
from .voices import Voices
from .fx import FX


class Engine:
    """Minimal engine scaffolding."""

    def __init__(self, settings: Settings):
        self.settings = settings
        self.voices = Voices()
        self.fx = FX()

    def start(self) -> None:
        """Start processing (placeholder)."""
        pass
