$ErrorActionPreference='Stop'
$par=New-Object System.CodeDom.Compiler.CompilerParameters
$par.CompilerOptions='/optimize+'
$par.GenerateInMemory=$true
[void]$par.ReferencedAssemblies.Add('System.dll')
[void]$par.ReferencedAssemblies.Add('System.Core.dll')
Add-Type -TypeDefinition (Get-Content "$PSScriptRoot\AuditMarks.cs" -Raw) -CompilerParameters $par
[AuditMarks]::Run()

