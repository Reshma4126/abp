import numpy as np
from typing import Any
from app.engine.patient_state import PhysiologicalParameters

class PacketEncoder:
    @staticmethod
    def encode_abp_packet(
        timestamp: float,
        state: PhysiologicalParameters,
        times: np.ndarray,
        pressures: np.ndarray,
        sample_rate: int
    ) -> dict[str, Any]:
        """
        Encodes the ABP sample chunk into a standard JSON-serializable dictionary.
        """
        samples = [
            {"time": float(t), "pressure": float(p)}
            for t, p in zip(times.tolist(), pressures.tolist(), strict=True)
        ]

        # Structure matches the WaveformResponse format expected by the frontend
        payload = {
            "sampling_hz": sample_rate,
            "duration_seconds": len(samples) / sample_rate,
            "samples": samples,
            "patient_state": {
                "systolic_pressure": state.systolic_pressure,
                "diastolic_pressure": state.diastolic_pressure,
                "heart_rate": state.heart_rate,
                "respiratory_rate": state.respiratory_rate,
                "mean_arterial_pressure": (state.systolic_pressure + 2 * state.diastolic_pressure) / 3.0,
            }
        }

        return {
            "type": "abp_waveform",
            "timestamp": timestamp,
            "payload": payload
        }
