from __future__ import annotations

import csv
import random
from pathlib import Path


def generate_sensor_data(
    output_path: str | Path,
    rows: int = 120,
    seed: int = 42,
) -> Path:
    """Generate repeatable demo sensor data with a few intentional anomalies.

    The dataset simulates a small engineering system with temperature,
    vibration, and pressure readings. A few rows are intentionally pushed
    outside the normal range so the detector has something real to catch.
    """
    if rows < 20:
        raise ValueError("rows must be at least 20 so anomaly detection has enough context")

    random.seed(seed)
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    anomaly_indices = {30, 65, 95}
    with output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=["minute", "temperature_c", "vibration_mm_s", "pressure_kpa"],
        )
        writer.writeheader()

        for minute in range(rows):
            temp = 24.0 + random.uniform(-0.8, 0.8)
            vibration = 1.6 + random.uniform(-0.25, 0.25)
            pressure = 101.0 + random.uniform(-1.0, 1.0)

            if minute in anomaly_indices:
                temp += random.choice([7.5, -6.5])
                vibration += random.choice([2.4, 3.0])
                pressure += random.choice([8.0, -7.0])

            writer.writerow(
                {
                    "minute": minute,
                    "temperature_c": round(temp, 2),
                    "vibration_mm_s": round(vibration, 2),
                    "pressure_kpa": round(pressure, 2),
                }
            )

    return output
