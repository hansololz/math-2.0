param([int]$Low=0,[int]$High=10000,[int]$Threads=8)
$ErrorActionPreference='Stop'
$par=New-Object System.CodeDom.Compiler.CompilerParameters
$par.CompilerOptions='/optimize+'
$par.GenerateInMemory=$true
[void]$par.ReferencedAssemblies.Add('System.dll')
[void]$par.ReferencedAssemblies.Add('System.Core.dll')
Add-Type -TypeDefinition (Get-Content "$PSScriptRoot\TailWindows.cs" -Raw) -CompilerParameters $par
[TailWindows]::Check("$PSScriptRoot\todo.txt")

