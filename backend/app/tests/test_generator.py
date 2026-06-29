import numpy as np
import pytest

from app.generator.generator import generate_one_heartbeat


def test_one_heartbeat_is_generated() -> None:
    beat = generate_one_heartbeat(
        systolic_pressure=120,
        diastolic_pressure=80,
        heart_rate=72,
        sampling_hz=250,
    )
    assert len(beat.times) > 0
    assert len(beat.pressures) > 0


def test_no_missing_samples() -> None:
    beat = generate_one_heartbeat(120, 80, 72, 250)
    assert len(beat.times) == len(beat.pressures)


def test_no_nan_or_inf_values() -> None:
    beat = generate_one_heartbeat(120, 80, 72, 250)
    assert not np.isnan(beat.pressures).any()
    assert np.isfinite(beat.pressures).all()


def test_correct_sampling_frequency() -> None:
    sampling_hz = 250
    beat = generate_one_heartbeat(120, 80, 60, sampling_hz)
    dt = np.diff(beat.times)
    assert np.allclose(dt, 1.0 / sampling_hz, atol=1e-9)


def test_expected_sample_count_for_2_seconds_period() -> None:
    beat = generate_one_heartbeat(120, 80, 30, 250)
    assert len(beat.pressures) == 500


def test_sampling_250_and_500_keep_shape_consistent() -> None:
    beat_250 = generate_one_heartbeat(120, 80, 72, 250)
    beat_500 = generate_one_heartbeat(120, 80, 72, 500)

    resampled_500 = beat_500.pressures[::2][: len(beat_250.pressures)]
    assert np.corrcoef(beat_250.pressures, resampled_500)[0, 1] > 0.995
    assert beat_250.pressures.max() == pytest.approx(resampled_500.max(), abs=2.0)
    assert beat_250.pressures.min() == pytest.approx(resampled_500.min(), abs=2.0)
