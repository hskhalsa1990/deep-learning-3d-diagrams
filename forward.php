<?php
$x  = [1.0, 2.0];
$w1 = [[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]];
$w2 = [0.7, 0.8, 0.9];

$dot = fn($a, $b) => array_sum(array_map(fn($p, $q) => $p * $q, $a, $b));
$h = array_map(fn($row) => max(0.0, $dot($row, $x)), $w1);   // ReLU
$z = $dot($w2, $h);
printf("%.4f\n", 1 / (1 + exp(-$z)));
