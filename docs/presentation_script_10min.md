# 10-Minute Video Script

## 0:00–1:00 Hook + problem

Hi everyone, my final project is called **AI-Assisted Sensor Anomaly Monitor**.

The problem I am solving is simple: in many engineering systems, we collect sensor data, but we still need a quick way to notice when something looks abnormal. For example, if temperature, vibration, or pressure suddenly changes, an engineer should know about it quickly.

My project creates a small workflow: generate sensor data, detect anomalies, run tests, and produce a readable HTML report.

## 1:00–2:30 Approach

The project is organized as a Python package.

The main files are:

- `data.py`, which generates repeatable sample sensor data.
- `detector.py`, which detects anomalies.
- `report.py`, which creates an HTML report.
- `cli.py`, which lets me run the workflow from the terminal.
- `tests/`, which contains pytest tests.
- `.github/workflows/ci.yml`, which runs the tests automatically in GitHub Actions.

For anomaly detection, I used a rolling z-score method. Instead of using a black-box model, this method compares the current reading with recent previous readings. If the reading is much higher or lower than the recent baseline, it is flagged as an anomaly.

I chose this method because it is easy to explain and easy to test.

## 2:30–5:30 Live demo

Now I will show the project running.

First, I install the project:

```bash
pip install -e ".[dev]"
```

Then I run the tests:

```bash
pytest -q
```

The tests pass, which shows the core functions work.

Next, I generate sample sensor data:

```bash
python -m sensor_monitor.cli generate --output data/sample_sensor_data.csv
```

Now I analyze the data:

```bash
python -m sensor_monitor.cli analyze --input data/sample_sensor_data.csv
```

The program prints the detected anomalies, including the minute, the sensor field, the value, the z-score, and the reason.

Finally, I generate the full report:

```bash
python -m sensor_monitor.cli report
```

This creates `docs/report.html`. When I open it, I can see a clean table of detected anomalies. This is the final output a reviewer or engineer could quickly understand.

## 5:30–7:00 AI collaboration

AI helped me in four main ways.

First, I used AI to brainstorm a project idea that was small enough to finish but still related to systems engineering.

Second, AI helped me compare possible algorithms. It suggested that a simple rolling z-score method would be more transparent than a machine learning model.

Third, AI helped draft the first version of the code structure and tests.

Fourth, AI helped me write the README and presentation structure.

But I did not accept everything blindly. For example, I rejected heavier machine learning suggestions because they would make the project harder to run, harder to test, and harder to explain in a short demo.

## 7:00–8:30 What surprised me

What surprised me is that the simple parts of a project are often the most important for grading and review.

The algorithm itself is not very long. But making the project easy to run requires a README, tests, clear commands, and a CI pipeline.

Another thing I noticed is that AI can write code quickly, but it does not automatically know the real goal of the project. I still had to decide what level of complexity made sense and whether I could defend the code.

## 8:30–10:00 Takeaways

My main takeaway is that AI is useful as a coding partner, but not as the final decision-maker.

For this project, AI helped me move faster, but I still had to make engineering choices: choosing the algorithm, checking edge cases, writing tests, and explaining the tradeoffs.

If I continued this project, I would add real sensor data, charts, and configurable thresholds. I would also test it on more failure cases to reduce false alarms.

Thank you.
