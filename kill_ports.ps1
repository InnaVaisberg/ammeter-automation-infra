Write-Host 'Freeing ports 5001-5003 (if occupied)...'

$ports = 5001..5003
$pids = New-Object System.Collections.Generic.HashSet[int]

foreach ($p in $ports) {
  $line = netstat -ano | findstr 'LISTENING' | findstr ":$p"
  if ($line) {
    $procId = [int](($line -split '\s+')[-1])
    [void]$pids.Add($procId)
  }
}

if ($pids.Count -eq 0) {
  Write-Host 'No LISTENING processes found on ports 5001-5003.'
  exit 0
}

foreach ($id in $pids) {
  Write-Host "Killing PID $id ..."
  taskkill /PID $id /F | Out-Null
}

Write-Host 'Done.'
