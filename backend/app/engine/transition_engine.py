from app.engine.patient_state import PhysiologicalParameters

class TransitionEngine:
    """
    Smoothly interpolates between current and target physiological parameters.
    """
    def __init__(self, update_rate_ms: float = 20.0):
        self.update_rate_s = update_rate_ms / 1000.0

        # Maximum change per second
        self.max_rate_hr = 5.0      # bpm per second
        self.max_rate_sys = 10.0    # mmHg per second
        self.max_rate_dia = 10.0    # mmHg per second
        self.max_rate_rr = 2.0      # breaths per min per second
        self.max_rate_comp = 0.1    # compliance units per second
        self.max_rate_co = 0.5      # L/min per second

    def step(self, current: PhysiologicalParameters, target: PhysiologicalParameters) -> PhysiologicalParameters:
        next_state = current.copy()
        
        # Helper to smoothly step a value towards target
        def step_val(curr: float, targ: float, max_rate: float) -> float:
            diff = targ - curr
            max_step = max_rate * self.update_rate_s
            if abs(diff) <= max_step:
                return targ
            return curr + (max_step if diff > 0 else -max_step)

        next_state.heart_rate = step_val(current.heart_rate, target.heart_rate, self.max_rate_hr)
        next_state.systolic_pressure = step_val(current.systolic_pressure, target.systolic_pressure, self.max_rate_sys)
        next_state.diastolic_pressure = step_val(current.diastolic_pressure, target.diastolic_pressure, self.max_rate_dia)
        next_state.respiratory_rate = step_val(current.respiratory_rate, target.respiratory_rate, self.max_rate_rr)
        next_state.vascular_compliance = step_val(current.vascular_compliance, target.vascular_compliance, self.max_rate_comp)
        next_state.cardiac_output = step_val(current.cardiac_output, target.cardiac_output, self.max_rate_co)
        
        # Discrete state changes immediately
        next_state.rhythm = target.rhythm
        next_state.artifact_level = target.artifact_level

        return next_state
