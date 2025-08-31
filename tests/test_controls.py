import sys
import select
try:
    import termios
    import tty
except ImportError:
    # Provide lightweight fallbacks so tests can run on Windows where
    # the Unix-only `termios`/`tty` modules are unavailable. Tests will
    # monkeypatch attributes on these objects as needed.
    import types

    termios = types.SimpleNamespace()
    tty = types.SimpleNamespace()
    # minimal stubs so tests can monkeypatch/replace these attributes
    termios.tcgetattr = lambda fd: []
    termios.tcsetattr = lambda fd, flag, settings: None
    termios.TCSADRAIN = 0
    tty.setcbreak = lambda fd: None
from pathlib import Path

import pytest

sys.path.append(str(Path(__file__).resolve().parents[1]))

import importlib.util

controls_path = Path(__file__).resolve().parents[1] / "ui" / "controls.py"
spec = importlib.util.spec_from_file_location("controls", controls_path)
controls_module = importlib.util.module_from_spec(spec)
import sys as _sys
# If running on Windows, ensure the fake termios/tty objects are available
# to the import system so `controls.py` picks the termios code path during tests.
_sys.modules.setdefault("termios", termios)
_sys.modules.setdefault("tty", tty)
spec.loader.exec_module(controls_module)
Controls = controls_module.Controls


class DummyStdin:
    def __init__(self, data=""):
        self.data = list(data)

    def fileno(self):
        return 0

    def read(self, n):
        # Return a single-character string or empty string when no data.
        if self.data:
            ch = self.data.pop(0)
            return ch if isinstance(ch, str) else str(ch)
        return ""

    def isatty(self):
        return True


def make_controls(monkeypatch, data=""):
    dummy = DummyStdin(data)
    monkeypatch.setattr(sys, "stdin", dummy)
    monkeypatch.setattr(termios, "tcgetattr", lambda fd: [])
    monkeypatch.setattr(termios, "tcsetattr", lambda fd, flag, settings: None)
    monkeypatch.setattr(tty, "setcbreak", lambda fd: None)
    return Controls()


def test_clamp_reverb_wetness(monkeypatch):
    ctrl = make_controls(monkeypatch)
    ctrl.reverb_wetness = 0.95
    ctrl.increase_reverb_wetness(0.1)
    assert ctrl.reverb_wetness == 1.0
    ctrl.decrease_reverb_wetness(2.0)
    assert ctrl.reverb_wetness == 0.0


def test_clamp_filter_depth(monkeypatch):
    ctrl = make_controls(monkeypatch)
    ctrl.filter_depth = 0.95
    ctrl.increase_filter_depth(0.1)
    assert ctrl.filter_depth == 1.0
    ctrl.decrease_filter_depth(2.0)
    assert ctrl.filter_depth == 0.0


def test_clamp_thump_interval(monkeypatch):
    ctrl = make_controls(monkeypatch)
    ctrl.thump_interval = 0.2
    ctrl.decrease_thump_interval(1.0)
    assert ctrl.thump_interval == 0.1


def test_clamp_bubble_density(monkeypatch):
    ctrl = make_controls(monkeypatch)
    ctrl.bubble_density = 0.0
    ctrl.decrease_bubble_density(1.0)
    assert ctrl.bubble_density == 0.0


def test_poll_quit(monkeypatch):
    ctrl = make_controls(monkeypatch, "q")
    monkeypatch.setattr(select, "select", lambda r, w, x, t: ([sys.stdin], [], []))
    ctrl.poll()
    assert ctrl.quit is True
    ctrl.close()


def test_init_non_interactive(monkeypatch):
    """Controls should safely initialize when stdin is not a TTY."""

    class Boom(Exception):
        pass

    def boom(*args, **kwargs):  # pragma: no cover - should never be called
        raise Boom

    dummy = DummyStdin()
    dummy.isatty = lambda: False
    monkeypatch.setattr(sys, "stdin", dummy)
    monkeypatch.setattr(termios, "tcgetattr", boom)
    monkeypatch.setattr(tty, "setcbreak", boom)
    monkeypatch.setattr(select, "select", boom)

    ctrl = Controls()
    ctrl.poll()  # poll should be a no-op and not raise Boom
    ctrl.close()  # close should also be a no-op
    assert ctrl.quit is False
