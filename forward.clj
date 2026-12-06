(defn dot [a b] (reduce + (map * a b)))

(let [x  [1.0 2.0]
      w1 [[0.1 0.2] [0.3 0.4] [0.5 0.6]]
      w2 [0.7 0.8 0.9]
      h  (mapv #(max 0.0 (dot % x)) w1)     ; ReLU
      z  (dot w2 h)]
  (println (format "%.4f" (/ 1.0 (+ 1.0 (Math/exp (- z)))))))
