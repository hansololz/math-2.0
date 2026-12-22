$ErrorActionPreference='Stop'
$parameters=@{}
foreach($paramName in @('Size','Edges','Rounds','VertexCount','Loss','Flags')) {
    $value=[Environment]::GetEnvironmentVariable("E23_$paramName")
    if ($value) {$parameters[$paramName]=[int]$value}
}
& "$PSScriptRoot/screen.ps1" @parameters
