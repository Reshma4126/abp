from dataclasses import dataclass


@dataclass
class AbpWaveformPoint:
    time: float
    pressure: float
