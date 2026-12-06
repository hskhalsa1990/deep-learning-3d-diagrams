let dot a b = List.fold_left2 (fun s x y -> s +. x *. y) 0.0 a b

let () =
  let x  = [1.0; 2.0] in
  let w1 = [[0.1; 0.2]; [0.3; 0.4]; [0.5; 0.6]] in
  let w2 = [0.7; 0.8; 0.9] in
  let h  = List.map (fun row -> Float.max 0.0 (dot row x)) w1 in   (* ReLU *)
  let z  = dot w2 h in
  Printf.printf "%.4f\n" (1.0 /. (1.0 +. exp (-. z)))
