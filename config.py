"""Application configuration defaults and mood presets."""

from dataclasses import dataclass
from typing import Dict, Optional


@dataclass
class Settings:
    """Runtime settings for the generative engine."""

    seed: Optional[int] = None
    minutes: int = 3
    export: Optional[str] = None
    preset: Optional[str] = None
    out_gain: float = 0.8
    bubble_density: float = 0.5
    thump_interval: float = 1.0
    reverb_wetness: float = 0.4
    depth: float = 0.5


# Preset definitions with different "mood" intensities.
PRESETS: Dict[str, Dict[str, float]] = {
    "notte_profonda": {
        "bubble_density": 0.4,
        "thump_interval": 1.6,
        "reverb_wetness": 0.6,
        "depth": 0.8,
    },
    "corrente_fredda": {
        "bubble_density": 0.6,
        "thump_interval": 1.2,
        "reverb_wetness": 0.3,
        "depth": 0.4,
    },
    "caverna": {
        "bubble_density": 0.3,
        "thump_interval": 2.0,
        "reverb_wetness": 0.7,
        "depth": 0.9,
    },
}


def apply_preset(settings: Settings, name: Optional[str]) -> Settings:
    """Merge ``settings`` with the preset ``name`` if available."""
    if not name:
        return settings
    params = PRESETS.get(name)
    if not params:
        return settings
    for key, value in params.items():
        setattr(settings, key, value)
    settings.preset = name
    return settings
