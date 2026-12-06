def x  = [1.0, 2.0]
def w1 = [[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]]
def w2 = [0.7, 0.8, 0.9]

def dot = { row, v -> [row, v].transpose().sum { a, b -> a * b } }
def h = w1.collect { row -> Math.max(0.0d, dot(row, x)) }   // ReLU
def z = dot(w2, h)
println String.format('%.4f', 1 / (1 + Math.exp(-z)))
