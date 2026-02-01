param(
  [string]$ConfigPath = "config/framework.yaml",
  [switch]$SkipInstall,
  [switch]$SkipE2E
)

Write-Host "=== Run All (framework) ==="

Write-Host "Cleanup..."
powershell -ExecutionPolicy Bypass -File clean_artifacts.ps1

if (-not $SkipInstall) {
  Write-Host "Installing minimal requirements..."
  python -m pip install -r requirements.txt
}

Write-Host "Compile sanity..."
python -m compileall src run.py tools tests

Write-Host "Unit tests (default)..."
python -m pytest

Write-Host "Framework run..."
python run.py --config $ConfigPath

if (-not $SkipE2E) {
  Write-Host "E2E tests (requires SUT running)..."
  python -m pytest -m e2e
} else {
  Write-Host "Skipping E2E."
}

Write-Host "=== Done ==="
