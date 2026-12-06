(define (dot a b) (apply + (map * a b)))

(define x  '(1.0 2.0))
(define w1 '((0.1 0.2) (0.3 0.4) (0.5 0.6)))
(define w2 '(0.7 0.8 0.9))

(define h (map (lambda (row) (max 0.0 (dot row x))) w1))   ; ReLU
(define z (dot w2 h))
(display (/ (round (* 10000 (/ 1.0 (+ 1.0 (exp (- z)))))) 10000.0))
(newline)
