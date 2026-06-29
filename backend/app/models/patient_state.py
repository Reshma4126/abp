from dataclasses import dataclass


@dataclass
class PatientState:
    systolic_pressure: float = 120.0
    diastolic_pressure: float = 80.0
    heart_rate: float = 72.0
    respiratory_rate: float = 14.0

    @property
    def mean_arterial_pressure(self) -> float:
        return self.diastolic_pressure + (self.systolic_pressure - self.diastolic_pressure) / 3.0
