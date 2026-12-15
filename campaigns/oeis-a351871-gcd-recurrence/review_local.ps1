param([Parameter(Mandatory=$true)][string]$Question,[int]$Seconds=260)
# Private loopback service to inherit the campaign process affinity. No model pulls.
$ErrorActionPreference='Stop'
(Get-Process -Id $PID).ProcessorAffinity=3
$env:OLLAMA_HOST="127.0.0.1:11489"
$env:OLLAMA_NO_CLOUD='1'
$env:OLLAMA_MODELS=(Resolve-Path "$HOME/.ollama/models").Path
$env:OLLAMA_NUM_PARALLEL='1'
$env:OLLAMA_MAX_LOADED_MODELS='1'
$base='http://'+$env:OLLAMA_HOST
$clock=[Diagnostics.Stopwatch]::StartNew()
$started=Start-Process -FilePath (Get-Command ollama).Source -ArgumentList 'serve' -PassThru -WindowStyle Hidden
try{
    for($i=0;$i -lt 40;$i++){
        if ($started.HasExited){throw 'Local service failed to start'}
        try{$names=Invoke-RestMethod -Uri "$base/api/tags" -TimeoutSec 2;break}
        catch{Start-Sleep -Milliseconds 250}
    }
    if ($started.HasExited -or !($names.models.name -contains 'gpt-oss:20b')){throw "Local tags unavailable. Listed $($names.models.count) models"}
    $body=@{model='gpt-oss:20b';prompt=$Question;stream=$false;think='high';keep_alive=0;options=@{num_ctx=12288;num_thread=1;num_predict=9500;temperature=0}}|ConvertTo-Json -Depth 4
    $r=Invoke-RestMethod -Method Post -Uri "$base/api/generate" -ContentType 'application/json; charset=utf-8' -Body ([Text.Encoding]::UTF8.GetBytes($body)) -TimeoutSec $Seconds
    Write-Output "model $($r.model) high done $($r.done) reason $($r.done_reason) tokens $($r.eval_count) seconds $($clock.Elapsed.TotalSeconds)"
    if(!$r.done -or !$r.response){throw 'No completed answer'}
    Write-Output $r.response
}finally{
    if(!$started.HasExited){$started.Kill();$started.WaitForExit()}
}
