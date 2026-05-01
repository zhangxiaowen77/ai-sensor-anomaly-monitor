from __future__ import annotations

import csv
import statistics
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Anomaly:
    minute: int
    field: str
    value: float
    baseline_mean: float
    z_score: float
    reason: str


def _z_score(value: float, history: list[float]) -> float:
    if len(history) < 2:
        return 0.0

    stdev = statistics.stdev(history)
    if stdev == 0:
        return 0.0

    return (value - statistics.mean(history)) / stdev


def detect_anomalies(
    csv_path: str | Path,
    window: int = 20,
    threshold: float = 3.0,
) -> list[Anomaly]:
    """Detect simple rolling z-score anomalies in sensor CSV data.

    This is intentionally transparent instead of overcomplicated. For each
    sensor column, we compare the current value against a rolling baseline
    from the previous readings. If the z-score is large, the point is flagged.
    """
    if window < 5:
        raise ValueError("window must be at least 5")
    if threshold <= 0:
        raise ValueError("threshold must be positive")

    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(path)

    histories: dict[str, list[float]] = {
        "temperature_c": [],
        "vibration_mm_s": [],
        "pressure_kpa": [],
    }
    anomalies: list[Anomaly] = []

    with path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        required = {"minute", *histories.keys()}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"missing required columns: {sorted(missing)}")

        for row in reader:
            minute = int(row["minute"])

            for field, history in histories.items():
                value = float(row[field])
                score = _z_score(value, history)

                if len(history) >= window and abs(score) >= threshold:
                    anomalies.append(
                        Anomaly(
                            minute=minute,
                            field=field,
                            value=value,
                            baseline_mean=round(statistics.mean(history[-window:]), 2),
                            z_score=round(score, 2),
                            reason=f"{field} changed sharply compared with recent baseline",
                        )
                    )

                history.append(value)
                if len(history) > window:
                    del history[0]

    return anomalies
