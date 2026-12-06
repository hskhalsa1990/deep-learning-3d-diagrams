program forward
  implicit none
  real(8) :: x(2), w1(3,2), w2(3), h(3), z
  integer :: i
  x  = [1.0d0, 2.0d0]
  w1 = reshape([0.1d0, 0.3d0, 0.5d0, 0.2d0, 0.4d0, 0.6d0], [3, 2])
  w2 = [0.7d0, 0.8d0, 0.9d0]
  z = 0.0d0
  do i = 1, 3
     h(i) = max(0.0d0, w1(i,1)*x(1) + w1(i,2)*x(2))   ! ReLU
     z = z + w2(i)*h(i)
  end do
  print '(F6.4)', 1.0d0 / (1.0d0 + exp(-z))
end program forward
