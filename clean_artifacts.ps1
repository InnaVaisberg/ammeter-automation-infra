Write-Host 'Cleaning workspace artifacts...'
Remove-Item -Recurse -Force .pytest_cache -ErrorAction SilentlyContinue
Get-ChildItem -Recurse -Directory -Filter __pycache__ | ForEach-Object { Remove-Item $_.FullName -Recurse -Force }
Get-ChildItem -Recurse -Include *.pyc | ForEach-Object { Remove-Item $_.FullName -Force }
Get-ChildItem results -Directory -Filter run_* -ErrorAction SilentlyContinue | ForEach-Object { Remove-Item $_.FullName -Recurse -Force }
Write-Host 'Cleanup completed.'
