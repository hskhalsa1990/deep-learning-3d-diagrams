let x = [| 1.0; 2.0 |]
let w1 = [| [| 0.1; 0.2 |]; [| 0.3; 0.4 |]; [| 0.5; 0.6 |] |]
let w2 = [| 0.7; 0.8; 0.9 |]

let dot (row: float[]) (v: float[]) = Array.fold2 (fun s a b -> s + a * b) 0.0 row v
let h = w1 |> Array.map (fun row -> max 0.0 (dot row x))   // ReLU
let z = dot w2 h
printfn "%.4f" (1.0 / (1.0 + exp (-z)))
