import math

import numpy as np

from app.generator.generator import generate_one_heartbeat


def generate_continuous_waveform(
    systolic_pressure: float,
    diastolic_pressure: float,
    heart_rate: float,
    sampling_hz: int,
    duration_seconds: float,
) -> tuple[np.ndarray, np.ndarray]:
    beat = generate_one_heartbeat(
        systolic_pressure=systolic_pressure,
        diastolic_pressure=diastolic_pressure,
        heart_rate=heart_rate,
        sampling_hz=sampling_hz,
    )

    total_samples = max(2, int(duration_seconds * sampling_hz))
    repeats = max(1, math.ceil(total_samples / len(beat.pressures)))
    pressures = np.tile(beat.pressures, repeats)[:total_samples]
    times = np.arange(total_samples, dtype=float) / float(sampling_hz)
    return times, pressures
