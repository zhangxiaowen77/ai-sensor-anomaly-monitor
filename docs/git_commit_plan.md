# Suggested Conventional Commit Plan

If you upload this to GitHub, you can make your commit history look clean.

```bash
git init
git add pyproject.toml README.md
git commit -m "docs(readme): add project overview and setup steps"

git add src/sensor_monitor/data.py src/sensor_monitor/detector.py src/sensor_monitor/report.py src/sensor_monitor/cli.py src/sensor_monitor/__init__.py
git commit -m "feat(sensor): add anomaly detection workflow"

git add tests
git commit -m "test(sensor): cover data generation and anomaly detection"

git add .github/workflows/ci.yml
git commit -m "ci: add pytest workflow"

git add docs
git commit -m "docs(project): add AI log reflection and video script"
```
