param([Parameter(Mandatory)][string]$Coefficients,
      [Parameter(Mandatory)][ValidateRange(1,2147483647)][int]$Modulus)
$ErrorActionPreference='Stop'
$terms=foreach ($item in $Coefficients.Split(',')) {
    [bigint]::Parse($item.Trim(),[Globalization.CultureInfo]::InvariantCulture)
}
# Highest degree first. Horner evaluation keeps intermediate residues bounded.
for ($x=0; $x -lt $Modulus; $x++) {
    $value=[bigint]0
    foreach ($term in $terms) { $value=($value*$x+$term)%$Modulus }
    if ($value -eq 0) { $x }
}
