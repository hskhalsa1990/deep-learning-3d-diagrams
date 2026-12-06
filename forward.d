import std.stdio;
import std.math : exp, fmax;

double dot(const double[] a, const double[] b) {
    double s = 0;
    foreach (i, v; a) s += v * b[i];
    return s;
}

void main() {
    immutable x = [1.0, 2.0];
    immutable w1 = [[0.1, 0.2], [0.3, 0.4], [0.5, 0.6]];
    immutable w2 = [0.7, 0.8, 0.9];
    double[] h;
    foreach (row; w1) h ~= fmax(0.0, dot(row, x));   // ReLU
    writefln("%.4f", 1.0 / (1.0 + exp(-dot(w2, h))));
}
