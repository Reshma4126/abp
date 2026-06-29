import time
from dataclasses import dataclass
from threading import Lock


@dataclass
class PhysiologicalParameters:
    heart_rate: float
    systolic_pressure: float
    diastolic_pressure: float
    respiratory_rate: float
    rhythm: str = "Normal Sinus Rhythm"
    vascular_compliance: float = 1.0
    cardiac_output: float = 5.0
    artifact_level: float = 0.0

    def copy(self) -> "PhysiologicalParameters":
        return PhysiologicalParameters(
            heart_rate=self.heart_rate,
            systolic_pressure=self.systolic_pressure,
            diastolic_pressure=self.diastolic_pressure,
            respiratory_rate=self.respiratory_rate,
            rhythm=self.rhythm,
            vascular_compliance=self.vascular_compliance,
            cardiac_output=self.cardiac_output,
            artifact_level=self.artifact_level,
        )


class PatientState:
    def __init__(self) -> None:
        self._lock = Lock()
        # Default initialization values
        initial_params = PhysiologicalParameters(
            heart_rate=75.0,
            systolic_pressure=120.0,
            diastolic_pressure=80.0,
            respiratory_rate=16.0,
        )
        self._current = initial_params.copy()
        self._target = initial_params.copy()
        self._last_update_time = time.time()

    @property
    def current(self) -> PhysiologicalParameters:
        with self._lock:
            return self._current.copy()

    @property
    def target(self) -> PhysiologicalParameters:
        with self._lock:
            return self._target.copy()

    def set_target(
        self,
        heart_rate: float | None = None,
        systolic_pressure: float | None = None,
        diastolic_pressure: float | None = None,
        respiratory_rate: float | None = None,
        rhythm: str | None = None,
        vascular_compliance: float | None = None,
        cardiac_output: float | None = None,
        artifact_level: float | None = None,
    ) -> None:
        with self._lock:
            if heart_rate is not None:
                self._target.heart_rate = heart_rate
            if systolic_pressure is not None:
                self._target.systolic_pressure = systolic_pressure
            if diastolic_pressure is not None:
                self._target.diastolic_pressure = diastolic_pressure
            if respiratory_rate is not None:
                self._target.respiratory_rate = respiratory_rate
            if rhythm is not None:
                self._target.rhythm = rhythm
            if vascular_compliance is not None:
                self._target.vascular_compliance = vascular_compliance
            if cardiac_output is not None:
                self._target.cardiac_output = cardiac_output
            if artifact_level is not None:
                self._target.artifact_level = artifact_level

    def update_current(self, new_current: PhysiologicalParameters) -> None:
        with self._lock:
            self._current = new_current.copy()
            self._last_update_time = time.time()

    def get_timestamp(self) -> float:
        with self._lock:
            return self._last_update_time

# Singleton instance
patient_state = PatientState()
