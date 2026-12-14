param([ValidateSet('Check','Install','Build','Python','Extras','Lean','Models','Test','Offline','Local')]$Stage='Check')
$ErrorActionPreference='Stop'
. "$PSScriptRoot/local-lean.ps1"
Push-Location $PSScriptRoot
function Invoke-Step {
    param($Program)
    & $Program @args
    if ($LASTEXITCODE) { throw "$Program failed ($LASTEXITCODE)" }
}
function Initialize-LabPython {
    if (!(Test-Path .local/venv/Scripts/python.exe)) {
        Invoke-Step python -m venv .local/venv
    }
}
try {
    switch ($Stage) {
        Check {
            foreach ($name in 'winget','git','python','elan','lake','ollama','nvidia-smi') {
                $tool=Get-Command $name -ErrorAction SilentlyContinue
                if ($tool) { "$name  $($tool.Source)" } else { "$name  missing from PATH" }
            }
        }
        Offline {
            & ./lab.ps1 Run demo
            if ((@(& ./solve.ps1 '1,0,-1' 8) -join ',') -ne '1,3,5,7') { throw 'Quadratic failed' }
            if (@(& ./solve.ps1 '1,0,1' 3).Count) { throw 'Unexpected root' }
            if ((@(& ./solve.ps1 '100000000000000000000000001,-1' 2) -join ',') -ne '1') { throw 'Large integer failed' }
            'Offline solver tests passed.'
        }
        Local {
            & ./setup.ps1 Offline
            Initialize-LabPython
        }
        Install {
            & ./setup.ps1 Offline
            if (!(Get-Command winget -ErrorAction SilentlyContinue)) {
                throw 'Install Microsoft App Installer from https://apps.microsoft.com/detail/9nblggh4nns1 and reopen PowerShell.'
            }
            foreach ($pair in @{'git'='Git.Git';'python'='Python.Python.3.15';'elan'='Lean.Elan';'ollama'='Ollama.Ollama'}.GetEnumerator()) {
                $tool=Get-Command $pair.Key -ErrorAction SilentlyContinue
                if (!$tool -or $tool.Source -like '*WindowsApps*python.exe') {
                    Invoke-Step winget install --id $pair.Value --exact --source winget
                }
            }
            'Reopen PowerShell and run .\setup.cmd Build'
        }
        Build {
            $failed = @()
            foreach ($part in 'Python','Lean') {
                try { & ./setup.ps1 $part }
                catch {
                    Write-Warning "$part setup failed. $($_.Exception.Message)"
                    $failed += $part
                }
            }
            if ($failed.Count) { throw "Failed setup stages: $($failed -join ', ')" }
        }
        Python {
            Initialize-LabPython
            $python='./.local/venv/Scripts/python.exe'
            Invoke-Step $python -m pip install z3-solver
            Invoke-Step $python -c 'import z3'
            Invoke-Step $python problems/demo/check.py
        }
        Extras {
            Initialize-LabPython
            $python='./.local/venv/Scripts/python.exe'
            Invoke-Step $python -m pip install sympy jupyterlab
            Invoke-Step $python -c 'import sympy,jupyterlab'
        }
        Lean {
            $elanBin = Join-Path $HOME '.elan\bin'
            if (!(Get-Command elan -ErrorAction SilentlyContinue)) {
                if (!(Test-Path "$elanBin\elan.exe")) {
                    $init = Join-Path $env:LOCALAPPDATA 'Microsoft\WinGet\Packages\Lean.Elan_Microsoft.Winget.Source_8wekyb3d8bbwe\elan-init.exe'
                    if (Test-Path $init) {
                        Invoke-Step $init -y --default-toolchain none
                    }
                }
                if (Test-Path "$elanBin\elan.exe") { $env:Path="$elanBin;$env:Path" }
            }
            if (!(Get-Command elan -ErrorAction SilentlyContinue)) {
                throw 'Elan is missing. Install Lean.Elan and reopen PowerShell.'
            }
            if (!(Test-Path .local/mathlib)) {
                Invoke-Step git clone --depth 1 --branch v4.36.0 https://github.com/leanprover-community/mathlib4.git .local/mathlib
            }
            Push-Location .local/mathlib
            try {
                Invoke-Step elan toolchain install (Get-Content lean-toolchain)
                Invoke-Step lake exe cache get
            } finally { Pop-Location }
            & ./lab.ps1 Verify demo
        }
        Models {
            foreach ($model in 'qwen3:8b','qwen3:14b') { Invoke-Step ollama pull $model }
        }
        Test {
            & ./setup.ps1 Offline
            Invoke-Step ./.local/venv/Scripts/python.exe -m pip check
            Invoke-Step ./.local/venv/Scripts/python.exe -c 'import z3'
            Invoke-Step ./.local/venv/Scripts/python.exe problems/demo/check.py
            & ./lab.ps1 Verify demo
            $results=& ./lab.ps1 Benchmark
            $results
            if ($results.correct -contains $false) { throw 'Model arithmetic failed' }
        }
    }
} finally { Pop-Location }
