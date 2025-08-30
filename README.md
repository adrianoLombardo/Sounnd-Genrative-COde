
# Sounnd-Generative-Code

Generative audio experiments powered by the [pyo](https://ajaxsoundstudio.com/software/pyo/) synthesis library.

## Running

- Audio CLI: `python main.py [options]`
- QML interface prototype: `python qml_app.py`

## Virtual environment and `pyo` installation

The project is designed to run in a Python virtual environment. Each platform
can set up the environment and install `pyo` with the commands below:

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
# For Debian/Ubuntu the system libraries are:
#   sudo apt install libportaudio2 libasound2-dev
pip install pyo
```

### Windows (PowerShell)

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install pyo
```

After activation the shell prompt is prefixed with `(.venv)` and packages
installed with `pip` are isolated from the global Python installation.

## Command line interface

Run the program with `python main.py` and the flags below:

| Argument        | Description |
|-----------------|-------------|

| `--seed <int>`  | Seed for the pseudo‑random generators so that runs are reproducible. |
| `--minutes <n>` | Length of the loop to play or export. Defaults to an endless loop when omitted. |
| `--export <f>`  | Path to a WAV file. When supplied the loop is rendered to disk instead of (or in addition to) live playback. |
| `--preset <id>` | Choose one of the built‑in sound presets. |
| `--depth <n>`   | Structural depth of the generative algorithm; higher numbers yield more complexity. |

| `--duration <s>` | Playback duration in seconds. |
| `--export <f>`  | Path to a WAV file to record the mix. |
| `--preset <id>` | Choose one of the built-in sound presets. |
| `--depth <n>`   | Starting filter depth (0-1). |


## Runtime hotkeys

During interactive playback the following keys can be pressed in the terminal:

| Keys | Action |
|------|--------|

| `1` / `2` | Decrease / increase the random seed. |
| `3` / `4` | Cycle to the previous / next preset. |
| `5` / `6` | Decrease / increase the generative depth. |
| `q`       | Quit playback and exit. |

*Planned:* future releases may expose depth control on `7` / `8` for even more
responsive experimentation.

| `1` / `2` | Decrease / increase bubble intensity. |
| `3` / `4` | Decrease / increase thump interval. |
| `5` / `6` | Decrease / increase reverb wetness. |
| `7` / `8` | Decrease / increase filter depth. |
| `q`       | Quit playback and exit. |



## Examples

Start an interactive session using the default settings:

```bash

python main.py
```

Export a four‑minute loop to `loop.wav` using a fixed seed and preset:

```bash
python main.py --minutes 4 --export loop.wav --preset ambient --seed 1234

python main.py --duration 10
```

Export a four-minute loop to `loop.wav` using a preset:

```bash
python main.py --duration 240 --export loop.wav --preset notte_profonda

```

Both examples assume the virtual environment is already activated.



## Atoms UI Prototype

This repository also contains an experimental Qt/QML interface inspired by the
"Atoms" synthesizer mock‑up. The minimal prototype uses PySide6 and can be
launched with:

```bash
python main.py
```

The UI exposes custom QML components located under `qml/components` such as
`Knob`, `ArcSlider`, `XYPad`, and `TogglePill`. `Theme.qml` centralizes the
color palette and typography. Assets like icons and the Inter variable font are
stored in the `assets` directory.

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



