Write-Host "Finalizing project for submission..." -ForegroundColor Cyan

# 1. Clean previous artifacts
if (Test-Path "results") {
    Write-Host "Cleaning results directory..."
    Remove-Item -Recurse -Force results
}
New-Item -ItemType Directory -Path results | Out-Null
New-Item -ItemType File -Path results\.gitkeep | Out-Null

# 2. Verify tests
Write-Host "Running unit tests..."
pytest | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Error "Unit tests failed. Aborting."
    exit 1
}

Write-Host "Running e2e tests..."
pytest -m e2e | Out-Null
if ($LASTEXITCODE -ne 0) {
    Write-Error "E2E tests failed. Aborting."
    exit 1
}

# 3. Verify main entry points exist
$requiredFiles = @(
    "main.py",
    "run.py",
    "config\framework.yaml",
    "README.md"
)

foreach ($file in $requiredFiles) {
    if (-not (Test-Path $file)) {
        Write-Error "Missing required file: $file"
        exit 1
    }
}

# 4. Git status check
Write-Host "Checking git status..."
git status

Write-Host ""
Write-Host "Project is READY for submission." -ForegroundColor Green
Write-Host "Next steps:"
Write-Host "  git add ."
Write-Host "  git commit -m `"Final clean submission`""
Write-Host "  git push origin main"
