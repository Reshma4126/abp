from pathlib import Path

import matplotlib.pyplot as plt

from app.core.config import settings
from app.generator.waveform import generate_continuous_waveform


def main() -> None:
    cases = [
        (120.0, 80.0, 72.0, "120_80"),
        (140.0, 90.0, 72.0, "140_90"),
        (80.0, 40.0, 72.0, "80_40"),
    ]

    output_dir = Path(__file__).resolve().parents[2] / "plots"
    output_dir.mkdir(parents=True, exist_ok=True)

    for systolic, diastolic, heart_rate, label in cases:
        times, pressures = generate_continuous_waveform(
            systolic_pressure=systolic,
            diastolic_pressure=diastolic,
            heart_rate=heart_rate,
            sampling_hz=settings.waveform.sampling_hz,
            duration_seconds=settings.waveform.duration_seconds,
        )

        fig, ax = plt.subplots(figsize=(12, 4))
        ax.plot(times, pressures, linewidth=1.2, color="#0f766e")
        ax.set_title(f"ABP Verification - {int(systolic)}/{int(diastolic)} mmHg")
        ax.set_xlabel("Time (s)")
        ax.set_ylabel("Pressure (mmHg)")
        ax.grid(alpha=0.25)
        fig.tight_layout()
        fig.savefig(output_dir / f"abp_{label}.png", dpi=150)
        plt.close(fig)


if __name__ == "__main__":
    main()
