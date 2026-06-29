from dataclasses import dataclass


@dataclass(frozen=True)
class WaveformDefaults:
    sampling_hz: int = 250
    duration_seconds: float = 5.0
    rise_fraction: float = 0.28
    notch_depth: float = 15.0
    notch_timing_fraction: float = 0.42
    notch_sigma_fraction: float = 0.05


@dataclass(frozen=True)
class Settings:
    api_name: str = "Healthcare Simulation Monitor"
    api_version: str = "0.2.0"
    waveform: WaveformDefaults = WaveformDefaults()


settings = Settings()
