# Ammeter Emulators - Automation Infrastructure POC

## Overview
This repository contains ammeter emulators (TCP services) and an automation infrastructure around them.
The emulators are treated as the System Under Test (SUT) and are tested as black-box measurement sources.

The automation framework is configuration-driven (YAML), performs controlled sampling, calculates statistics, and writes traceable run artifacts.

## Key decisions
- Black-box validation: connectivity, sampling behavior, and statistical consistency (not exact values).
- Separation of concerns: communication / adapter / sampling / analysis / persistence / orchestration.
- Configuration-driven execution: devices, commands, sampling, timeouts, retries are externalized to YAML.
- Run artifacts: each execution produces results under a unique run id folder.

## Protocol note
The provided emulators validate requests using an exact byte-level command match (data == get_current_command).
Commands must match exactly (no extra newlines). Commands are defined in config/framework.yaml.

## Quick start

### Terminal 1 - start the SUT
If ports are already in use:
powershell -ExecutionPolicy Bypass -File kill_ports.ps1

Start emulators:
python main.py

Keep this terminal running.

### Terminal 2 - run the framework
Install deps:
python -m pip install -r requirements.txt

Run:
python run.py --config config/framework.yaml

Output example:
Run completed: run_xxxxxxxx

## Results
Each run creates:
results/<run_id>/
  metadata.json
  summary.json
  greenlee.json
  entes.json
  circutor.json

Pretty-print summary:
python -c "import json; print(json.dumps(json.load(open(r'results\\run_XXXXXXXX\\summary.json','r',encoding='utf-8')), indent=2))"

## Tests
Default (unit only):
python -m pytest

E2E (requires SUT running):
python -m pytest -m e2e

## Reports (optional)
JUnit (CI-friendly):
python -m pytest --junitxml=results/junit.xml

HTML:
python -m pip install -r requirements-reporting.txt
python -m pytest --html=results/report.html --self-contained-html

## Cleanup
PowerShell execution may be disabled by default. Run cleanup with:
powershell -ExecutionPolicy Bypass -File clean_artifacts.ps1

## Troubleshooting
- WinError 10048 (Address already in use):
  Free ports 5001-5003:
  powershell -ExecutionPolicy Bypass -File kill_ports.ps1

- Empty response:
  Verify config/framework.yaml commands match Ammeters/*_Ammeter.py get_current_command exactly.
