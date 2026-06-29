import asyncio
import time
from app.engine.patient_state import patient_state
from app.engine.transition_engine import TransitionEngine
from app.engine.abp_generator import ABPGenerator
from app.engine.packet_encoder import PacketEncoder
from app.engine.parameter_mapper import ParameterMapper
from app.services.ws_hub import ws_hub

class SimulationEngine:
    def __init__(self, tick_rate_ms: float = 20.0):
        self.tick_rate_ms = tick_rate_ms
        self.tick_rate_s = tick_rate_ms / 1000.0
        self.running = False
        self.task: asyncio.Task | None = None
        
        # Modules
        self.transition_engine = TransitionEngine(update_rate_ms=tick_rate_ms)
        self.abp_generator = ABPGenerator(sample_rate=500)

    async def start(self):
        if self.running:
            return
        self.running = True
        self.task = asyncio.create_task(self._loop())

    async def stop(self):
        self.running = False
        if self.task:
            self.task.cancel()
            try:
                await self.task
            except asyncio.CancelledError:
                pass
            self.task = None

    async def _loop(self):
        while self.running:
            loop_start = time.perf_counter()
            
            # 1. Read current state
            current = patient_state.current
            target = patient_state.target

            # 2. Update transitions
            next_state = self.transition_engine.step(current, target)
            patient_state.update_current(next_state)

            # 3. Simulate SA Node pacing (since we don't have ECG integrated yet)
            # We track time since last beat and fire an R-wave when it exceeds the period
            current_period = 60.0 / max(1.0, next_state.heart_rate)
            if not hasattr(self, 'time_since_last_r_wave'):
                self.time_since_last_r_wave = current_period # Fire immediately on start
            
            self.time_since_last_r_wave += self.tick_rate_s
            if self.time_since_last_r_wave >= current_period:
                self.time_since_last_r_wave -= current_period
                self.abp_generator.on_r_wave(time.time())

            # 4. Map Physiology to Equation Parameters
            eq_params = ParameterMapper.map_to_equation(next_state, current_period)

            # 5. Generate ABP samples (for 20ms)
            times, pressures = self.abp_generator.generate_chunk(dt=self.tick_rate_s, state=next_state, eq_params=eq_params)
            
            # 6. If we have connections, send it!
            if ws_hub._connections:
                packet = PacketEncoder.encode_abp_packet(
                    timestamp=time.time(),
                    state=next_state,
                    times=times,
                    pressures=pressures,
                    sample_rate=self.abp_generator.sample_rate
                )
                await ws_hub.broadcast_json(packet)

            # 5. Sleep for the remainder of the tick
            elapsed = time.perf_counter() - loop_start
            sleep_time = max(0.0, self.tick_rate_s - elapsed)
            await asyncio.sleep(sleep_time)

# Singleton
simulation_engine = SimulationEngine(tick_rate_ms=20.0)
