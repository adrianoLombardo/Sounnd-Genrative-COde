"""Audio voice builders using pyo.

This module provides three simple generative voices built with the
[pyo](https://ajaxsoundstudio.com/software/pyo/) library. Each builder
returns the created :class:`pyo.PyoObject` along with a dictionary of
``Sig`` objects that expose parameters for real-time manipulation.
"""

from __future__ import annotations

import random
from typing import Dict, Tuple


Controls = Dict[str, "pyo.Sig"]


def build_drone(seed: int) -> Tuple["pyo.PyoObject", Controls]:
    """Create a slowly evolving drone.

    Parameters
    ----------
    seed:
        Seed used for deterministic parameter initialisation.

    Returns
    -------
    audio : pyo.PyoObject
        The generated audio signal.
    controls : dict
        Mapping of parameter names to :class:`pyo.Sig` objects. These can be
        changed at runtime to manipulate the sound.
    """
    from pyo import Sine, Sig, SigTo

    rng = random.Random(seed)

    freq = SigTo(value=rng.uniform(40.0, 80.0), time=0.1)
    amp = SigTo(value=0.3, time=0.1)
    osc = Sine(freq=freq, mul=amp)

    controls = {"frequency": freq, "amplitude": amp}
    return osc, controls


def build_bubbles(seed: int) -> Tuple["pyo.PyoObject", Controls]:
    """Create a high pitched bubbling texture.

    Parameters
    ----------
    seed:
        Seed used for deterministic parameter initialisation.

    Returns
    -------
    audio : pyo.PyoObject
        The generated audio signal.
    controls : dict
        Mapping of runtime adjustable parameters.
    """
    from pyo import HannTable, Metro, Sine, Sig, SigTo, TrigEnv, TrigRand

    rng = random.Random(seed)

    density = SigTo(value=rng.uniform(4.0, 10.0), time=0.1)
    met = Metro(time=1.0 / density).play()
    freq_base = SigTo(value=rng.uniform(600.0, 1200.0), time=0.1)
    freq = TrigRand(met, min=freq_base * 0.5, max=freq_base * 1.5)
    env = TrigEnv(met, table=HannTable(), dur=0.1, mul=0.2)
    tone = Sine(freq=freq, mul=env)

    controls = {"density": density, "frequency": freq_base}
    return tone, controls


def build_thumps(seed: int) -> Tuple["pyo.PyoObject", Controls]:
    """Create sporadic low frequency thumps.

    Parameters
    ----------
    seed:
        Seed used for deterministic parameter initialisation.

    Returns
    -------
    audio : pyo.PyoObject
        The generated audio signal.
    controls : dict
        Mapping of runtime adjustable parameters.
    """
    from pyo import LinTable, Metro, Sig, SigTo, Sine, TrigEnv

    rng = random.Random(seed)

    density = SigTo(value=rng.uniform(0.5, 2.0), time=0.1)
    met = Metro(time=1.0 / density).play()
    freq = SigTo(value=rng.uniform(40.0, 90.0), time=0.1)
    env_tbl = LinTable([(0, 0), (100, 1), (8191, 0)])
    env = TrigEnv(met, table=env_tbl, dur=0.4, mul=0.5)
    tone = Sine(freq=freq, mul=env)

    controls = {"density": density, "frequency": freq}
    return tone, controls


def mix_voices(*voices: "pyo.PyoObject") -> "pyo.PyoObject":
    """Sum multiple voices into a single signal."""
    from pyo import Mix

    return Mix(list(voices), voices=1)
