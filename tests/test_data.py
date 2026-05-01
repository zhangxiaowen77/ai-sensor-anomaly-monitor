from pathlib import Path

import pytest

from sensor_monitor.data import generate_sensor_data


def test_generate_sensor_data_creates_csv(tmp_path: Path):
    output = tmp_path / "sample.csv"

    generate_sensor_data(output, rows=40)

    text = output.read_text(encoding="utf-8")
    assert "minute,temperature_c,vibration_mm_s,pressure_kpa" in text
    assert len(text.strip().splitlines()) == 41


def test_generate_sensor_data_rejects_too_few_rows(tmp_path: Path):
    with pytest.raises(ValueError):
        generate_sensor_data(tmp_path / "bad.csv", rows=5)
