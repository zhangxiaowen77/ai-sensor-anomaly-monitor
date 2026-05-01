# AI-Assisted Sensor Anomaly Monitor

![CI](https://github.com/YOUR_USERNAME/ai-sensor-anomaly-monitor/actions/workflows/ci.yml/badge.svg)

This is a small AI-assisted coding project for a systems engineering workflow.  
The project simulates sensor readings, detects unusual behavior with a transparent rolling z-score algorithm, and creates a simple HTML report.

## Why this project matters

Engineering teams often need a quick way to check whether equipment or sensor data looks normal.  
This project is a small example of that workflow:

1. Generate or collect sensor data.
2. Run an anomaly detector.
3. Validate the code with tests.
4. Produce a report that a reviewer can understand.

## Project structure

```text
ai-sensor-anomaly-monitor/
├── src/sensor_monitor/
│   ├── data.py        # generates repeatable demo sensor data
│   ├── detector.py    # rolling z-score anomaly detection
│   ├── report.py      # writes HTML report
│   └── cli.py         # command-line interface
├── tests/             # pytest unit tests
├── docs/              # generated report and project notes
├── .github/workflows/ # CI pipeline
└── README.md
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate   # Mac/Linux
# .venv\Scripts\activate  # Windows PowerShell

python -m pip install --upgrade pip
pip install -e ".[dev]"
```

## Run the project

Generate sample data:

```bash
python -m sensor_monitor.cli generate --output data/sample_sensor_data.csv
```

Analyze the data:

```bash
python -m sensor_monitor.cli analyze --input data/sample_sensor_data.csv
```

Generate the full HTML report:

```bash
python -m sensor_monitor.cli report
```

Then open:

```text
docs/report.html
```

## Run tests

```bash
pytest -q
```

Expected result:

```text
6 passed
```

## AI collaboration summary

AI was used as a coding assistant for:

- Drafting the initial Python project structure.
- Suggesting a simple anomaly detection approach.
- Writing a first version of the README and test cases.
- Reviewing the code for missing edge cases.

I did not blindly accept the AI output. I kept the algorithm simple because the final project needs to be explainable. I rejected more complex machine learning suggestions because they would make the demo harder to validate and would not add much value for this small dataset.

## What I would improve next

- Add real sensor data instead of generated data.
- Add charts to the HTML report.
- Add configurable sensor thresholds.
- Package the report as a small web dashboard.
