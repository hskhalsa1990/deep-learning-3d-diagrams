#!/usr/bin/env perl
use strict;
use warnings;

my @x  = (1.0, 2.0);
my @W1 = ([0.1, 0.2], [0.3, 0.4], [0.5, 0.6]);
my @W2 = (0.7, 0.8, 0.9);

my $z = 0;
for my $i (0 .. 2) {
    my $h = $W1[$i][0] * $x[0] + $W1[$i][1] * $x[1];
    $h = 0 if $h < 0;                 # ReLU
    $z += $W2[$i] * $h;
}
printf("%.4f\n", 1 / (1 + exp(-$z)));
