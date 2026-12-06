x = [1.0, 2.0]
w1 = [[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]]
w2 = [0.7, 0.8, 0.9]

dot = fn row, v -> Enum.zip(row, v) |> Enum.reduce(0.0, fn {a, b}, s -> s + a * b end) end

h = Enum.map(w1, fn row -> max(0.0, dot.(row, x)) end)   # ReLU
z = dot.(w2, h)
IO.puts(:erlang.float_to_binary(1 / (1 + :math.exp(-z)), decimals: 4))
