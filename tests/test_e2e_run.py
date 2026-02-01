import json
import pytest
import os
import re
import subprocess
import sys
from pathlib import Path


@pytest.mark.e2e
def test_run_creates_expected_artifacts():
    project_root = Path(__file__).resolve().parent.parent
    config_path = project_root / "config" / "framework.yaml"
    results_dir = project_root / "results"

    # Run the framework entry point
    proc = subprocess.run(
        [sys.executable, str(project_root / "run.py"), "--config", str(config_path)],
        cwd=str(project_root),
        capture_output=True,
        text=True,
        check=True,
    )

    m = re.search(r"Run completed:\s+(run_[0-9a-f]{8})", proc.stdout)
    assert m, f"Run id not found in output. stdout={proc.stdout!r}, stderr={proc.stderr!r}"
    run_id = m.group(1)

    run_dir = results_dir / run_id
    assert run_dir.is_dir(), f"Run directory not found: {run_dir}"

    # Required artifacts
    assert (run_dir / "metadata.json").is_file()
    assert (run_dir / "summary.json").is_file()
    assert (run_dir / "greenlee.json").is_file()
    assert (run_dir / "entes.json").is_file()
    assert (run_dir / "circutor.json").is_file()

    summary = json.loads((run_dir / "summary.json").read_text(encoding="utf-8"))
    assert summary["run_id"] == run_id
    devices = {d["device"]: d for d in summary["devices"]}
    for name in ("greenlee", "entes", "circutor"):
        assert devices[name]["status"] == "ok"
        assert devices[name]["n"] > 0

