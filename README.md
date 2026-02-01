# Ammeter Emulators - Automation Infrastructure POC

## Overview
This repository contains ammeter emulators (TCP services) and an automation infrastructure around them.
The emulators are treated as the System Under Test (SUT) and are tested strictly as black-box measurement sources.

The framework is configuration-driven (YAML), performs controlled sampling, calculates statistics, and writes traceable run artifacts.

## Key decisions
- Black-box testing: validate connectivity, sampling behavior, and statistical consistency rather than exact numeric values.
- Separation of concerns: communication / adapter / sampling / analysis / persistence / orchestration.
- Configuration-driven execution: no hardcoded numeric parameters in tests or orchestration code.
- Run artifacts: each execution produces results under a unique run id folder.

## Protocol note
The provided emulators validate requests using an exact byte-level command match (data == get_current_command).
Commands therefore must match exactly (no extra newlines). Commands are externalized to YAML.

## Project layout (relevant)
- Ammeters/                  SUT (TCP emulators)
- main.py                    starts SUT emulators
- config/framework.yaml      single source of truth (devices, commands, sampling, timeouts, retries)
- src/framework/             automation framework implementation
- tests/                     framework tests (unit + e2e)
- run.py                     framework entry point (produces results/<run_id>/...)

## Setup
Install minimal dependencies:
python -m pip install -r requirements.txt

Optional reporting tools:
python -m pip install -r requirements-reporting.txt

## Run scenarios

### 1) Start the SUT (Terminal 1)
python main.py

Keep this terminal open.

### 2) Run the framework (Terminal 2)
python run.py --config config/framework.yaml

Output:
Run completed: run_xxxxxxxx

### 3) Where to see results
A run creates:
results/<run_id>/
  metadata.json
  summary.json
  greenlee.json
  entes.json
  circutor.json

Pretty-print summary (replace run id):
python -c "import json; print(json.dumps(json.load(open(r'results\\run_XXXXXXXX\\summary.json','r',encoding='utf-8')), indent=2))"

## Tests
Default (unit only):
python -m pytest

E2E (requires SUT running):
python -m pytest -m e2e

## Reports (optional)
JUnit (CI-friendly):
python -m pytest --junitxml=results/junit.xml

HTML (optional):
python -m pip install -r requirements-reporting.txt
python -m pytest --html=results/report.html --self-contained-html

## Cleanup
PowerShell script execution may be disabled by default on Windows.
Run cleanup with:
powershell -ExecutionPolicy Bypass -File clean_artifacts.ps1

## Debugging checklist
- Ensure SUT is running and ports 5001-5003 are LISTENING:
  netstat -ano | findstr "LISTENING" | findstr ":5001"
- Empty response:
  Verify device command matches exactly what the SUT expects (Ammeters/*_Ammeter.py get_current_command)
  and update config/framework.yaml accordingly.
