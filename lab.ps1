param(
    [Parameter(Mandatory,Position=0)]
    [ValidateSet('New','List','Run','Verify','Notebook','GPU','Solve','Memory','Awake','AwakeStatus','StopAwake')]$Action,
    [Parameter(Position=1)][ValidatePattern('^[a-z0-9][a-z0-9-]{0,63}$')][string]$Id='demo',
    [string]$Source,[string]$Coefficients,[int]$Modulus,
    [ValidateRange(0,1048576)][double]$PlannedGiB=0,
    [string]$UntilUtc,
    [string]$Title
)
$ErrorActionPreference='Stop'
$originalAffinity=$null
$originalThreads=@{}
Push-Location $PSScriptRoot
try {
function Get-CampaignFolder([string]$Key) {
    if (Test-Path -LiteralPath "campaigns/$Key" -PathType Container) { return $Key }
    # Only a complete public ID may stand in for a titled OEIS or MSE folder.
    if ($Key -match '^(oeis|mse)(-|$)' -and $Key -notmatch '^(oeis-a|mse-)\d+$') { return }
    $folders = @(Get-ChildItem -LiteralPath campaigns -Directory -Filter "$Key-*" |
        Select-Object -ExpandProperty Name)
    if ($folders.Count -gt 1) { throw "Ambiguous campaign '$Key'. Use a full folder name from lab.cmd List." }
    if ($folders.Count -eq 1) { return $folders[0] }
}

if ($Action -in 'Run','Verify','Awake','AwakeStatus','StopAwake') {
    $folder = Get-CampaignFolder $Id
    if (!$folder) { throw "Unknown campaign '$Id'. Run lab.cmd List." }
    $dir = "campaigns/$folder"
}
function Get-LabMemory {
    $mem = Get-CimInstance -ClassName Win32_PerfRawData_PerfOS_Memory
    if ($null -eq $mem.AvailableBytes -or $null -eq $mem.CommittedBytes -or $mem.CommitLimit -le 0) {
        throw 'Windows memory counters unavailable. Deferred the operation.'
    }
    $ram = [long]$mem.AvailableBytes
    $commit = [long]$mem.CommitLimit - [long]$mem.CommittedBytes
    $extra = [math]::Ceiling($PlannedGiB * 1GB)
    [pscustomobject]@{
        AvailableRamGiB = [math]::Round($ram / 1GB, 2)
        CommitHeadroomGiB = [math]::Round($commit / 1GB, 2)
        WorkerReady = ($ram -ge (6GB + $extra) -and $commit -ge (8GB + $extra))
    }
}
function Assert-LabMemory {
    $state = Get-LabMemory
    if (!$state.WorkerReady) {
        $need = "$($PlannedGiB + 6) GiB RAM and $($PlannedGiB + 8) GiB commit"
        throw "Deferred $Action. Available RAM $($state.AvailableRamGiB) GiB, commit headroom $($state.CommitHeadroomGiB) GiB. Need $need free. Retry after other jobs finish."
    }
}
function Get-LabGpu {
    $tool = Get-Command nvidia-smi.exe -CommandType Application -ErrorAction SilentlyContinue
    if (!$tool) { Write-Warning 'NVIDIA monitor unavailable. Use CPU unless GPU capacity can be checked independently.'; return }
    $data = & $tool.Source --query-gpu=index,name,memory.free,utilization.gpu --format=csv,noheader,nounits
    if ($LASTEXITCODE -ne 0 -or !$data) { Write-Warning 'No NVIDIA GPU readings. Use CPU.'; return }
    foreach ($gpu in ($data | ConvertFrom-Csv -Header Index,Name,Free,Load)) {
        $free = 0
        if (![int]::TryParse($gpu.Free,[ref]$free)) { Write-Warning 'GPU memory unavailable. Skip this device.'; continue }
        [pscustomobject]@{
            Index = $gpu.Index
            Device = $gpu.Name.Trim()
            FreeGiB = [math]::Round($free / 1024,2)
            LoadPercent = $gpu.Load.Trim()
            MemoryReady = ($free -ge (2 + $PlannedGiB) * 1024)
        }
    }
}
function Invoke-Experiment {
    $python="$PSScriptRoot/.local/venv/Scripts/python.exe"
    if (!(Test-Path $python)) { throw 'Run setup.cmd Python first.' }
    Push-Location campaigns
    try {
        & $python @args
        if ($LASTEXITCODE) { throw 'Python failed' }
    } finally { Pop-Location }
}
# Use the same pool for concurrent launchers. Retain any narrower parent mask.
if ($Action -in 'Run','Verify','Solve','Notebook') {
    $process = Get-Process -Id $PID
    $originalAffinity = $process.ProcessorAffinity
    $count = [math]::Max(1,[int][math]::Floor([Environment]::ProcessorCount * 0.30))
    $pool = (1L -shl [math]::Min(62,$count)) - 1
    $mask = $originalAffinity.ToInt64() -band $pool
    if (!$mask) { throw 'Parent affinity excludes the shared research CPU pool.' }
    $process.ProcessorAffinity = [IntPtr]$mask
    foreach ($key in 'OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS','LEAN_NUM_THREADS') {
        $originalThreads[$key] = [Environment]::GetEnvironmentVariable($key)
        [Environment]::SetEnvironmentVariable($key,'1')
    }
}
switch ($Action) {
    { $_ -in 'Awake','AwakeStatus','StopAwake' } {
        & "$PSScriptRoot/research-awake.ps1" -Action $Action -Id $folder -UntilUtc $UntilUtc
    }
    Memory { Get-LabMemory }
    GPU { Get-LabGpu }
    Solve {
        $found = $false
        & ./solve.ps1 -Coefficients $Coefficients -Modulus $Modulus | ForEach-Object {
            $found = $true
            $_
        }
        if (!$found) { 'No solutions' }
    }
    New {
        if ($Source -notmatch '^https://[^\s]+$') { throw 'Provide -Source https://...' }
        $folder = $Id.ToLowerInvariant()
        if ($PSBoundParameters.ContainsKey('Title')) {
            $slug = ($Title.ToLowerInvariant() -replace '[^a-z0-9]+','-').Trim('-')
            if (!$slug) { throw 'Provide a short title containing letters or numbers.' }
            $folder = "$folder-$slug"
        }
        if ($folder.Length -gt 64) { throw 'Shorten the campaign name to 64 characters or fewer.' }
        $key = $Id -replace '^((?:oeis-a|mse-)\d+)-.+$', '$1'
        if ((Get-CampaignFolder $key) -or (Test-Path -LiteralPath "campaigns/$folder")) {
            throw "Campaign already exists for $key."
        }
        $dir = "campaigns/$folder"
        New-Item -ItemType Directory -Path $dir | Out-Null
        @("# $Id","","Source $Source","Recorded $(Get-Date -Format yyyy-MM-dd)","","## Exact statement","","## Status and references","","## Definitions and quantifiers") | Set-Content "$dir/problem.md" -Encoding UTF8
        @('# Research log','','## Attempts and evidence','','## Gaps and failed approaches','','## Next step') | Set-Content "$dir/log.md" -Encoding UTF8
        @("# Resume $Id",'','Read [the statement](problem.md), [research log](log.md) and [queue](queue.md). No session has started.','','## Latest checkpoint') | Set-Content "$dir/resume.md" -Encoding UTF8
        @("# $Id research queue",'','1. Confirm the exact statement and definitions in [problem.md](problem.md).','2. Review previous attempts and identify the first unresolved step.') | Set-Content "$dir/queue.md" -Encoding UTF8
        $utf8 = [System.Text.UTF8Encoding]::new($false)
        [System.IO.File]::WriteAllText("$PSScriptRoot/$dir/check.py", "print('No experiment defined for $Id yet.')`n", $utf8)
        [System.IO.File]::WriteAllText("$PSScriptRoot/$dir/Proof.lean", "import Mathlib`n`n-- $Id. Add the exact statement from problem.md before starting a proof.`n#eval IO.println `"No theorem defined yet.`"`n", $utf8)
        "Created $dir"
    }
    List { Get-ChildItem campaigns -Directory | Select-Object -ExpandProperty Name }
    Run {
        if ($folder -ne 'demo') { Assert-LabMemory }
        if (Test-Path "$dir/check.ps1") { & "./$dir/check.ps1" }
        else { Invoke-Experiment "$folder/check.py" }
    }
    Verify {
        Assert-LabMemory
        $proof=(Resolve-Path "$dir/Proof.lean").Path
        . "$PSScriptRoot/local-lean.ps1"
        Push-Location .local/mathlib
        try {
            lake env lean $proof
            if ($LASTEXITCODE) { throw 'Lean failed' }
        } finally { Pop-Location }
    }
    Notebook {
        Assert-LabMemory
        Invoke-Experiment -m jupyterlab --ip=127.0.0.1 --no-browser
    }
}
} finally {
    foreach ($key in $originalThreads.Keys) {
        [Environment]::SetEnvironmentVariable($key,$originalThreads[$key])
    }
    if ($null -ne $originalAffinity) { $process.ProcessorAffinity = $originalAffinity }
    Pop-Location
}
