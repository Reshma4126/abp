import numpy as np
from app.engine.patient_state import PhysiologicalParameters
from app.generator.formulas import abp_equation
from app.core.config import settings

from app.engine.parameter_mapper import EquationParameters

class ABPGenerator:
    def __init__(self, sample_rate: int = 500):
        self.sample_rate = sample_rate
        self.current_beat_time = 0.0
        self.global_time = 0.0
        # Wait period before the mechanical pulse starts after the R-wave
        self.electrical_mechanical_delay = 0.200 
        self.is_waiting_for_delay = False
        self.time_since_r_wave = 0.0

    def on_r_wave(self, timestamp: float) -> None:
        """
        Triggered when an electrical R-wave occurs.
        The mechanical ABP pulse will start after a slight physiological delay.
        """
        self.is_waiting_for_delay = True
        self.time_since_r_wave = 0.0

    def generate_chunk(self, dt: float, state: PhysiologicalParameters, eq_params: EquationParameters) -> tuple[np.ndarray, np.ndarray]:
        """
        Generates a chunk of ABP samples over duration dt based on the current state.
        """
        num_samples = max(1, int(dt * self.sample_rate))
        chunk_times = np.zeros(num_samples)
        chunk_pressures = np.zeros(num_samples)

        dt_step = 1.0 / self.sample_rate

        for i in range(num_samples):
            # Handle R-wave delay
            if self.is_waiting_for_delay:
                self.time_since_r_wave += dt_step
                if self.time_since_r_wave >= self.electrical_mechanical_delay:
                    self.is_waiting_for_delay = False
                    # Start the mechanical pulse
                    self.current_beat_time = 0.0

            # Generate single sample
            pressure = abp_equation(
                t=self.current_beat_time,
                systolic_pressure=state.systolic_pressure,
                diastolic_pressure=state.diastolic_pressure,
                rise_time=eq_params.rise_time,
                notch_depth=eq_params.notch_depth,
                notch_time=eq_params.notch_time,
                notch_sigma=eq_params.notch_width,
            )
            
            chunk_times[i] = self.global_time
            chunk_pressures[i] = pressure
            
            self.current_beat_time += dt_step
            self.global_time += dt_step

        # Clip pressures so they don't go below 0
        chunk_pressures = np.clip(chunk_pressures, a_min=0.0, a_max=None)
        
        return chunk_times, chunk_pressures
