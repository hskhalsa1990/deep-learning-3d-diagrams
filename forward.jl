x  = [1.0, 2.0]
W1 = [0.1 0.2; 0.3 0.4; 0.5 0.6]
W2 = [0.7, 0.8, 0.9]

h = max.(0, W1 * x)                    # ReLU hidden layer
y = 1 / (1 + exp(-sum(W2 .* h)))       # sigmoid output
println(round(y, digits = 4))
