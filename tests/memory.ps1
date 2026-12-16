# Offline launcher checks. Never contact Ollama or allocate the simulated memory.
$ErrorActionPreference='Stop'
$lab = Join-Path $PSScriptRoot '../lab.ps1'
$memorySample = [pscustomobject]@{AvailableBytes=6GB; CommitLimit=64GB; CommittedBytes=56GB}
$tracker = @{calls=0}
function Get-CimInstance($ClassName) {
    if ($ClassName -ne 'Win32_PerfRawData_PerfOS_Memory') { throw "Unexpected query $ClassName" }
    $memorySample
}
function Invoke-RestMethod($Body) {
    $tracker.calls++
    $payload = [Text.Encoding]::UTF8.GetString($Body) | ConvertFrom-Json
    if ($null -eq $payload.keep_alive -or $payload.keep_alive -ne 0) { throw 'Expected model unload' }
    [pscustomobject]@{done=$true;response='16';eval_count=1;done_reason='stop'}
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
if (!$state.WorkerReady -or $state.ModelReady) { throw 'Worker threshold failed' }
$memorySample.AvailableBytes = 32GB
$memorySample.CommittedBytes = 56GB + 1
Assert-Deferred { & $lab Run oeis-a211384 }
Assert-Deferred { & $lab Verify demo }
Assert-Deferred { & $lab Ask -Prompt test }
$memorySample.CommittedBytes = 40GB
$memorySample.AvailableBytes = 6GB - 1
Assert-Deferred { & $lab Run oeis-a211384 }
$memorySample.AvailableBytes = 22GB - 1
Assert-Deferred { & $lab Benchmark }
$memorySample.AvailableBytes = 22GB
$memorySample.CommittedBytes = 40GB + 1
Assert-Deferred { & $lab Ask -Prompt test }
if ($tracker.calls) { throw 'Model contacted while memory was low' }
$memorySample.CommittedBytes = 40GB
$result = & $lab Ask -Prompt test
if ($tracker.calls -ne 1 -or $result.answer -ne '16') { throw 'Model threshold failed' }
if ((@(& $lab Solve -Coefficients '0' -Modulus 3) -join ',') -ne '0,1,2') { throw 'Streaming roots failed' }
if ((& $lab Solve -Coefficients '1,0,1' -Modulus 3) -ne 'No solutions') { throw 'No roots failed' }
'Launcher memory tests passed.'
