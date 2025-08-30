"""Audio processing utilities for the sound generator project.

This module defines a small processing chain composed of submerge-style
filtering, optional reverb, a dynamics compressor and a soft clipper.
It returns both the processed audio signal and a ``PeakAmp`` object that can
be used to monitor the output level of the signal in real-time.

The implementation relies on the :mod:`pyo` package.  The functions are
written so that the module can be imported even when pyo is not installed;
runtime errors will be raised when the processing functions are actually
used without pyo present.
"""
from __future__ import annotations

from typing import Tuple

try:  # pragma: no cover - handled gracefully for environments without pyo
    from pyo import (
        LPF,
        HPF,
        WGVerb,
        Compress,
        SoftClip,
        PeakAmp,
    )
except Exception as exc:  # pragma: no cover
    LPF = HPF = WGVerb = Compress = SoftClip = PeakAmp = None  # type: ignore
    _import_error = exc
else:
    _import_error = None


def _require_pyo() -> None:
    """Raise an informative error if :mod:`pyo` is not available."""
    if _import_error is not None:
        raise RuntimeError(
            "The pyo library is required for audio processing but could not be "
            f"imported: {_import_error}"
        )


def apply_submerge_filters(audio, depth: float):
    """Apply HPF/LPF filters to simulate submersion.

    Parameters
    ----------
    audio: pyo object
        The incoming audio signal to filter.
    depth: float
        A value in the range 0-1 representing how deep the signal is
        submerged.  ``0`` leaves the sound mostly untouched while ``1``
        produces a heavily muffled signal.
    """
    _require_pyo()
    # Clamp depth to [0, 1]
    depth = max(0.0, min(1.0, depth))

    # Map depth to cutoff frequencies.
    # At depth==0 -> HPF at 20Hz, LPF at 20000Hz (almost no filtering)
    # At depth==1 -> HPF at 1000Hz, LPF at 1000Hz (narrow band)
    min_hpf, max_hpf = 20.0, 1000.0
    min_lpf, max_lpf = 1000.0, 20000.0

    hpf_freq = min_hpf + depth * (max_hpf - min_hpf)
    lpf_freq = max_lpf - depth * (max_lpf - min_lpf)

    filtered = HPF(audio, freq=hpf_freq)
    filtered = LPF(filtered, freq=lpf_freq)
    return filtered


def add_reverb(audio, wet: float):
    """Add reverb to the signal using :class:`pyo.WGVerb`.

    Parameters
    ----------
    audio: pyo object
        Audio signal to process.
    wet: float
        The wet/dry balance, 0 meaning completely dry and 1 meaning fully
        reverberated.
    """
    _require_pyo()
    wet = max(0.0, min(1.0, wet))
    # ``bal`` controls wetness in WGVerb
    return WGVerb(audio, feedback=0.8, cutoff=5000, bal=wet)


def process_audio(audio, depth: float = 0.0, wet: float = 0.0) -> Tuple[object, object]:
    """Apply the full processing chain.

    Parameters
    ----------
    audio: pyo object
        The input audio signal.
    depth: float, optional
        Depth value used by :func:`apply_submerge_filters`.
    wet: float, optional
        Amount of reverb to apply.

    Returns
    -------
    Tuple[object, object]
        The processed audio signal and a :class:`pyo.PeakAmp` instance used as
        a peak level monitor.
    """
    _require_pyo()

    processed = apply_submerge_filters(audio, depth)
    processed = add_reverb(processed, wet)

    # Compressor to tame peaks
    processed = Compress(processed, thresh=-20, ratio=4.0, risetime=0.01, falltime=0.1)

    # Soft clipping to prevent digital overs
    processed = SoftClip(processed)

    # Peak meter for monitoring
    peak = PeakAmp(processed)

    return processed, peak
