param([int]$Size=6,[int]$Edges=96,[int]$Rounds=25,[int]$VertexCount=25,[int]$Loss=26,[int]$Flags=1)
$ErrorActionPreference="Stop"
[Diagnostics.Process]::GetCurrentProcess().ProcessorAffinity=15
if($Flags -band 64){
    $env:PATH="$env:LOCALAPPDATA\Programs\Ollama\lib\ollama\cuda_v13;$env:PATH"
}
$src=Get-Content -Raw -Encoding utf8 -LiteralPath "$PSScriptRoot\Counts.cs"
$src += [Environment]::NewLine + (Get-Content -Raw -Encoding utf8 -LiteralPath "$PSScriptRoot\Exact.cs")
$env:E23_Out=$PSScriptRoot
$options=New-Object System.CodeDom.Compiler.CompilerParameters
$options.CompilerOptions='/optimize'
$options.GenerateInMemory=$true
[void]$options.ReferencedAssemblies.Add('System.Numerics.dll')
[void]$options.ReferencedAssemblies.Add('System.dll')
[void]$options.ReferencedAssemblies.Add('System.Core.dll')
Add-Type -TypeDefinition $src -CompilerParameters $options
[TFGraphTrial]::Run($Size,$Edges,$Rounds,$VertexCount,$Loss,$Flags)
