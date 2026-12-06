const x: number[] = [1.0, 2.0];
const W1: number[][] = [[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]];
const W2: number[] = [0.7, 0.8, 0.9];

const dot = (row: number[], v: number[]): number =>
  row.reduce((s, w, i) => s + w * (v[i] ?? 0), 0);
const relu = (z: number): number => Math.max(0, z);
const sigmoid = (z: number): number => 1 / (1 + Math.exp(-z));

const h = W1.map(row => relu(dot(row, x)));
console.log(sigmoid(dot(W2, h)).toFixed(4));
