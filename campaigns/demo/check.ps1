$roots=@(& "$PSScriptRoot/../../solve.ps1" -Coefficients '1,1,0' -Modulus 2)
if (($roots -join ',') -ne '0,1') { throw 'Missing parity class' }
foreach ($n in 0..999) {
    if (($n*($n+1))%2) { throw "Counterexample at $n" }
}
'Passed 1000 cases and both residues modulo 2 (PowerShell).'
