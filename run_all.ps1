param(
    [string]$ConfigPath = "config/framework.yaml",
    [switch]$SkipInstall,
    [switch]$SkipE2E
)

Write-Host "=== Run All (framework) ==="

# 1) Clean artifacts
if (Test-Path ".\clean_artifacts.ps1") {
    Write-Host "Running cleanup script..."
    .\clean_artifacts.ps1
} else {
    Write-Host "Cleanup script not found. Skipping cleanup."
}

# 2) Install requirements (minimal)
if (-not $SkipInstall) {
    Write-Host "Installing requirements..."
    python -m pip install -r requirements.txt
}

# 3) Compile sanity check
Write-Host "Compiling sources..."
python -m compileall src run.py tools tests

# 4) Unit tests (default gate)
Write-Host "Running unit tests..."
python -m pytest

# 5) Run the framework to produce artifacts
Write-Host "Running framework..."
python run.py --config $ConfigPath

# 6) E2E tests (requires SUT running)
if (-not $SkipE2E) {
    Write-Host "Running E2E tests (requires SUT running)..."
    python -m pytest -m e2e
} else {
    Write-Host "Skipping E2E tests."
}

Write-Host "=== Done ==="
