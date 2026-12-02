"""Run pytest and save a machine-readable JSON report."""
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

REPORTS = Path("reports")
REPORTS.mkdir(exist_ok=True)
json_path = REPORTS / "latest_report.json"
started = datetime.now(timezone.utc)

command = [
    sys.executable, "-m", "pytest", "tests",
    "--json-report", f"--json-report-file={json_path}",
    "--html=reports/report.html", "--self-contained-html"
]
# pytest-json-report is optional; fall back to a standard pytest run if absent.
try:
    import pytest_jsonreport  # noqa: F401
except ImportError:
    print("Install pytest-json-report and pytest-html for JSON and HTML reports.")
    command = [sys.executable, "-m", "pytest", "tests", "-v"]

result = subprocess.run(command, check=False)
finished = datetime.now(timezone.utc)

if json_path.exists():
    data = json.loads(json_path.read_text(encoding="utf-8"))
    summary = data.get("summary", {})
    report = {
        "started_at": started.isoformat(),
        "finished_at": finished.isoformat(),
        "duration_seconds": round((finished - started).total_seconds(), 2),
        "total": summary.get("total", 0),
        "passed": summary.get("passed", 0),
        "failed": summary.get("failed", 0),
        "skipped": summary.get("skipped", 0),
        "exit_code": result.returncode,
        "tests": [
            {"nodeid": t.get("nodeid"), "outcome": t.get("outcome"),
             "duration": t.get("duration", 0),
             "message": (t.get("call", {}).get("crash", {}).get("message")
                         if t.get("call") else None)}
            for t in data.get("tests", [])
        ]
    }
    (REPORTS / "summary.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
else:
    report = {
        "started_at": started.isoformat(), "finished_at": finished.isoformat(),
        "duration_seconds": round((finished - started).total_seconds(), 2),
        "total": 0, "passed": 0, "failed": 0, "skipped": 0,
        "exit_code": result.returncode, "tests": [],
        "note": "Install pytest-json-report to generate dashboard data."
    }
    (REPORTS / "summary.json").write_text(json.dumps(report, indent=2), encoding="utf-8")

sys.exit(result.returncode)
