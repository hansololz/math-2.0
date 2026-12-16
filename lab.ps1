param(
    [Parameter(Mandatory,Position=0)]
    [ValidateSet('New','List','Run','Verify','Notebook','Ask','Benchmark','Solve','Memory','Awake','AwakeStatus','StopAwake')]$Action,
    [Parameter(Position=1)][ValidatePattern('^[a-z0-9][a-z0-9-]{0,63}$')][string]$Id='demo',
    [string]$Source,[string]$Prompt,[string]$Coefficients,[int]$Modulus,
    [ValidateSet('gpt-oss:20b')][string]$Model='gpt-oss:20b',
    [ValidateSet('low','medium','high')][string]$Effort='medium',
    [string]$UntilUtc,
    [string]$Title
)
$ErrorActionPreference='Stop'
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
    # Leave room for the installed 13 GB model plus its context and runtime.
    $model = 16GB
    [pscustomobject]@{
        AvailableRamGiB = [math]::Round($ram / 1GB, 2)
        CommitHeadroomGiB = [math]::Round($commit / 1GB, 2)
        WorkerReady = ($ram -ge 6GB -and $commit -ge 8GB)
        ModelReady = ($ram -ge (6GB + $model) -and $commit -ge (8GB + $model))
    }
}
function Assert-LabMemory([switch]$ForModel) {
    $state = Get-LabMemory
    if (!$state.WorkerReady -or ($ForModel -and !$state.ModelReady)) {
        $need = if ($ForModel) { '22 GiB RAM and 24 GiB commit' } else { '6 GiB RAM and 8 GiB commit' }
        throw "Deferred $Action. Available RAM $($state.AvailableRamGiB) GiB, commit headroom $($state.CommitHeadroomGiB) GiB. Need $need free. Retry after other jobs finish."
    }
}
function Invoke-LocalMath($tag,$question) {
    $gate = [Threading.Mutex]::new($false, 'Local\MathLab-Ollama')
    $owned = $false
    try {
        try { $owned = $gate.WaitOne(0) }
        catch [Threading.AbandonedMutexException] { $owned = $true }
        if (!$owned) { throw 'Another lab Ollama request is running. Retry after it finishes.' }
        Assert-LabMemory -ForModel
        $body=@{model=$tag;prompt=$question;stream=$false;think=$Effort;keep_alive=0;options=@{num_ctx=8192;num_predict=4096;temperature=0}} | ConvertTo-Json -Depth 4
        $timer=[Diagnostics.Stopwatch]::StartNew()
        $r=Invoke-RestMethod -Method Post -Uri 'http://127.0.0.1:11434/api/generate' -ContentType 'application/json; charset=utf-8' -Body ([Text.Encoding]::UTF8.GetBytes($body)) -TimeoutSec 600
        if (!$r.done -or !$r.response) { throw 'No completed response' }
        [pscustomobject]@{model=$tag;seconds=[math]::Round($timer.Elapsed.TotalSeconds,2);tokens=$r.eval_count;reason=$r.done_reason;answer=$r.response.Trim()}
    } finally {
        if ($owned) { $gate.ReleaseMutex() }
        $gate.Dispose()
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
switch ($Action) {
    { $_ -in 'Awake','AwakeStatus','StopAwake' } {
        & "$PSScriptRoot/research-awake.ps1" -Action $Action -Id $folder -UntilUtc $UntilUtc
    }
    Memory { Get-LabMemory }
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
        Invoke-Experiment -m jupyterlab --ip=127.0.0.1 --no-browser
    }
    Ask {
        if (!$Prompt) { throw 'Provide -Prompt' }
        Invoke-LocalMath $Model $Prompt
    }
    Benchmark {
        $result=Invoke-LocalMath $Model 'Return only the integer remainder of 2^100 modulo 17.'
        $correct = $result.answer -eq '16' -or $result.answer -match '\\boxed\{16\}\s*\$*\s*$'
        $result | Add-Member -NotePropertyName correct -NotePropertyValue $correct
        New-Item -Force -ItemType Directory .local | Out-Null
        $result | Export-Csv .local/benchmark.csv -NoTypeInformation
        $result
    }
}

} finally { Pop-Location }
