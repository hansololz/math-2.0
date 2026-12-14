# Use the installed user toolchain in this launcher process only.
if (!$env:ELAN_HOME -and (Test-Path "$HOME\.elan\bin\elan.exe")) {
    $env:ELAN_HOME = Join-Path $HOME '.elan'
}
if ($env:ELAN_HOME -and !(Get-Command lake -ErrorAction SilentlyContinue)) {
    $binDir = Join-Path $env:ELAN_HOME 'bin'
    if (Test-Path "$binDir\lake.exe") { $env:Path = "$binDir;$env:Path" }
}
