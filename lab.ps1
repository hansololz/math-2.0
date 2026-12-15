param(
    [Parameter(Mandatory,Position=0)]
    [ValidateSet('New','List','Run','Verify','Notebook','Ask','Benchmark','Solve','Awake','AwakeStatus','StopAwake')]$Action,
    [Parameter(Position=1)][ValidatePattern('^[a-z0-9][a-z0-9-]{0,63}$')][string]$Id='demo',
    [string]$Source,[string]$Prompt,[string]$Coefficients,[int]$Modulus,
    [ValidateSet('gpt-oss:20b')][string]$Model='gpt-oss:20b',
    [ValidateSet('low','medium','high')][string]$Effort='medium',
    [string]$UntilUtc
)
$ErrorActionPreference='Stop'
Push-Location $PSScriptRoot
try {
$dir="campaigns/$Id"
function Invoke-LocalMath($tag,$question) {
    $body=@{model=$tag;prompt=$question;stream=$false;think=$Effort;options=@{num_ctx=8192;num_predict=4096;temperature=0}} | ConvertTo-Json -Depth 4
    $timer=[Diagnostics.Stopwatch]::StartNew()
    $r=Invoke-RestMethod -Method Post -Uri 'http://127.0.0.1:11434/api/generate' -ContentType 'application/json; charset=utf-8' -Body ([Text.Encoding]::UTF8.GetBytes($body)) -TimeoutSec 600
    if (!$r.done -or !$r.response) { throw 'No completed response' }
    [pscustomobject]@{model=$tag;seconds=[math]::Round($timer.Elapsed.TotalSeconds,2);tokens=$r.eval_count;reason=$r.done_reason;answer=$r.response.Trim()}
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
        & "$PSScriptRoot/research-awake.ps1" -Action $Action -Id $Id -UntilUtc $UntilUtc
    }
    Solve {
        $roots=@(& ./solve.ps1 -Coefficients $Coefficients -Modulus $Modulus)
        if ($roots.Count) { $roots } else { 'No solutions' }
    }
    New {
        if ($Source -notmatch '^https://[^\s]+$') { throw 'Provide -Source https://...' }
        if (Test-Path -LiteralPath $dir) { throw 'Campaign already exists.' }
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
        if (Test-Path "$dir/check.ps1") { & "./$dir/check.ps1" }
        else { Invoke-Experiment "$Id/check.py" }
    }
    Verify {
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
