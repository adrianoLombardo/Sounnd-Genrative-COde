
import argparse
import time
from typing import List

import numpy as np

try:  # Optional; playback is skipped if sounddevice is unavailable.
    import sounddevice as sd  # type: ignore
except Exception:  # pragma: no cover - dependency may be missing
    sd = None

from ui.controls import Controls


def generate_block(ctrl: Controls, block_size: int, sample_rate: int,
                    state: dict) -> np.ndarray:
    """Generate a block of audio based on the current control values."""
    t0 = state.get("t", 0.0)
    t = t0 + np.arange(block_size) / sample_rate

    # Bubble noise
    bubble = (np.random.uniform(-1, 1, block_size) * ctrl.bubble_density).astype(np.float32)

    # Thump: short 60 Hz burst every ``thump_interval`` seconds
    phase = (t % ctrl.thump_interval)
    gate = (phase < 0.1).astype(np.float32)  # 100ms pulse
    thump = gate * np.sin(2 * np.pi * 60 * t)

    block = bubble + thump

    # Simple low-pass filter
    alpha = 1.0 - ctrl.filter_depth
    last = state.get("lp_last", 0.0)
    for i in range(block_size):
        last = alpha * block[i] + (1 - alpha) * last
        block[i] = last
    state["lp_last"] = last

    # Primitive reverb (30ms delay line)
    delay_buf: np.ndarray = state.setdefault(
        "reverb_buf", np.zeros(int(0.03 * sample_rate), dtype=np.float32)
    )
    idx = state.setdefault("reverb_idx", 0)
    for i in range(block_size):
        wet = delay_buf[idx]
        out = block[i] * (1 - ctrl.reverb_wetness) + wet * ctrl.reverb_wetness
        delay_buf[idx] = block[i] + wet * 0.5
        block[i] = out
        idx = (idx + 1) % len(delay_buf)
    state["reverb_idx"] = idx

    state["t"] = t[-1] + 1 / sample_rate
    return block


def main() -> None:
    parser = argparse.ArgumentParser(description="Simple generative sound demo")
    parser.add_argument("--duration", type=float, default=5.0, help="Playback duration in seconds")
    parser.add_argument(
        "--export", type=str, default=None, metavar="PATH", help="Export mixed output to WAV file"
    )
    args = parser.parse_args()

    sample_rate = 44100
    block_size = 1024
    blocks = int(args.duration * sample_rate / block_size)

    ctrl = Controls()
    state: dict = {}
    recorded: List[np.ndarray] = []

    if sd is not None:
        stream = sd.OutputStream(samplerate=sample_rate, channels=1, blocksize=block_size)
        stream.start()
    else:  # pragma: no cover - playback not available
        stream = None

    try:
        for _ in range(blocks):
            block = generate_block(ctrl, block_size, sample_rate, state)
            if stream is not None:
                stream.write(block.astype(np.float32))
            else:
                time.sleep(block_size / sample_rate)
            if args.export:
                recorded.append(block.copy())
            ctrl.poll()
            if ctrl.quit:
                break
    finally:
        if stream is not None:
            stream.stop()
            stream.close()
        ctrl.close()

    if args.export and recorded:
        data = np.concatenate(recorded)
        # Normalize and convert to int16
        pcm = np.clip(data, -1.0, 1.0)
        pcm = (pcm * 32767).astype(np.int16)
        with open(args.export, "wb") as f:
            import wave

            with wave.open(f, "w") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(sample_rate)
                wf.writeframes(pcm.tobytes())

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
