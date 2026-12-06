fn main() {
    let x = [1.0_f64, 2.0];
    let w1 = [[0.1_f64, 0.2], [0.3, 0.4], [0.5, 0.6]];
    let w2 = [0.7_f64, 0.8, 0.9];

    let mut h = [0.0_f64; 3];
    for i in 0..3 {
        let z = w1[i][0] * x[0] + w1[i][1] * x[1];
        h[i] = z.max(0.0); // ReLU
    }
    let z: f64 = (0..3).map(|i| w2[i] * h[i]).sum();
    let y = 1.0 / (1.0 + (-z).exp()); // sigmoid
    println!("{:.4}", y);
}
