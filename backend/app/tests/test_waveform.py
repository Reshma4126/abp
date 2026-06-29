from time import perf_counter
import tracemalloc

import numpy as np
import pytest

from app.generator.waveform import generate_continuous_waveform


def test_waveform_duration_and_sample_count() -> None:
    times, pressures = generate_continuous_waveform(120, 80, 72, sampling_hz=250, duration_seconds=5.0)
    assert len(times) == 1250
    assert len(pressures) == 1250


def test_waveform_continuity_between_beats_is_smooth() -> None:
    _, pressures = generate_continuous_waveform(120, 80, 60, sampling_hz=250, duration_seconds=5.0)
    boundaries = [250, 500, 750, 1000]

    for idx in boundaries:
        left = pressures[idx - 1]
        right = pressures[idx]
        assert abs(float(right - left)) < 8.0


@pytest.mark.performance
def test_waveform_generation_is_fast_under_10ms() -> None:
    start = perf_counter()
    generate_continuous_waveform(120, 80, 72, sampling_hz=250, duration_seconds=5.0)
    elapsed_ms = (perf_counter() - start) * 1000
    assert elapsed_ms < 10.0


@pytest.mark.stress
def test_stress_generate_1000_waveforms_no_crash_and_reasonable_memory() -> None:
    tracemalloc.start()
    for _ in range(1000):
        generate_continuous_waveform(140, 90, 88, sampling_hz=250, duration_seconds=5.0)

    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    assert peak_bytes < 100 * 1024 * 1024


@pytest.mark.visual
def test_visual_regression_against_reference_signature() -> None:
    _, pressures = generate_continuous_waveform(120, 80, 72, sampling_hz=250, duration_seconds=5.0)

    reference_head = np.array([
        80.026962, 82.333376, 84.545174, 86.664567, 88.693763,
        90.634972, 92.490402, 94.262262, 95.952761, 97.564109,
    ])
    assert np.allclose(pressures[:10], reference_head, atol=0.75)
    assert float(np.max(pressures)) == pytest.approx(120.0, abs=3.0)
    assert float(np.min(pressures)) == pytest.approx(80.0, abs=6.0)
