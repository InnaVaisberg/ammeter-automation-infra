Write-Host 'Cleaning workspace artifacts...'

Remove-Item -Recurse -Force .pytest_cache -ErrorAction SilentlyContinue

Get-ChildItem -Recurse -Directory -Filter __pycache__ -ErrorAction SilentlyContinue | ForEach-Object {
  Remove-Item $_.FullName -Recurse -Force -ErrorAction SilentlyContinue
}

Get-ChildItem -Recurse -Include *.pyc -ErrorAction SilentlyContinue | ForEach-Object {
  Remove-Item $_.FullName -Force -ErrorAction SilentlyContinue
}

# remove generated runs (keep .gitkeep)
if (Test-Path results) {
  Get-ChildItem results -Directory -Filter run_* -ErrorAction SilentlyContinue | ForEach-Object {
    Remove-Item $_.FullName -Recurse -Force -ErrorAction SilentlyContinue
  }
}

Write-Host 'Cleanup completed.'
