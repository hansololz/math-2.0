[CmdletBinding()]
param([ValidateSet('Check','Install','Build','Models','Test')][string]$Stage='Check')
$ErrorActionPreference='Stop'
Push-Location $PSScriptRoot
try {
function Invoke-Checked {
    param([string]$Program,[string[]]$Arguments)
    & $Program @Arguments
    if ($LASTEXITCODE -ne 0) { throw "$Program $Arguments failed ($LASTEXITCODE)" }
}
switch ($Stage) {
    Check {
        foreach ($name in 'winget','git','docker','ollama','wsl','nvidia-smi') {
            $tool=Get-Command $name -ErrorAction SilentlyContinue
            if ($tool) { "$name  $($tool.Source)" } else { "$name  missing from PATH" }
        }
        if (Get-Command wsl -ErrorAction SilentlyContinue) { wsl --status }
        if (Get-Command docker -ErrorAction SilentlyContinue) { docker info --format '{{.ServerVersion}}' }
    }
    Install {
        if (!(Get-Command winget -ErrorAction SilentlyContinue)) { throw 'Install or update App Installer from Microsoft Store and reopen PowerShell.' }
        wsl --status *> $null
        if ($LASTEXITCODE) {
            Invoke-Checked wsl @('--install','--no-distribution')
            Write-Warning 'Restart Windows and run Install again.'
            return
        }
        Invoke-Checked wsl @('--update')
        foreach ($id in 'Git.Git','Docker.DockerDesktop','Ollama.Ollama') {
            Invoke-Checked winget @('install','--id',$id,'--exact','--source','winget')
        }
        'Open Docker Desktop and Ollama, then reopen PowerShell.'
    }
    Build {
        if (!(Test-Path .git)) { Invoke-Checked git @('init','-b','main') }
        Invoke-Checked docker @('compose','config','--quiet')
        Invoke-Checked docker @('compose','build','--pull')
        Invoke-Checked docker @('compose','run','--rm','--no-deps','compute')
        Invoke-Checked docker @('compose','run','--rm','--no-deps','lean')
    }
    Models {
        foreach ($model in 'qwen3:8b','qwen3:14b') { Invoke-Checked ollama @('pull',$model) }
        Invoke-Checked ollama @('list')
    }
    Test {
        Invoke-Checked docker @('compose','run','--rm','compute')
        Invoke-Checked docker @('compose','run','--rm','lean')
        & ./lab.ps1 Benchmark
    }
}

} finally { Pop-Location }
