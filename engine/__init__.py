"""Core sound engine package.

The package exposes a minimal :class:`Engine` class which wires together
collections of generative voices and audio effects.  Instantiate the engine
with application :class:`~config.Settings` and call :meth:`Engine.start` to
begin audio processing.
"""

from config import Settings
from .voices import Voices
from .fx import FX


class Engine:
    """Minimal engine scaffolding.

    This class is intentionally lightweight – it merely holds references to
    the voice manager and effects processor.  A real application would extend
    this to schedule voices and route audio through the effect chain.
    """

    def __init__(self, settings: Settings):
        self.settings = settings
        self.voices = Voices()
        self.fx = FX()

    def start(self) -> None:
        """Start processing (placeholder)."""
        pass
