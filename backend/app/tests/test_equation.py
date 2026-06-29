import numpy as np
import pytest

from app.generator.formulas import abp_equation
from app.generator.generator import generate_one_heartbeat
from app.schemas.abp import ABPUpdateRequest


def test_sys_greater_than_dia_generates_expected_range() -> None:
    beat = generate_one_heartbeat(
        systolic_pressure=120,
        diastolic_pressure=80,
        heart_rate=72,
        sampling_hz=250,
    )
    assert beat.pressures.max() == pytest.approx(120, abs=3.0)
    assert beat.pressures.min() == pytest.approx(80, abs=6.0)


def test_sys_equals_dia_is_flat_waveform() -> None:
    t = np.linspace(0.0, 1.0, 250, endpoint=False)
    p = abp_equation(
        t=t,
        systolic_pressure=80,
        diastolic_pressure=80,
        rise_time=0.22,
        notch_depth=6.0,
        notch_time=0.42,
        notch_sigma=0.035,
    )
    assert np.ptp(p) < 1e-6
    assert np.allclose(p, 80.0)


def test_sys_less_than_dia_raises_validation_error() -> None:
    with pytest.raises(ValueError):
        ABPUpdateRequest(systolic_pressure=70, diastolic_pressure=80, heart_rate=72)


def test_hr_60_is_one_beat_per_second() -> None:
    beat = generate_one_heartbeat(
        systolic_pressure=120,
        diastolic_pressure=80,
        heart_rate=60,
        sampling_hz=250,
    )
    assert beat.period_seconds == pytest.approx(1.0, abs=1e-6)


def test_hr_120_is_two_beats_per_second() -> None:
    beat = generate_one_heartbeat(
        systolic_pressure=120,
        diastolic_pressure=80,
        heart_rate=120,
        sampling_hz=250,
    )
    assert beat.period_seconds == pytest.approx(0.5, abs=1e-6)


def test_rise_time_changes_peak_position() -> None:
    t = np.linspace(0.0, 1.0, 500, endpoint=False)
    fast = abp_equation(t, 120, 80, rise_time=0.14, notch_depth=6, notch_time=0.42, notch_sigma=0.035)
    slow = abp_equation(t, 120, 80, rise_time=0.32, notch_depth=6, notch_time=0.42, notch_sigma=0.035)

    fast_peak_idx = int(np.argmax(fast))
    slow_peak_idx = int(np.argmax(slow))
    assert fast_peak_idx < slow_peak_idx


def test_notch_depth_increase_makes_notch_deeper() -> None:
    t = np.linspace(0.0, 1.0, 500, endpoint=False)
    shallow = abp_equation(t, 120, 80, rise_time=0.22, notch_depth=2, notch_time=0.42, notch_sigma=0.035)
    deep = abp_equation(t, 120, 80, rise_time=0.22, notch_depth=10, notch_time=0.42, notch_sigma=0.035)

    notch_idx = int(np.argmin(np.abs(t - 0.42)))
    assert deep[notch_idx] < shallow[notch_idx]


def test_notch_width_increase_makes_notch_wider() -> None:
    t = np.linspace(0.0, 1.0, 1000, endpoint=False)
    narrow = abp_equation(t, 120, 80, rise_time=0.22, notch_depth=8, notch_time=0.42, notch_sigma=0.02)
    wide = abp_equation(t, 120, 80, rise_time=0.22, notch_depth=8, notch_time=0.42, notch_sigma=0.06)

    baseline = abp_equation(t, 120, 80, rise_time=0.22, notch_depth=0, notch_time=0.42, notch_sigma=0.02)
    narrow_notch = baseline - narrow
    wide_notch = baseline - wide

    threshold = 0.5
    narrow_width = int(np.sum(narrow_notch > threshold))
    wide_width = int(np.sum(wide_notch > threshold))

    assert wide_width > narrow_width
