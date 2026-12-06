def dot(a : Array(Float64), b : Array(Float64)) : Float64
  a.zip(b).sum { |p| p[0] * p[1] }
end

x  = [1.0, 2.0]
w1 = [[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]]
w2 = [0.7, 0.8, 0.9]

h = w1.map { |row| Math.max(0.0, dot(row, x)) }   # ReLU
z = dot(w2, h)
puts "%.4f" % (1.0 / (1.0 + Math.exp(-z)))
