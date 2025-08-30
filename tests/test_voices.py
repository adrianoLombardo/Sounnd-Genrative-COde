import types
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

import voices


class PyoModule(types.ModuleType):
    class PyoObject:
        pass

    class Sig(PyoObject):
        def __init__(self, value=None, time=None):
            self.value = value
            self.time = time

    class SigTo(Sig):
        def __rtruediv__(self, other):
            return other / self.value

        def __mul__(self, other):
            return self.value * other

        __rmul__ = __mul__

    class Sine(PyoObject):
        def __init__(self, freq=None, mul=None):
            self.freq = freq
            self.mul = mul

    class Metro(PyoObject):
        def __init__(self, time=None):
            self.time = time

        def play(self):
            return self

    class HannTable(PyoObject):
        pass

    class TrigEnv(PyoObject):
        def __init__(self, *args, **kwargs):
            pass

    class TrigRand(PyoObject):
        def __init__(self, *args, **kwargs):
            pass

    class LinTable(PyoObject):
        def __init__(self, *args, **kwargs):
            pass

    class Mix(PyoObject):
        def __init__(self, voices_list, voices=1):
            self.voices_list = voices_list


def install_stub(monkeypatch):
    module = PyoModule("pyo")
    monkeypatch.setitem(sys.modules, "pyo", module)
    return module


def test_build_drone_returns_types(monkeypatch):
    pyo = install_stub(monkeypatch)
    audio, controls = voices.build_drone(0)
    assert isinstance(audio, pyo.PyoObject)
    assert isinstance(controls, dict)
    assert all(isinstance(v, pyo.PyoObject) for v in controls.values())


def test_build_bubbles_returns_types(monkeypatch):
    pyo = install_stub(monkeypatch)
    audio, controls = voices.build_bubbles(1)
    assert isinstance(audio, pyo.PyoObject)
    assert isinstance(controls, dict)
    assert all(isinstance(v, pyo.PyoObject) for v in controls.values())


def test_build_thumps_returns_types(monkeypatch):
    pyo = install_stub(monkeypatch)
    audio, controls = voices.build_thumps(2)
    assert isinstance(audio, pyo.PyoObject)
    assert isinstance(controls, dict)
    assert all(isinstance(v, pyo.PyoObject) for v in controls.values())


def test_mix_voices(monkeypatch):
    pyo = install_stub(monkeypatch)
    a1, _ = voices.build_drone(0)
    a2, _ = voices.build_drone(1)
    mixed = voices.mix_voices(a1, a2)
    assert isinstance(mixed, pyo.PyoObject)
