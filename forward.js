const x = [1.0, 2.0];
const W1 = [[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]];
const b1 = [0, 0, 0];
const W2 = [0.7, 0.8, 0.9];
const b2 = 0;

const dot = (row, v) => row.reduce((s, w, i) => s + w * v[i], 0);
const relu = z => Math.max(0, z);
const sigmoid = z => 1 / (1 + Math.exp(-z));

const h = W1.map((row, i) => relu(dot(row, x) + b1[i]));
const y = sigmoid(dot(W2, h) + b2);
console.log(Number(y.toFixed(4)));
