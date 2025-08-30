import types
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))

import audio_processing as ap


class DummyFilter:
    def __init__(self, audio, freq):
        self.audio = audio
        self.freq = freq


class DummyWGVerb:
    def __init__(self, audio, feedback, cutoff, bal):
        self.audio = audio
        self.bal = bal


class DummyCompress:
    def __init__(self, audio, **kwargs):
        self.audio = audio


class DummySoftClip:
    def __init__(self, audio):
        self.audio = audio


class DummyPeakAmp:
    def __init__(self, audio):
        self.audio = audio


def enable_pyo(monkeypatch):
    monkeypatch.setattr(ap, "_import_error", None, raising=False)


def test_apply_submerge_filters_clamps(monkeypatch):
    enable_pyo(monkeypatch)
    monkeypatch.setattr(ap, "HPF", DummyFilter)
    monkeypatch.setattr(ap, "LPF", DummyFilter)

    out = ap.apply_submerge_filters("audio", 2.0)
    assert isinstance(out, DummyFilter)
    assert out.freq == 1000.0

    out = ap.apply_submerge_filters("audio", -1.0)
    assert out.freq == 20000.0


def test_add_reverb_clamps(monkeypatch):
    enable_pyo(monkeypatch)
    monkeypatch.setattr(ap, "WGVerb", DummyWGVerb)
    out = ap.add_reverb("audio", 1.5)
    assert isinstance(out, DummyWGVerb)
    assert out.bal == 1.0
    out = ap.add_reverb("audio", -1.0)
    assert out.bal == 0.0


def test_process_audio_chain(monkeypatch):
    enable_pyo(monkeypatch)

    calls = []

    def fake_submerge(audio, depth):
        calls.append(("submerge", depth))
        return audio

    def fake_reverb(audio, wet):
        calls.append(("reverb", wet))
        return audio

    monkeypatch.setattr(ap, "apply_submerge_filters", fake_submerge)
    monkeypatch.setattr(ap, "add_reverb", fake_reverb)
    monkeypatch.setattr(ap, "Compress", DummyCompress)
    monkeypatch.setattr(ap, "SoftClip", DummySoftClip)
    monkeypatch.setattr(ap, "PeakAmp", DummyPeakAmp)

    processed, peak = ap.process_audio("audio", depth=0.3, wet=0.4)
    assert isinstance(processed, DummySoftClip)
    assert isinstance(peak, DummyPeakAmp)
    assert calls == [("submerge", 0.3), ("reverb", 0.4)]
