$x  = @(1.0, 2.0)
$w1 = @(@(0.1, 0.2), @(0.3, 0.4), @(0.5, 0.6))
$w2 = @(0.7, 0.8, 0.9)

function Dot($a, $b) {
    $s = 0.0
    for ($i = 0; $i -lt $a.Count; $i++) { $s += $a[$i] * $b[$i] }
    return $s
}

$h = @()
foreach ($row in $w1) { $h += [Math]::Max(0.0, (Dot $row $x)) }   # ReLU
$z = Dot $w2 $h
'{0:N4}' -f (1 / (1 + [Math]::Exp(-$z))) | Write-Output
