object Forward {
  def dot(a: Array[Double], b: Array[Double]): Double = a.zip(b).map { case (p, q) => p * q }.sum

  def main(args: Array[String]): Unit = {
    val x  = Array(1.0, 2.0)
    val w1 = Array(Array(0.1, 0.2), Array(0.3, 0.4), Array(0.5, 0.6))
    val w2 = Array(0.7, 0.8, 0.9)
    val h  = w1.map(row => math.max(0.0, dot(row, x)))   // ReLU
    val z  = dot(w2, h)
    println(f"${1 / (1 + math.exp(-z))}%.4f")
  }
}
