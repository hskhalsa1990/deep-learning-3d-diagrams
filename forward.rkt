#lang racket
(define (dot a b) (for/sum ([p a] [q b]) (* p q)))

(define x  '(1.0 2.0))
(define w1 '((0.1 0.2) (0.3 0.4) (0.5 0.6)))
(define w2 '(0.7 0.8 0.9))

(define h (for/list ([row w1]) (max 0.0 (dot row x))))   ; ReLU
(define z (dot w2 h))
(printf "~a\n" (real->decimal-string (/ 1.0 (+ 1.0 (exp (- z)))) 4))
