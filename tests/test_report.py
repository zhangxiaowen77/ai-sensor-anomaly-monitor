from pathlib import Path

from sensor_monitor.data import generate_sensor_data
from sensor_monitor.detector import detect_anomalies
from sensor_monitor.report import write_html_report


def test_write_html_report(tmp_path: Path):
    csv_path = generate_sensor_data(tmp_path / "sample.csv", rows=120)
    anomalies = detect_anomalies(csv_path)
    report_path = write_html_report(anomalies, tmp_path / "report.html")

    html = report_path.read_text(encoding="utf-8")
    assert "AI-Assisted Sensor Anomaly Report" in html
    assert "Total anomalies detected" in html
