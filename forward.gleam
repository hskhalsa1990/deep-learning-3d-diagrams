import gleam/io
import gleam/float
import gleam/list

fn dot(a: List(Float), b: List(Float)) -> Float {
  list.zip(a, b)
  |> list.fold(0.0, fn(acc, p) { acc +. { p.0 *. p.1 } })
}

pub fn main() {
  let x = [1.0, 2.0]
  let w1 = [[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]]
  let w2 = [0.7, 0.8, 0.9]
  let h = list.map(w1, fn(row) { float.max(0.0, dot(row, x)) })   // ReLU
  let z = dot(w2, h)
  let y = 1.0 /. { 1.0 +. exp_neg(z) }
  io.println(float.to_string(float.round(y *. 10000.0) /. 10000.0))
}

@external(erlang, "math", "exp")
fn exp_neg(z: Float) -> Float
