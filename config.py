"""Application configuration defaults."""

from dataclasses import dataclass, field
from typing import Any, Dict, Optional


@dataclass
class Settings:
    """Default parameters for the sound generation engine."""

    seed: Optional[int] = None
    minutes: int = 3
    export: bool = False
    preset: str = "basic"
    out_gain: float = 0.8
    depth: float = 0.5
    preset_defaults: Dict[str, Dict[str, Any]] = field(
        default_factory=lambda: {
            "basic": {"voices": ["sine"], "fx": []},
            "ambient": {"voices": ["pad"], "fx": ["reverb"]},
        }
    )
