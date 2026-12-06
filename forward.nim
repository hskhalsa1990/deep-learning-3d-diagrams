import math, strformat

proc dot(a, b: openArray[float]): float =
  for i in 0 ..< a.len: result += a[i] * b[i]

let x  = [1.0, 2.0]
let w1 = [[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]]
let w2 = [0.7, 0.8, 0.9]

var h: seq[float]
for row in w1: h.add max(0.0, dot(row, x))   # ReLU
echo &"{1.0 / (1.0 + exp(-dot(w2, h))):.4f}"
