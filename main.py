#!/usr/bin/env python3
"""Simple CLI to demonstrate preset-based sound configuration."""

from __future__ import annotations

import argparse
from copy import deepcopy
from typing import Any, Dict

# Default parameters for the synthesizer
DEFAULT_PARAMS: Dict[str, Any] = {
    "depth": 1.0,
    "voices": {"count": 1},
    "effects": {"reverb": 0.2, "delay": 0.1},
}

# Preset configurations that can override defaults
PRESETS: Dict[str, Dict[str, Any]] = {
    "notte_profonda": {
        "depth": 0.7,
        "voices": {"count": 2},
        "effects": {"reverb": 0.9, "delay": 0.1},
    },
    "corrente_fredda": {
        "depth": 0.3,
        "voices": {"count": 1},
        "effects": {"reverb": 0.4, "delay": 0.2},
    },
    "caverna": {
        "depth": 0.9,
        "voices": {"count": 3},
        "effects": {"reverb": 0.8, "delay": 0.4},
    },
}


def deep_merge(base: Dict[str, Any], override: Dict[str, Any]) -> Dict[str, Any]:
    """Recursively merge two dictionaries."""
    result = deepcopy(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(result.get(key), dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result


def init_voices(config: Dict[str, Any]) -> None:
    """Stub voice initialisation."""
    count = config["voices"]["count"]
    print(f"Initialising {count} voice{'s' if count != 1 else ''}.")


def init_effects(config: Dict[str, Any]) -> None:
    """Stub effects initialisation."""
    eff = config["effects"]
    print(
        f"Applying effects: reverb={eff['reverb']} delay={eff['delay']} depth={config['depth']}"
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--preset",
        choices=sorted(PRESETS.keys()),
        help="Apply a named preset before processing",
    )
    parser.add_argument(
        "--depth",
        type=float,
        help="Override depth parameter after preset/default merging",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    params = deepcopy(DEFAULT_PARAMS)
    if args.preset:
        params = deep_merge(params, PRESETS[args.preset])

    if args.depth is not None:
        params["depth"] = args.depth

    init_voices(params)
    init_effects(params)


if __name__ == "__main__":
    main()
