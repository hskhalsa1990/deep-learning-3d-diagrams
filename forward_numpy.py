import numpy as np

x = np.array([1.0, 2.0])
W1 = np.array([[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]])
b1 = np.zeros(3)
W2 = np.array([[0.7, 0.8, 0.9]])
b2 = np.zeros(1)

h = np.maximum(0, W1 @ x + b1)                    # ReLU hidden layer
y = 1 / (1 + np.exp(-(W2 @ h + b2)))              # sigmoid output
print(round(float(y[0]), 4))
