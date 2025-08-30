# Sounnd-Generative-Code

Generative audio experiments powered by the [pyo](https://ajaxsoundstudio.com/software/pyo/) synthesis library.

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

## Examples

Start an interactive session using the default settings:

```bash
python main.py
```

Export a four‑minute loop to `loop.wav` using a fixed seed and preset:

```bash
python main.py --minutes 4 --export loop.wav --preset ambient --seed 1234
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
