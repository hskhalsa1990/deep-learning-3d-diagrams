import 'dart:math';

void main() {
  final x = [1.0, 2.0];
  final w1 = [[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]];
  final w2 = [0.7, 0.8, 0.9];

  var z = 0.0;
  for (var i = 0; i < 3; i++) {
    var h = w1[i][0] * x[0] + w1[i][1] * x[1];
    h = max(0.0, h); // ReLU
    z += w2[i] * h;
  }
  print((1 / (1 + exp(-z))).toStringAsFixed(4));
}
