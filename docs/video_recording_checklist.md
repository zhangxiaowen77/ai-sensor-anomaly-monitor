# Video Recording Checklist

Use this checklist while recording your 10-minute video.

## Before recording

- Open VS Code or terminal in the project folder.
- Make sure your virtual environment is ready.
- Make sure `pytest -q` passes.
- Make sure `docs/report.html` can open.
- Keep this command list ready.

## Commands to show

```bash
pip install -e ".[dev]"
pytest -q
python -m sensor_monitor.cli generate --output data/sample_sensor_data.csv
python -m sensor_monitor.cli analyze --input data/sample_sensor_data.csv
python -m sensor_monitor.cli report
```

## What to show on screen

1. README
2. Project folder structure
3. Core files:
   - `src/sensor_monitor/data.py`
   - `src/sensor_monitor/detector.py`
   - `tests/test_detector.py`
   - `.github/workflows/ci.yml`
4. Terminal running tests
5. Terminal running the demo
6. `docs/report.html`
7. `docs/ai_prompts.md`
8. `docs/reflection.md`

## Emergency fallback

If something breaks during recording, do not panic. Say:

> The live command is not running correctly right now, so I will show the pre-generated report and explain the expected workflow.

Then open `docs/report.html` and continue.
