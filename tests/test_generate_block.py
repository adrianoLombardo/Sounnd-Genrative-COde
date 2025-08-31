import time
import numpy as np
import pytest
import types
import sys
from pathlib import Path

pytest.importorskip("scipy")
from scipy.signal import lfilter


# Provide a minimal stub for ``ui.controls`` so that ``main`` can be imported
class _StubControls:
    pass


ui_pkg = types.ModuleType("ui")
controls_mod = types.ModuleType("ui.controls")
controls_mod.Controls = _StubControls
sys.modules.setdefault("ui", ui_pkg)
sys.modules.setdefault("ui.controls", controls_mod)

sys.path.append(str(Path(__file__).resolve().parents[1]))

from main import generate_block


class DummyCtrl:
    def __init__(self, bubble_density=0.5, thump_interval=1.0, reverb_wetness=0.2, filter_depth=0.5):
        self.bubble_density = bubble_density
        self.thump_interval = thump_interval
        self.reverb_wetness = reverb_wetness
        self.filter_depth = filter_depth


def reference_generate_block(ctrl, block_size, sample_rate, state):
    t0 = state.get("t", 0.0)
    t = t0 + np.arange(block_size) / sample_rate

    bubble = (np.random.uniform(-1, 1, block_size) * ctrl.bubble_density).astype(np.float32)
    phase = (t % ctrl.thump_interval)
    gate = (phase < 0.1).astype(np.float32)
    thump = gate * np.sin(2 * np.pi * 60 * t)
    block = bubble + thump

    alpha = 1.0 - ctrl.filter_depth
    last = state.get("lp_last", 0.0)
    for i in range(block_size):
        last = alpha * block[i] + (1 - alpha) * last
        block[i] = last
    state["lp_last"] = last

    delay_buf = state.setdefault("reverb_buf", np.zeros(int(0.03 * sample_rate), dtype=np.float32))
    idx = state.setdefault("reverb_idx", 0)
    for i in range(block_size):
        wet = delay_buf[idx]
        out = block[i] * (1 - ctrl.reverb_wetness) + wet * ctrl.reverb_wetness
        delay_buf[idx] = block[i] + wet * 0.5
        block[i] = out
        idx = (idx + 1) % len(delay_buf)
    state["reverb_idx"] = idx
    state["t"] = t[-1] + 1 / sample_rate
    return block


def test_generate_block_matches_reference_and_stateful():
    sample_rate = 44100
    block_size = 256
    ctrl = DummyCtrl()
    state_vec = {}
    state_ref = {}
    for seed in (0, 1):
        np.random.seed(seed)
        out_vec = generate_block(ctrl, block_size, sample_rate, state_vec)
        np.random.seed(seed)
        out_ref = reference_generate_block(ctrl, block_size, sample_rate, state_ref)
        assert np.allclose(out_vec, out_ref)
    assert np.isclose(state_vec["lp_last"], state_ref["lp_last"])


def loop_filter(block, alpha, last):
    for i in range(len(block)):
        last = alpha * block[i] + (1 - alpha) * last
        block[i] = last
    return block


def vectorized_filter(block, alpha, last):
    beta = 1 - alpha
    block, _ = lfilter([alpha], [1, -beta], block, zi=[beta * last])
    return block


def test_vectorized_low_pass_faster():
    alpha = 0.2
    last = 0.0
    block = np.random.randn(100000)

    start = time.perf_counter()
    loop_filter(block.copy(), alpha, last)
    loop_time = time.perf_counter() - start

    start = time.perf_counter()
    vectorized_filter(block.copy(), alpha, last)
    vec_time = time.perf_counter() - start

    assert vec_time < loop_time
