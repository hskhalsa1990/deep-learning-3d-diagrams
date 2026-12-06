import kotlin.math.exp
import kotlin.math.max

fun dot(a: DoubleArray, b: DoubleArray): Double = a.indices.sumOf { a[it] * b[it] }

fun main() {
    val x = doubleArrayOf(1.0, 2.0)
    val w1 = arrayOf(doubleArrayOf(0.1, 0.2), doubleArrayOf(0.3, 0.4), doubleArrayOf(0.5, 0.6))
    val w2 = doubleArrayOf(0.7, 0.8, 0.9)
    val h = DoubleArray(3) { max(0.0, dot(w1[it], x)) }   // ReLU
    val z = dot(w2, h)
    println(String.format("%.4f", 1 / (1 + exp(-z))))
}
