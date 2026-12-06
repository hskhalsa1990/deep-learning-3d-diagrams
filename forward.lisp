(defun dot (a b) (loop for x in a for y in b sum (* x y)))
(defun relu (z) (max 0.0d0 z))

(let* ((x  '(1.0d0 2.0d0))
       (w1 '((0.1d0 0.2d0) (0.3d0 0.4d0) (0.5d0 0.6d0)))
       (w2 '(0.7d0 0.8d0 0.9d0))
       (h  (mapcar (lambda (row) (relu (dot row x))) w1))
       (z  (dot w2 h)))
  (format t "~,4F~%" (/ 1 (+ 1 (exp (- z))))))
