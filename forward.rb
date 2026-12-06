x  = [1.0, 2.0]
w1 = [[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]]
w2 = [0.7, 0.8, 0.9]

dot = ->(row, v) { row.zip(v).sum { |a, b| a * b } }
h = w1.map { |row| [0, dot.call(row, x)].max }        # ReLU
y = 1 / (1 + Math.exp(-dot.call(w2, h)))             # sigmoid
puts format("%.4f", y)
