from pathlib import Path

import pytest

from sensor_monitor.data import generate_sensor_data
from sensor_monitor.detector import detect_anomalies


def test_detect_anomalies_finds_intentional_spikes(tmp_path: Path):
    csv_path = generate_sensor_data(tmp_path / "sample.csv", rows=120)

    anomalies = detect_anomalies(csv_path, window=20, threshold=3.0)

    assert len(anomalies) >= 3
    fields = {item.field for item in anomalies}
    assert "temperature_c" in fields
    assert "vibration_mm_s" in fields or "pressure_kpa" in fields


def test_detect_anomalies_rejects_bad_window(tmp_path: Path):
    csv_path = generate_sensor_data(tmp_path / "sample.csv", rows=120)

    with pytest.raises(ValueError):
        detect_anomalies(csv_path, window=2)


def test_detect_anomalies_rejects_missing_file(tmp_path: Path):
    with pytest.raises(FileNotFoundError):
        detect_anomalies(tmp_path / "missing.csv")
