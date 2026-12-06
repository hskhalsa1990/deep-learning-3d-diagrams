import Foundation

func dot(_ a: [Double], _ b: [Double]) -> Double {
    zip(a, b).reduce(0) { $0 + $1.0 * $1.1 }
}

let x  = [1.0, 2.0]
let w1 = [[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]]
let w2 = [0.7, 0.8, 0.9]

let h = w1.map { max(0.0, dot($0, x)) }   // ReLU
let z = dot(w2, h)
print(String(format: "%.4f", 1 / (1 + exp(-z))))
