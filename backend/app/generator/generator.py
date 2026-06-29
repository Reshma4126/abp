from dataclasses import dataclass

import numpy as np
from scipy.signal import savgol_filter

from app.core.config import settings
from app.generator.formulas import abp_equation


@dataclass(frozen=True)
class BeatResult:
    period_seconds: float
    times: np.ndarray
    pressures: np.ndarray


def generate_one_heartbeat(
    systolic_pressure: float,
    diastolic_pressure: float,
    heart_rate: float,
    sampling_hz: int,
) -> BeatResult:
    period = 60.0 / heart_rate
    sample_count = max(2, int(period * sampling_hz))
    times = np.linspace(0.0, period, sample_count, endpoint=False)

    cfg = settings.waveform
    rise_time = cfg.rise_fraction * period
    notch_time = cfg.notch_timing_fraction * period
    notch_sigma = cfg.notch_sigma_fraction * period
    notch_depth_value = cfg.notch_depth

    pressures = abp_equation(
        t=times,
        systolic_pressure=systolic_pressure,
        diastolic_pressure=diastolic_pressure,
        rise_time=rise_time,
        notch_depth=notch_depth_value,
        notch_time=notch_time,
        notch_sigma=notch_sigma,
        pure=False,
    )

    if sample_count >= 11:
        window = min(sample_count - (1 - sample_count % 2), 31)
        if window % 2 == 0:
            window -= 1
        if window >= 5:
            pressures = savgol_filter(pressures, window_length=window, polyorder=3)

    pressures = np.clip(pressures, a_min=0.0, a_max=None)
    return BeatResult(period_seconds=period, times=times, pressures=pressures)
