x  <- c(1.0, 2.0)
W1 <- matrix(c(0.1, 0.3, 0.5, 0.2, 0.4, 0.6), nrow = 3, byrow = FALSE)
W2 <- c(0.7, 0.8, 0.9)

h <- pmax(0, W1 %*% x)                 # ReLU hidden layer
y <- 1 / (1 + exp(-sum(W2 * h)))       # sigmoid output
cat(sprintf("%.4f\n", y))
