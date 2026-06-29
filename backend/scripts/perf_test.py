"""Simple performance harness to generate many ABP waveforms and report timings.

Usage:
    python backend/scripts/perf_test.py --count 1000
"""
import time
import argparse
import tracemalloc

from app.generator.waveform import generate_continuous_waveform


def run(count: int):
    tracemalloc.start()
    t0 = time.perf_counter()
    for i in range(count):
        times, pressures = generate_continuous_waveform(
            systolic_pressure=120,
            diastolic_pressure=80,
            heart_rate=75,
            sampling_hz=250,
            duration_seconds=5.0,
        )
    dt = time.perf_counter() - t0
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"Generated {count} waveforms in {dt:.3f}s -> {count/dt:.1f} wf/s")
    print(f"Memory current={current/1024:.1f}KB peak={peak/1024:.1f}KB")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=1000)
    args = parser.parse_args()
    run(args.count)
