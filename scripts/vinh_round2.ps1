param(
    [ValidateSet('open', 'check', 'export', 'reviewL4')]
    [string]$Action = 'open'
)

$ErrorActionPreference = 'Stop'
$projectRoot = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $projectRoot
$pythonPath = Join-Path $projectRoot '.venv/Scripts/python.exe'
$env:PYTHONUTF8 = '1'
$localReview = Join-Path $projectRoot 'local/vinh-round2-setup'
$mappingPath = Join-Path $projectRoot 'ket-qua/L1_r2_id_map.csv'
if (-not (Test-Path -LiteralPath $pythonPath)) { throw 'Missing project Python environment.' }

switch ($Action) {
    'open' {
        Start-Process 'http://localhost:8080/tasks/42/jobs/42'
    }
    'reviewL4' {
        & $pythonPath ket-qua/checks.py ket-qua/snapshots/r2_L4_T.csv --data-vf data/Data-VF --out "$localReview/L4-start-flags.csv"
        if ($LASTEXITCODE -ne 0) { throw 'L4 checks failed.' }
        $guidePath = Join-Path $localReview 'START-HERE.html'
        if (-not (Test-Path -LiteralPath $guidePath)) { throw 'Local visual guide is missing.' }
        Start-Process $guidePath
    }
    { $_ -in 'check', 'export' } {
        if (-not (Test-Path -LiteralPath $mappingPath)) { throw 'Missing L1 round-two ID map.' }
        New-Item -ItemType Directory -Path $localReview -Force | Out-Null
        if ($Action -eq 'export') {
            $snapshotPath = Join-Path $projectRoot 'ket-qua/snapshots/r2_L1_T.csv'
            $flagsPath = Join-Path $projectRoot 'ket-qua/L1_r2_T_flags.csv'
        } else {
            $runStamp = Get-Date -Format 'yyyyMMdd_HHmmss_fff'
            $snapshotPath = Join-Path $localReview "L1-check-$runStamp.csv"
            $flagsPath = Join-Path $localReview "L1-check-$runStamp-flags.csv"
        }
        if (Test-Path -LiteralPath $snapshotPath) { throw "Snapshot exists: $snapshotPath. Preserve it before exporting another revision." }
        & $pythonPath scripts/export_snapshot.py --host http://localhost:8080 --user tienvinh --task 42 --id-map $mappingPath --out $snapshotPath
        if ($LASTEXITCODE -ne 0) { throw 'Export failed. No final snapshot should be handed off.' }
        & $pythonPath ket-qua/checks.py $snapshotPath --data-vf data/Data-VF --out $flagsPath
        if ($LASTEXITCODE -ne 0) { throw 'Checks failed; inspect the snapshot before handoff.' }
        Write-Host "Snapshot: $snapshotPath"
        Write-Host "Flags: $flagsPath"
        Write-Host 'Review flags using camera/LiDAR. Flags are not automatic label corrections.'
        if ($Action -eq 'export') { Write-Host 'After review: hand L1 to NAM (K1), then DUNG (K2). Nothing was pushed automatically.' }
    }
}
