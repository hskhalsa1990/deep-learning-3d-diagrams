sub dot(@a, @b) { [+] @a Z* @b }

my @x  = 1.0, 2.0;
my @w1 = [0.1, 0.2], [0.3, 0.4], [0.5, 0.6];
my @w2 = 0.7, 0.8, 0.9;

my @h = @w1.map({ max(0.0, dot($_, @x)) });   # ReLU
my $z = dot(@w2, @h);
printf "%.4f\n", 1 / (1 + exp(-$z));
