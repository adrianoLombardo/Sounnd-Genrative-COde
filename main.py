
from pathlib import Path
import sys
from PySide6.QtGui import QGuiApplication, QFontDatabase
from PySide6.QtQml import QQmlApplicationEngine


def main() -> int:
    app = QGuiApplication(sys.argv)
    font = Path(__file__).parent / "assets" / "fonts" / "Inter-Variable.ttf"
    if font.exists():
        QFontDatabase.addApplicationFont(str(font))
    engine = QQmlApplicationEngine()
    qml_file = Path(__file__).parent / "qml" / "Main.qml"
    engine.load(str(qml_file))
    if not engine.rootObjects():
        return -1
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Minimal generative soundscape with preset support."""

from __future__ import annotations

import argparse
import time
from typing import List

import numpy as np

try:  # Optional; playback is skipped if sounddevice is unavailable.
    import sounddevice as sd  # type: ignore
except Exception:  # pragma: no cover - dependency may be missing
    sd = None

from config import PRESETS, Settings, apply_preset
from ui.controls import Controls


def generate_block(ctrl: Controls, block_size: int, sample_rate: int, state: dict) -> np.ndarray:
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

    # Simple low-pass filter controlled by ``filter_depth``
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
    parser.add_argument("--export", type=str, default=None, metavar="PATH", help="Export mixed output to WAV file")
    parser.add_argument("--preset", choices=sorted(PRESETS.keys()), help="Select initial mood preset")
    parser.add_argument("--depth", type=float, help="Override starting filter depth (0-1)")
    args = parser.parse_args()

    settings = Settings(export=args.export, preset=args.preset)
    settings = apply_preset(settings, args.preset)
    if args.depth is not None:
        settings.depth = max(0.0, min(1.0, args.depth))

    sample_rate = 44100
    block_size = 1024
    blocks = int(args.duration * sample_rate / block_size)

    ctrl = Controls(
        bubble_density=settings.bubble_density,
        thump_interval=settings.thump_interval,
        reverb_wetness=settings.reverb_wetness,
        filter_depth=settings.depth,
    )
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


if __name__ == "__main__":
    main()

