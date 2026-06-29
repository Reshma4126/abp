from threading import Lock

from app.core.config import settings
from app.generator.waveform import generate_continuous_waveform
from app.generator.generator import generate_one_heartbeat
from app.models.patient_state import PatientState
from app.schemas.abp import (
    ABPSample,
    ABPUpdateRequest,
    GenerateRequest,
    GenerateResponse,
    PatientStateResponse,
    WaveformResponse,
)


class AbpService:
    def __init__(self) -> None:
        self._state = PatientState()
        self._lock = Lock()

    def get_state(self) -> PatientStateResponse:
        with self._lock:
            snapshot = PatientState(
                systolic_pressure=self._state.systolic_pressure,
                diastolic_pressure=self._state.diastolic_pressure,
                heart_rate=self._state.heart_rate,
                respiratory_rate=self._state.respiratory_rate,
            )
        return self._state_response(snapshot)

    def update_state(self, request: ABPUpdateRequest) -> PatientStateResponse:
        with self._lock:
            self._state.systolic_pressure = request.systolic_pressure
            self._state.diastolic_pressure = request.diastolic_pressure
            self._state.heart_rate = request.heart_rate
            snapshot = PatientState(
                systolic_pressure=self._state.systolic_pressure,
                diastolic_pressure=self._state.diastolic_pressure,
                heart_rate=self._state.heart_rate,
                respiratory_rate=self._state.respiratory_rate,
            )
        return self._state_response(snapshot)

    def generate_current_waveform(self) -> WaveformResponse:
        with self._lock:
            snapshot = PatientState(
                systolic_pressure=self._state.systolic_pressure,
                diastolic_pressure=self._state.diastolic_pressure,
                heart_rate=self._state.heart_rate,
                respiratory_rate=self._state.respiratory_rate,
            )

        cfg = settings.waveform
        times, pressures = generate_continuous_waveform(
            systolic_pressure=snapshot.systolic_pressure,
            diastolic_pressure=snapshot.diastolic_pressure,
            heart_rate=snapshot.heart_rate,
            sampling_hz=cfg.sampling_hz,
            duration_seconds=cfg.duration_seconds,
        )

        samples = [
            ABPSample(time=float(t), pressure=float(p))
            for t, p in zip(times.tolist(), pressures.tolist(), strict=True)
        ]

        return WaveformResponse(
            sampling_hz=cfg.sampling_hz,
            duration_seconds=cfg.duration_seconds,
            samples=samples,
            patient_state=self._state_response(snapshot),
        )

    def generate_current_pulse(self) -> WaveformResponse:
        with self._lock:
            snapshot = PatientState(
                systolic_pressure=self._state.systolic_pressure,
                diastolic_pressure=self._state.diastolic_pressure,
                heart_rate=self._state.heart_rate,
                respiratory_rate=self._state.respiratory_rate,
            )

        cfg = settings.waveform
        beat = generate_one_heartbeat(
            systolic_pressure=snapshot.systolic_pressure,
            diastolic_pressure=snapshot.diastolic_pressure,
            heart_rate=snapshot.heart_rate,
            sampling_hz=cfg.sampling_hz,
        )

        samples = [
            ABPSample(time=float(t), pressure=float(p))
            for t, p in zip(beat.times.tolist(), beat.pressures.tolist(), strict=True)
        ]

        return WaveformResponse(
            sampling_hz=cfg.sampling_hz,
            duration_seconds=beat.period_seconds,
            samples=samples,
            patient_state=self._state_response(snapshot),
        )

    def update_and_generate(self, request: ABPUpdateRequest) -> WaveformResponse:
        self.update_state(request)
        return self.generate_current_waveform()

    def generate_from_request(self, request: GenerateRequest) -> GenerateResponse:
        if getattr(request, "beatOnly", False):
            # Return a single heartbeat (one period) for client-side looping.
            beat = generate_one_heartbeat(
                systolic_pressure=request.systolic,
                diastolic_pressure=request.diastolic,
                heart_rate=request.heartRate,
                sampling_hz=request.sampleRate,
            )

            return GenerateResponse(samples=beat.pressures.tolist(), time=beat.times.tolist())

        times, pressures = generate_continuous_waveform(
            systolic_pressure=request.systolic,
            diastolic_pressure=request.diastolic,
            heart_rate=request.heartRate,
            sampling_hz=request.sampleRate,
            duration_seconds=request.duration,
        )

        return GenerateResponse(samples=pressures.tolist(), time=times.tolist())

    @staticmethod
    def _state_response(state: PatientState) -> PatientStateResponse:
        return PatientStateResponse(
            systolic_pressure=state.systolic_pressure,
            diastolic_pressure=state.diastolic_pressure,
            heart_rate=state.heart_rate,
            respiratory_rate=state.respiratory_rate,
            mean_arterial_pressure=state.mean_arterial_pressure,
        )


abp_service = AbpService()
