from dataclasses import dataclass
from app.engine.patient_state import PhysiologicalParameters

@dataclass
class EquationParameters:
    rise_time: float
    notch_depth: float
    notch_time: float
    notch_width: float
    # Decay constant is intrinsically tied to rise_time in the Gamma variate.
    # We expose it here for conceptual clarity, but it may just map back to rise_time internally.
    decay_constant: float


class ParameterMapper:
    """
    PhysiologyEngine/ParameterMapper
    Converts physiological parameters into mathematical equation parameters.
    """

    @staticmethod
    def map_to_equation(state: PhysiologicalParameters, beat_period: float) -> EquationParameters:
        hr = max(30.0, state.heart_rate)
        
        # 1. Rise Time (Tr) & Decay Constant
        # Lower vascular compliance means stiffer vessels -> faster rise and faster decay.
        # Higher HR naturally shortens the rise time.
        # We use compliance as a multiplier: lower compliance = smaller Tr.
        base_rise_time = 11.0 / hr
        compliance_factor = max(0.1, state.vascular_compliance)
        rise_time = base_rise_time * compliance_factor
        
        # 2. Notch Timing (tn)
        # Occurs earlier at higher heart rates, as a percentage of the beat period.
        # Normal at 60 bpm is ~40%. At 200 bpm, ~25%.
        # We can interpolate this percentage based on HR.
        # Let's derive it linearly: 60 -> 0.40, 200 -> 0.25
        # slope = (0.25 - 0.40) / (200 - 60) = -0.15 / 140 = -0.00107
        # percent = 0.40 + (hr - 60) * slope
        notch_percent = 0.40 - ((hr - 60) * 0.00107)
        notch_percent = max(0.15, min(0.60, notch_percent))
        notch_time = beat_period * notch_percent
        
        # 3. Notch Width (sigma)
        # Narrower at higher HR.
        notch_width = 0.035 * (70.0 / hr)
        
        # 4. Notch Depth (N)
        # Proportional to pulse pressure.
        pulse_pressure = max(1.0, state.systolic_pressure - state.diastolic_pressure)
        notch_depth = pulse_pressure * 0.15

        return EquationParameters(
            rise_time=rise_time,
            notch_depth=notch_depth,
            notch_time=notch_time,
            notch_width=notch_width,
            decay_constant=rise_time  # In the Gamma variate equation, Tr is the decay constant
        )
