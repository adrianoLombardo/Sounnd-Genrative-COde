"""Audio effects for the generative engine.

Currently only exposes a single ``FX`` class implementing a "submerge"
style effect.  It applies complementary low/high‑pass filtering followed by
reverb with slowly moving parameters to create a sensation of diving under
water.  Additional effect processors can be added here in the future.
"""

from pyo import ButHP, ButLP, Randi, Sine, Sig, WGVerb


class FX:
    """HP/LP filtering and reverb with slow modulation.

    Parameters
    ----------
    source: pyo.PyoObject
        Incoming audio signal to process.
    depth: float
        Value in the range 0-1 controlling how muffled the sound is.
    """

    def __init__(self, source, depth: float = 0.5):
        self.depth = Sig(depth)

        # Base cutoff frequencies mapped from depth
        lp_base = Sig(6000) - self.depth * 5800  # 6000 -> 200 Hz
        hp_base = Sig(20) + self.depth * 180     # 20 -> 200 Hz

        # Random slow modulation to simulate rises/immersions
        self.lp_mod = Randi(min=0.7, max=1.3, freq=0.05)
        self.hp_mod = Randi(min=0.7, max=1.3, freq=0.04)

        low = ButLP(source, freq=lp_base * self.lp_mod)
        self.filtered = ButHP(low, freq=hp_base * self.hp_mod)

        # Reverb with slowly changing wet/dry balance
        self.rev_mod = Sine(freq=0.03, mul=0.05, add=0.35)
        self.reverb = WGVerb(self.filtered, feedback=0.86, cutoff=3000, bal=self.rev_mod)

    def out(self):
        """Output the processed signal."""
        self.reverb.out()
        return self
