
from pyo import Biquadx, Sine, Sig


class FilterFX:
    """Simple low-pass filter with depth-controlled LFO modulation."""

    def __init__(self, source, depth=0.5, base_freq=1000):
        self.depth = Sig(depth)
        # LFO tied to depth modulates the cutoff frequency.
        self.lfo = Sine(freq=0.1, mul=base_freq * self.depth, add=base_freq)
        self.filter = Biquadx(source, freq=self.lfo, q=5, type=0)

    def out(self):
        self.filter.out()
        return self

"""Effects chain module."""


class FX:
    """Placeholder effects chain."""

    def __init__(self) -> None:
        self.chain = []

