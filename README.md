
# Sound Generative Code

A small demonstration script for configuring a synthetic sound engine.

## Usage

```
python main.py [--preset PRESET] [--depth VALUE]
```

- `--preset` selects one of the predefined parameter sets.
- `--depth` overrides the depth after preset/default merging.


# Sounnd-Genrative-COde

A very small generative audio experiment. Run ``main.py`` to start playback
and tweak parameters interactively.

## Usage

```bash
python main.py --duration 10          # play for 10 seconds
python main.py --export output.wav    # record the mix to a WAV file
```

During playback the following keys are recognised:

- ``1``/``2`` – adjust bubble density
- ``3``/``4`` – adjust thump interval
- ``5``/``6`` – adjust reverb wetness
- ``q`` – quit early
=======# Sound Generative Code

This repository contains small building blocks for creating generative audio
with the [pyo](https://ajaxsoundstudio.com/software/pyo/) library.

## Voices

The module `voices.py` exposes helper functions that construct different
synthesised voices:

- `build_drone(seed)` – slowly evolving bass drone.
- `build_bubbles(seed)` – bright bubbling texture.
- `build_thumps(seed)` – irregular low frequency thumps.

Each function returns both the `PyoObject` carrying the audio signal and a
dictionary of control handles (`Sig` objects) that can be manipulated at
runtime. To combine multiple voices together, use the `mix_voices()` helper
which sums any number of voices into a single signal.

```python
from pyo import Server
from voices import build_drone, build_bubbles, build_thumps, mix_voices

s = Server().boot().start()

v1, c1 = build_drone(1)
v2, c2 = build_bubbles(2)
v3, c3 = build_thumps(3)

mix = mix_voices(v1, v2, v3).out()
```


