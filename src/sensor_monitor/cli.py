from __future__ import annotations

import argparse
from pathlib import Path

from .data import generate_sensor_data
from .detector import detect_anomalies
from .report import write_html_report


def main() -> None:
    parser = argparse.ArgumentParser(description="AI-assisted sensor anomaly monitor")
    subparsers = parser.add_subparsers(dest="command", required=True)

    gen = subparsers.add_parser("generate", help="generate demo sensor data")
    gen.add_argument("--output", default="data/sample_sensor_data.csv")
    gen.add_argument("--rows", type=int, default=120)

    analyze = subparsers.add_parser("analyze", help="detect anomalies in a CSV file")
    analyze.add_argument("--input", default="data/sample_sensor_data.csv")
    analyze.add_argument("--window", type=int, default=20)
    analyze.add_argument("--threshold", type=float, default=3.0)

    report = subparsers.add_parser("report", help="generate data, detect anomalies, and write HTML report")
    report.add_argument("--data", default="data/sample_sensor_data.csv")
    report.add_argument("--output", default="docs/report.html")
    report.add_argument("--window", type=int, default=20)
    report.add_argument("--threshold", type=float, default=3.0)

    args = parser.parse_args()

    if args.command == "generate":
        path = generate_sensor_data(args.output, rows=args.rows)
        print(f"Generated demo data: {path}")

    elif args.command == "analyze":
        anomalies = detect_anomalies(args.input, window=args.window, threshold=args.threshold)
        print(f"Detected {len(anomalies)} anomalies")
        for item in anomalies:
            print(
                f"- minute={item.minute}, field={item.field}, value={item.value}, "
                f"z={item.z_score}, reason={item.reason}"
            )

    elif args.command == "report":
        data_path = generate_sensor_data(args.data)
        anomalies = detect_anomalies(data_path, window=args.window, threshold=args.threshold)
        report_path = write_html_report(anomalies, args.output)
        print(f"Generated data: {data_path}")
        print(f"Detected {len(anomalies)} anomalies")
        print(f"Wrote report: {report_path}")


if __name__ == "__main__":
    main()
