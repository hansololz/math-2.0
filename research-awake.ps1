param(
    [ValidateSet('Awake','AwakeStatus','StopAwake','Hold')][string]$Action,
    [ValidatePattern('^[a-z0-9][a-z0-9-]{0,63}$')][string]$Id,
    [string]$UntilUtc
)
$ErrorActionPreference = 'Stop'
# The worker owns this event only while its system power request is active.
$name = 'Local\MathResearch.Awake.' + $Id.ToLowerInvariant()
function Test-ResearchAwake([switch]$RequestStop) {
    $signal = $null
    if (![Threading.EventWaitHandle]::TryOpenExisting($name, [ref]$signal)) { return $false }
    try {
        if ($RequestStop) { [void]$signal.Set() }
        return $true
    } finally { $signal.Dispose() }
}

if ($Action -eq 'AwakeStatus') {
    if (Test-ResearchAwake) { "Active for $Id" } else { "Inactive for $Id" }
    return
}
if ($Action -eq 'StopAwake') {
    for ($i=0; $i -lt 50; $i++) {
        if (!(Test-ResearchAwake -RequestStop)) { "Inactive for $Id"; return }
        Start-Sleep -Milliseconds 100
    }
    throw "Timed out waiting for $Id to release the sleep request."
}

try {
    $deadline = [DateTimeOffset]::ParseExact($UntilUtc, "yyyy-MM-dd'T'HH:mm:ss'Z'",
        [Globalization.CultureInfo]::InvariantCulture, [Globalization.DateTimeStyles]::AssumeUniversal)
} catch { throw 'Use -UntilUtc with a UTC deadline in yyyy-MM-ddTHH:mm:ssZ format.' }
if ($deadline -le [DateTimeOffset]::UtcNow) { throw 'The research deadline has passed.' }
if ($Action -eq 'Awake') {
    if (Test-ResearchAwake) { throw "Already active for $Id. Use StopAwake before changing the deadline." }
    $worker = Start-Process -FilePath "$PSHOME\powershell.exe" -WindowStyle Hidden -PassThru -ArgumentList @(
        '-NoProfile','-NonInteractive','-ExecutionPolicy','Bypass','-File',('"' + $PSCommandPath + '"'),
        '-Action','Hold','-Id',$Id,'-UntilUtc',$UntilUtc
    )
    for ($i=0; $i -lt 100; $i++) {
        if ($worker.HasExited) { break }
        if (Test-ResearchAwake) { "Active for $Id until $UntilUtc (PID $($worker.Id))"; return }
        Start-Sleep -Milliseconds 100
    }
    throw "Could not confirm the Windows sleep request for $Id."
}

# Keep one thread alive across lab commands. Never request the display or away mode.
Add-Type -TypeDefinition @'
using System.Runtime.InteropServices;
public static class ResearchPower {
    [DllImport("kernel32.dll")]
    public static extern uint SetThreadExecutionState(uint flags);
    public const uint Continuous = 0x80000000, SystemRequired = 1;
}
'@
$continuous = [ResearchPower]::Continuous
$flags = $continuous -bor [ResearchPower]::SystemRequired
if (![ResearchPower]::SetThreadExecutionState($flags)) { throw 'Windows rejected the sleep request.' }
try {
    # The API returns the previous flags. Confirm the first call took effect.
    if (([ResearchPower]::SetThreadExecutionState($flags) -band $flags) -ne $flags) {
        throw 'Windows did not retain the sleep request.'
    }
    $created = $false
    $stop = [Threading.EventWaitHandle]::new($false, 'ManualReset', $name, [ref]$created)
    if (!$created) { throw 'Another worker is already active.' }
    while (($remaining = ($deadline - [DateTimeOffset]::UtcNow).TotalMilliseconds) -gt 0) {
        if ($stop.WaitOne([int][Math]::Min(30000.0, [Math]::Ceiling($remaining)))) { break }
    }
} finally {
    [void][ResearchPower]::SetThreadExecutionState($continuous)
    if ($stop) { $stop.Dispose() }
}
