# Run from the project root in a separate PowerShell process.
# The parent terminal remains attached. This does not claim or submit anything.
param(
    [ValidateRange(500,1000)][int]$Blocks=1000,
    [Parameter(Mandatory=$true)][string]$UntilUtc,
    [ValidateSet('Scan','Confirm')][string]$Stage='Scan'
)
$ErrorActionPreference='Stop'
$root=(Get-Location).Path
$folder='campaigns/oeis-a211384-divisibility-sequences'
if ((Resolve-Path $folder).Path -ne $PSScriptRoot) { throw 'Run from the project root' }
$start=[datetimeoffset]::Parse('2026-12-15T19:38:06Z')
$deadline=[datetimeoffset]::Parse('2026-12-16T07:38:06Z')
$until=[datetimeoffset]::Parse($UntilUtc)
if ($until -gt $deadline.AddMinutes(-5) -or $until -le [datetimeoffset]::UtcNow.AddMinutes(1)) {
    throw 'Check the operation cutoff and the original session deadline.'
}
if ([Environment]::ProcessorCount -lt 12) {throw 'Recheck the CPU allowance.'}
(Get-Process -Id $PID).ProcessorAffinity=3
$env:OPENBLAS_NUM_THREADS='1'
$env:MKL_NUM_THREADS='1'
$env:OMP_NUM_THREADS='1'
$env:A211384_BLOCKS="$Blocks"
$env:A211384_KEEP='500'
$env:A211384_UNTIL=$UntilUtc
$cache=Join-Path $root '.local/a211384-run'
$stamp=[datetime]::UtcNow.ToString('yyyyMMdd-HHmmss')
$dest=Join-Path $cache "$Stage-$Blocks-$stamp.txt"
$latest=[datetimeoffset]::UtcNow
$script:clockAt=$latest
$script:cpuAt=0
$script:workerId=0
$stageFile=if ($Stage -eq 'Scan') {'blocks'} else {'checked'}
$halt=if ($Stage -eq 'Scan') {'pause'} else {'hold-check'}
$script:logAt=$latest
$script:first=$true
$script:samples=@()
function Write-ResearchCheckpoint([string]$record) {
    Add-Content -Encoding UTF8 -LiteralPath "$folder/log.md" -Value $record
}
function Receive-ResearchLine([string]$line) {
    $now=[datetimeoffset]::UtcNow
    Add-Content -Encoding ASCII -LiteralPath $dest -Value $line
    if ($line -match 'exceptional|Error|Paused|already at|cache bound') { Write-Output $line }
    if (!$script:first -and ($now-$script:clockAt).TotalSeconds -lt 58) { return }
    $script:first=$false
    $phys=[math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1MB,1)
    $jobs=Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object {
        $_.CommandLine -match 'oeis-a211384-divisibility-sequences[\\/](check|confirm)\.py'
    }
    $procs=@($jobs | ForEach-Object { Get-Process -Id $_.ProcessId -ErrorAction SilentlyContinue })
    $main=$procs | Sort-Object CPU -Descending | Select-Object -First 1
    if ($null -ne $main) {
        if ($script:workerId -eq $main.Id -and ($now-$script:clockAt).TotalSeconds -gt 1) {
            $pc=100*($main.CPU-$script:cpuAt)/($now-$script:clockAt).TotalSeconds/[Environment]::ProcessorCount
            $script:samples += [math]::Round($pc,2)
        }
        $script:cpuAt=$main.CPU
        $script:workerId=$main.Id
        if ($main.ProcessorAffinity.ToInt64() -ne 3 -or $phys -lt 6) {
            New-Item -ItemType File -Path "$cache/table/$halt" -Force | Out-Null
            Write-Output "Resource pause requested. Free GiB $phys, affinity $($main.ProcessorAffinity)"
        }
    }
    $script:clockAt=$now
    if (($now-$script:logAt).TotalSeconds -lt 585) {return}
    $awake=.\lab.cmd AwakeStatus oeis-a211384
    if ($awake -notmatch '^Active' -and $now -lt $deadline.AddMinutes(-2)) {
        $awake=.\lab.cmd Awake oeis-a211384 -UntilUtc 2026-12-16T07:38:06Z
    }
    $lease=Get-Content "$cache/lease.log" -Tail 1
    $row=Get-Content "$cache/table/$stageFile.jsonl" -Tail 1 | ConvertFrom-Json
    $peak=($script:samples | Measure-Object -Maximum).Maximum
    $userTime=[math]::Floor(($now-$start).TotalMinutes)
    $left=[math]::Floor(($deadline-$now).TotalMinutes)
    $ts=$now.ToString('yyyy-MM-dd HH:mm:ss')
    $record="$ts UTC automated $Stage checkpoint, $userTime min elapsed, $left min left. Completed through $($row.end), latest block jumps [$($row.jumps -join ',')], power hits $($row.prime_powers.Count), square hits $($row.square_hits.Count). Worker $script:workerId, affinity mask 3, peak sampled worker CPU $peak percent of machine, free $phys GiB. $awake. Lease log last line $lease. Resume with extend.ps1 -Stage $Stage -Blocks $Blocks -UntilUtc $UntilUtc from the project root if interrupted before cutoff. This is progress only."
    Write-ResearchCheckpoint ("`n"+$record)
    Write-Output $record
    $script:logAt=$now
    $script:samples=@()
}
Write-Output "$Stage through $Blocks blocks until $UntilUtc. Transcript $dest"
if ($Stage -eq 'Scan') {
    .\lab.cmd Run oeis-a211384 | ForEach-Object { Receive-ResearchLine $_ }
} else {
    .\.local\venv\Scripts\python.exe "$folder/confirm.py" $Blocks $UntilUtc | ForEach-Object { Receive-ResearchLine $_ }
}
$exitStatus=$LASTEXITCODE
$final=Get-Content "$cache/table/$stageFile.jsonl" -Tail 1 | ConvertFrom-Json
Write-Output "End $Stage status $exitStatus durable index $($final.end) at $([datetime]::UtcNow.ToString('s'))Z"
if ($exitStatus -ne 0 -or $final.end -ne 100000*$Blocks) {exit 1}
