param(
    [ValidateSet('open', 'check', 'export', 'reviewL4', 'openL4', 'checkL4', 'exportL4', 'openL5', 'checkL5', 'exportL5')]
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
    'openL4' {
        $record = Get-Content -LiteralPath 'ket-qua/VINH-L4-K1-setup.json' -Raw -Encoding UTF8 | ConvertFrom-Json
        if (-not $record.verified) { throw 'L4 task setup is not verified.' }
        Start-Process $record.url
    }
    'openL5' {
        $record = Get-Content -LiteralPath 'ket-qua/VINH-L5-K2-setup.json' -Raw -Encoding UTF8 | ConvertFrom-Json
        if (-not $record.verified) { throw 'L5 task setup is not verified.' }
        Start-Process $record.url
    }
    'reviewL4' {
        & $pythonPath ket-qua/checks.py ket-qua/snapshots/r2_L4_T.csv --data-vf data/Data-VF --out "$localReview/L4-start-flags.csv"
        if ($LASTEXITCODE -ne 0) { throw 'L4 checks failed.' }
        $guidePath = Join-Path $localReview 'START-HERE.html'
        if (-not (Test-Path -LiteralPath $guidePath)) { throw 'Local visual guide is missing.' }
        Start-Process $guidePath
    }
    { $_ -in 'check', 'export', 'checkL4', 'exportL4', 'checkL5', 'exportL5' } {
        $isL4 = $Action -in 'checkL4', 'exportL4'
        $isL5 = $Action -in 'checkL5', 'exportL5'
        $isFinal = $Action -in 'export', 'exportL4', 'exportL5'
        $part = 'L1'
        $stage = 'T'
        $taskNumber = 42
        if ($isL4) {
            $record = Get-Content -LiteralPath 'ket-qua/VINH-L4-K1-setup.json' -Raw -Encoding UTF8 | ConvertFrom-Json
            if (-not $record.verified) { throw 'L4 task setup is not verified.' }
            $part = 'L4'
            $stage = 'K1'
            $taskNumber = $record.task_id
            $localReview = Join-Path $projectRoot 'local/vinh-L4-r2-K1'
            $mappingPath = Join-Path $projectRoot 'ket-qua/L4_r2_K1_id_map.csv'
        }
        elseif ($isL5) {
            $record = Get-Content -LiteralPath 'ket-qua/VINH-L5-K2-setup.json' -Raw -Encoding UTF8 | ConvertFrom-Json
            if (-not $record.verified) { throw 'L5 task setup is not verified.' }
            $part = 'L5'
            $stage = 'K2'
            $taskNumber = $record.task_id
            $localReview = Join-Path $projectRoot 'local/vinh-L5-r2-K2'
            $mappingPath = Join-Path $projectRoot 'ket-qua/L5_r2_K2_id_map.csv'
        }
        if (-not (Test-Path -LiteralPath $mappingPath)) { throw 'Missing round-two source ID map.' }
        New-Item -ItemType Directory -Path $localReview -Force | Out-Null
        if ($isFinal) {
            $snapshotPath = Join-Path $projectRoot "ket-qua/snapshots/r2_${part}_${stage}.csv"
            $flagsPath = Join-Path $projectRoot "ket-qua/${part}_r2_${stage}_flags.csv"
        } else {
            $runStamp = Get-Date -Format 'yyyyMMdd_HHmmss_fff'
            $snapshotPath = Join-Path $localReview "${part}-check-$runStamp.csv"
            $flagsPath = Join-Path $localReview "${part}-check-$runStamp-flags.csv"
        }
        if (Test-Path -LiteralPath $snapshotPath) { throw "Snapshot exists: $snapshotPath. Preserve it before exporting another revision." }
        & $pythonPath scripts/export_snapshot.py --host http://localhost:8080 --user tienvinh --task $taskNumber --id-map $mappingPath --out $snapshotPath
        if ($LASTEXITCODE -ne 0) { throw 'Export failed. No final snapshot should be handed off.' }
        & $pythonPath ket-qua/checks.py $snapshotPath --data-vf data/Data-VF --out $flagsPath
        if ($LASTEXITCODE -ne 0) { throw 'Checks failed; inspect the snapshot before handoff.' }
        Write-Host "Snapshot: $snapshotPath"
        Write-Host "Flags: $flagsPath"
        Write-Host 'Review flags using camera/LiDAR. Flags are not automatic label corrections.'
        if ($isFinal -and $isL5) { Write-Host 'After review: reconcile K2 edits and audit, then lock the full team K2 set before QC5. Nothing was pushed automatically.' }
        elseif ($isFinal -and $isL4) { Write-Host 'After review: reconcile edits and audit, then hand L4 K1 to MANH (K2). Nothing was pushed automatically.' }
        elseif ($isFinal) { Write-Host 'After review: hand L1 to NAM (K1), then DUNG (K2). Nothing was pushed automatically.' }
    }
}
