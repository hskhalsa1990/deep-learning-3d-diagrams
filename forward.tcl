proc dot {a b} {
    set s 0.0
    foreach x $a y $b { set s [expr {$s + $x * $y}] }
    return $s
}

set x  {1.0 2.0}
set w1 {{0.1 0.2} {0.3 0.4} {0.5 0.6}}
set w2 {0.7 0.8 0.9}

set h {}
foreach row $w1 { lappend h [expr {max(0.0, [dot $row $x])}] }   ;# ReLU
set z [dot $w2 $h]
puts [format "%.4f" [expr {1.0 / (1.0 + exp(-$z))}]]
