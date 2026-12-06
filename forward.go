package main

import (
	"fmt"
	"math"
)

func main() {
	x := []float64{1.0, 2.0}
	w1 := [][]float64{{0.1, 0.2}, {0.3, 0.4}, {0.5, 0.6}}
	w2 := []float64{0.7, 0.8, 0.9}

	h := make([]float64, 3)
	for i := range w1 {
		z := w1[i][0]*x[0] + w1[i][1]*x[1]
		h[i] = math.Max(0, z) // ReLU
	}
	z := 0.0
	for i := range h {
		z += w2[i] * h[i]
	}
	y := 1.0 / (1.0 + math.Exp(-z)) // sigmoid
	fmt.Printf("%.4f\n", y)
}
