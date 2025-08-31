# Sounnd-Generative-Code

Generative audio experiments powered by the [pyo](https://ajaxsoundstudio.com/software/pyo/) synthesis library. The project contains a small command line demo and an experimental Qt/QML interface.


## Running

- Audio CLI: `python main.py [options]`
- QML interface prototype: `python qml_app.py`

## Virtual environment and `pyo` installation

## Setup


The project is designed to run in a Python virtual environment. Each platform can set up the environment and install `pyo` with the commands below.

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

After activation the shell prompt is prefixed with `(.venv)` and packages installed with `pip` are isolated from the global Python installation.

### Optional dependencies

Install `wxPython` to enable the full set of pyo GUI features:

```bash
pip install wxpython
```

This optional dependency provides the GUI toolkit used by pyo's visual tools.

## Command line interface

Run the generative sound demo from the terminal. On Windows, keyboard input
is handled with a small `msvcrt` fallback so the hotkeys below work from a
standard PowerShell or Command Prompt window:

```bash
python main.py [--duration SECONDS] [--export FILE] [--preset PRESET] [--depth VALUE]
```

| Argument | Description |
|---|---|
| `--duration <s>` | Playback duration in seconds. |
| `--export <f>` | Path to a WAV file to record the mix. |
| `--preset <id>` | Choose one of the built-in sound presets. |
| `--depth <n>` | Override starting filter depth (0-1). |

### Runtime hotkeys

During interactive playback the following keys can be pressed in the terminal:

| Keys | Action |
|------|--------|
| `1` / `2` | Decrease / increase bubble density. |
| `3` / `4` | Decrease / increase thump interval. |
| `5` / `6` | Decrease / increase reverb wetness. |
| `7` / `8` | Decrease / increase filter depth. |
| `q`       | Quit playback and exit. |

### Examples

Start a short interactive session using the default settings:

```bash
python main.py --duration 10
```

Export a four-minute loop to `loop.wav` using a preset:

```bash
python main.py --duration 240 --export loop.wav --preset notte_profonda
```

## Atoms UI prototype

This repository also contains an experimental Qt/QML interface inspired by the "Atoms" synthesizer mock-up. Launch the prototype with:

```bash
python qml_app.py
```

The UI exposes custom QML components located under `qml/components` such as `Knob`, `ArcSlider`, `XYPad`, and `TogglePill`. `Theme.qml` centralizes the color palette and typography. Assets like icons and the Inter variable font are stored in the `assets` directory.

