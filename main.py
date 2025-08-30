"""Entry point for the sound generation application."""

import argparse
from config import Settings
from engine import Engine
from ui import UI


def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    defaults = Settings()
    parser = argparse.ArgumentParser(description="Sound generation engine")
    parser.add_argument("--seed", type=int, default=defaults.seed, help="Random seed")
    parser.add_argument(
        "--minutes", type=int, default=defaults.minutes, help="Duration in minutes"
    )
    parser.add_argument(
        "--export", action="store_true", default=defaults.export, help="Export audio"
    )
    parser.add_argument(
        "--preset", type=str, default=defaults.preset, help="Preset name"
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    settings = Settings(
        seed=args.seed,
        minutes=args.minutes,
        export=args.export,
        preset=args.preset,
    )

    engine = Engine(settings)
    ui = UI(engine)
    ui.run()


if __name__ == "__main__":
    main()
