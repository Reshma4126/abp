from app.core.config import settings
from app.generator.waveform import generate_continuous_waveform


class AbpGenerator:
    """Compatibility wrapper around the ABP mathematical waveform engine."""

    def generate(self, systolic_pressure: float, diastolic_pressure: float, heart_rate: float):
        cfg = settings.waveform
        return generate_continuous_waveform(
            systolic_pressure=systolic_pressure,
            diastolic_pressure=diastolic_pressure,
            heart_rate=heart_rate,
            sampling_hz=cfg.sampling_hz,
            duration_seconds=cfg.duration_seconds,
        )
