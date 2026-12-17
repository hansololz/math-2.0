# Offline launcher checks. Use simulated memory counters and inspect only this test process.
$ErrorActionPreference='Stop'
$lab = Join-Path $PSScriptRoot '../lab.ps1'
$memorySample = [pscustomobject]@{AvailableBytes=6GB; CommitLimit=64GB; CommittedBytes=56GB}
$parent = (Get-Process -Id $PID).ProcessorAffinity.ToInt64()
$tracker = @{mask=0;threads=''}
$originalThreads = $env:OMP_NUM_THREADS
function Get-CimInstance($ClassName) {
    if ($ClassName -ne 'Win32_PerfRawData_PerfOS_Memory') { throw "Unexpected query $ClassName" }
    $tracker.mask = (Get-Process -Id $PID).ProcessorAffinity.ToInt64()
    $tracker.threads = $env:OMP_NUM_THREADS
    $memorySample
}
function Assert-Deferred([scriptblock]$Command) {
    try { & $Command }
    catch {
        if ($_.Exception.Message -like 'Deferred *') { return }
        throw
    }
    throw 'Expected a memory check to defer the command.'
}

$state = & $lab Memory
if (!$state.WorkerReady) { throw 'Worker threshold failed' }
$memorySample.AvailableBytes = 32GB
$memorySample.CommittedBytes = 56GB + 1
Assert-Deferred { & $lab Run oeis-a211384 }
Assert-Deferred { & $lab Verify demo }
Assert-Deferred { & $lab Notebook }
$memorySample.CommittedBytes = 40GB
$memorySample.AvailableBytes = 6GB - 1
Assert-Deferred { & $lab Run oeis-a211384 }
$pool = (1L -shl [math]::Max(1,[int][math]::Floor([Environment]::ProcessorCount * 0.3))) - 1
if ($tracker.mask -ne ($parent -band $pool) -or $tracker.threads -ne '1') { throw 'Worker CPU limits failed' }
if ((Get-Process -Id $PID).ProcessorAffinity.ToInt64() -ne $parent -or $env:OMP_NUM_THREADS -ne $originalThreads) {
    throw 'Launcher changed parent limits on failure'
}
$memorySample.AvailableBytes = 10GB
$memorySample.CommittedBytes = 52GB
if (!(& $lab Memory -PlannedGiB 4).WorkerReady) { throw 'Planned memory threshold failed' }
$memorySample.CommittedBytes++
Assert-Deferred { & $lab Verify demo -PlannedGiB 4 }
$memorySample.CommittedBytes--
$memorySample.AvailableBytes--
Assert-Deferred { & $lab Run oeis-a211384 -PlannedGiB 4 }
if ((@(& $lab Solve -Coefficients '0' -Modulus 3) -join ',') -ne '0,1,2') { throw 'Streaming roots failed' }
if ((& $lab Solve -Coefficients '1,0,1' -Modulus 3) -ne 'No solutions') { throw 'No roots failed' }
'Launcher memory tests passed.'
