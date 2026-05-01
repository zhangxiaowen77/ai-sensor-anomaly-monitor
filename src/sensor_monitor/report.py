from __future__ import annotations

from html import escape
from pathlib import Path

from .detector import Anomaly


def write_html_report(anomalies: list[Anomaly], output_path: str | Path) -> Path:
    """Write a small self-contained HTML report for the demo video."""
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    rows = []
    for item in anomalies:
        rows.append(
            "<tr>"
            f"<td>{item.minute}</td>"
            f"<td>{escape(item.field)}</td>"
            f"<td>{item.value}</td>"
            f"<td>{item.baseline_mean}</td>"
            f"<td>{item.z_score}</td>"
            f"<td>{escape(item.reason)}</td>"
            "</tr>"
        )

    if not rows:
        rows.append("<tr><td colspan='6'>No anomalies detected.</td></tr>")

    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Sensor Anomaly Report</title>
  <style>
    body {{ font-family: Arial, sans-serif; max-width: 1000px; margin: 40px auto; line-height: 1.5; }}
    h1 {{ margin-bottom: 0; }}
    .subtitle {{ color: #555; margin-top: 4px; }}
    table {{ border-collapse: collapse; width: 100%; margin-top: 24px; }}
    th, td {{ border: 1px solid #ddd; padding: 10px; text-align: left; }}
    th {{ background: #f3f3f3; }}
    .summary {{ background: #f8f8f8; padding: 16px; border-radius: 8px; margin-top: 20px; }}
  </style>
</head>
<body>
  <h1>AI-Assisted Sensor Anomaly Report</h1>
  <p class="subtitle">A small systems engineering workflow: generate data → detect anomalies → validate with tests → report results.</p>
  <div class="summary">
    <strong>Total anomalies detected:</strong> {len(anomalies)}
  </div>
  <table>
    <thead>
      <tr>
        <th>Minute</th>
        <th>Sensor Field</th>
        <th>Value</th>
        <th>Recent Baseline</th>
        <th>Z-score</th>
        <th>Reason</th>
      </tr>
    </thead>
    <tbody>
      {''.join(rows)}
    </tbody>
  </table>
</body>
</html>
"""
    output.write_text(html, encoding="utf-8")
    return output
