"""Simple generative voices and a lightweight voice manager.

This module defines a few primitive synth voices used by the engine along with
the :class:`Voices` collection which keeps track of running voices.  The voices
are intentionally minimal and rely on the `pyo` objects they wrap for audio
processing.
"""

from random import uniform
from pyo import Sine, SineLoop, Sig, Randi, Choice, Metro, TrigEnv, HannTable, midiToHz

# Minor scale intervals in semitones
_MINOR_SCALE = [0, 2, 3, 5, 7, 8, 10]


class Drone:
    """Sustained tone with a slowly modulated frequency."""

    def __init__(self, base_freq=110, amp=0.3):
        # Slow LFO to drift the drone frequency.
        lfo_rate = uniform(0.02, 0.08)
        self.lfo = Sine(freq=lfo_rate, mul=5, add=base_freq)
        self.osc = SineLoop(freq=self.lfo, feedback=0.05, mul=amp)

    def out(self):
        self.osc.out()
        return self


class Thump:
    """Percussive thump with randomized trigger intervals."""

    def __init__(self, base_interval=0.5, amp=0.5):
        interval = Sig(base_interval)
        # Random modulation of the interval to vary the thump timing.
        mod = Randi(min=0.5, max=1.5, freq=0.5)
        mod_interval = interval * mod
        self.metro = Metro(time=mod_interval).play()
        self.env = TrigEnv(self.metro, table=HannTable(), dur=0.02, mul=amp)
        self.osc = Sine(freq=60, mul=self.env)

    def out(self):
        self.osc.out()
        return self


class Bubbles:
    """Soft bubbling tones choosing random minor-scale pitches."""

    def __init__(self, root=60, amp=0.1):
        notes = [root + n for n in _MINOR_SCALE]
        self.pitch = Choice(notes, freq=4)
        freq = midiToHz(self.pitch)
        self.metro = Metro(time=0.25).play()
        self.env = TrigEnv(self.metro, table=HannTable(), dur=0.1, mul=amp)
        self.osc = Sine(freq=freq, mul=self.env)

    def out(self):
        self.osc.out()
        return self

"""Voice management."""


class Voices:
    """Manage a collection of active voice objects.

    Voices added via :meth:`add` are started immediately (calling their
    ``out`` method) and tracked internally.  They can later be removed
    individually or all at once with :meth:`stop_all`.
    """

    def __init__(self) -> None:
        self.active: list = []

    def add(self, voice):
        """Add *voice* to the active list and start it."""
        self.active.append(voice)
        if hasattr(voice, "out"):
            voice.out()
        return voice

    def remove(self, voice):
        """Stop and remove *voice* if it is active."""
        if voice in self.active:
            obj = getattr(voice, "osc", voice)
            if hasattr(obj, "stop"):
                obj.stop()
            self.active.remove(voice)

    def stop_all(self):
        """Stop and remove all active voices."""
        for v in list(self.active):
            obj = getattr(v, "osc", v)
            if hasattr(obj, "stop"):
                obj.stop()
        self.active.clear()

