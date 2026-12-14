param(
    [Parameter(Mandatory,Position=0)]
    [ValidateSet('New','List','Run','Verify','Notebook','Ask','Benchmark','Index','Solve')]$Action,
    [Parameter(Position=1)][ValidatePattern('^[a-z0-9][a-z0-9-]{0,63}$')][string]$Id='demo',
    [string]$Source,[string]$Prompt,[switch]$Docker,[string]$Coefficients,[int]$Modulus,
    [ValidateSet('qwen3:8b','qwen3:14b')][string]$Model='qwen3:8b'
)
$ErrorActionPreference='Stop'
Push-Location $PSScriptRoot
try {
$dir="problems/$Id"
function Invoke-LabContainer {
    docker compose run --rm @args
    if ($LASTEXITCODE) { throw 'Container check failed.' }
}
function Invoke-LocalMath($tag,$question) {
    $body=@{model=$tag;prompt=$question;stream=$false;think=$false;options=@{num_ctx=8192;num_predict=1024;temperature=0}} | ConvertTo-Json -Depth 4
    $timer=[Diagnostics.Stopwatch]::StartNew()
    $r=Invoke-RestMethod -Method Post -Uri 'http://127.0.0.1:11434/api/generate' -ContentType 'application/json; charset=utf-8' -Body ([Text.Encoding]::UTF8.GetBytes($body)) -TimeoutSec 600
    if (!$r.done -or !$r.response) { throw 'No completed response' }
    [pscustomobject]@{model=$tag;seconds=[math]::Round($timer.Elapsed.TotalSeconds,2);tokens=$r.eval_count;reason=$r.done_reason;answer=$r.response.Trim()}
}
function Invoke-Experiment {
    $python="$PSScriptRoot/.local/venv/Scripts/python.exe"
    if (!(Test-Path $python)) { throw 'Run setup.cmd Build first.' }
    Push-Location problems
    try {
        & $python @args
        if ($LASTEXITCODE) { throw 'Python failed' }
    } finally { Pop-Location }
}
switch ($Action) {
    Solve {
        $roots=@(& ./solve.ps1 -Coefficients $Coefficients -Modulus $Modulus)
        if ($roots.Count) { $roots } else { 'No solutions' }
    }
    New {
        if ($Source -notmatch '^https://[^\s]+$') { throw 'Provide -Source https://...' }
        if (Test-Path $dir) { throw 'Problem already exists.' }
        New-Item -ItemType Directory -Path $dir | Out-Null
        @("# $Id","","Source $Source","Recorded $(Get-Date -Format yyyy-MM-dd)","","## Exact statement","","## Status and references","","## Definitions and quantifiers") | Set-Content "$dir/problem.md" -Encoding UTF8
        @('# Research log','','## Attempts and evidence','','## Gaps and failed approaches','','## Next step') | Set-Content "$dir/log.md" -Encoding UTF8
        "Created $dir"
    }
    List { Get-ChildItem problems -Directory | Select-Object -ExpandProperty Name }
    Run {
        if ($Docker) { Invoke-LabContainer compute -python "$Id/check.py" }
        elseif (Test-Path "$dir/check.ps1") { & "./$dir/check.ps1" }
        else { Invoke-Experiment "$Id/check.py" }
    }
    Verify {
        if ($Docker) { Invoke-LabContainer lean "/work/$Id/Proof.lean" }
        else {
            $proof=(Resolve-Path "$dir/Proof.lean").Path
            . "$PSScriptRoot/local-lean.ps1"
            Push-Location .local/mathlib
            try {
                lake env lean $proof
                if ($LASTEXITCODE) { throw 'Lean failed' }
            } finally { Pop-Location }
        }
    }
    Notebook {
        if ($Docker) { Invoke-LabContainer --service-ports compute -python -m jupyterlab --ip=0.0.0.0 --port=8888 --no-browser }
        else { Invoke-Experiment -m jupyterlab --ip=127.0.0.1 --no-browser }
    }
    Index {
        if ($Docker) { Invoke-LabContainer compute -python index.py }
        else { Invoke-Experiment index.py }
    }
    Ask {
        if (!$Prompt) { throw 'Provide -Prompt' }
        Invoke-LocalMath $Model $Prompt
    }
    Benchmark {
        $results=foreach ($tag in 'qwen3:8b','qwen3:14b') {
            $result=Invoke-LocalMath $tag 'Return only the integer remainder of 2^100 modulo 17.'
            $correct = $result.answer -eq '16' -or $result.answer -match '\\boxed\{16\}\s*\$*\s*$'
            $result | Add-Member -NotePropertyName correct -NotePropertyValue $correct -PassThru
        }
        New-Item -Force -ItemType Directory .local | Out-Null
        $results | Export-Csv .local/benchmark.csv -NoTypeInformation
        $results
    }
}

} finally { Pop-Location }

