#include <cmath>
#include <cstdio>

int main() {
    const double x[2] = {1.0, 2.0};
    const double W1[3][2] = {{0.1, 0.2}, {0.3, 0.4}, {0.5, 0.6}};
    const double W2[3] = {0.7, 0.8, 0.9};

    double h[3];
    for (int i = 0; i < 3; ++i) {
        double z = W1[i][0] * x[0] + W1[i][1] * x[1];
        h[i] = z > 0 ? z : 0.0;          // ReLU
    }
    double z = 0.0;
    for (int i = 0; i < 3; ++i) z += W2[i] * h[i];
    double y = 1.0 / (1.0 + std::exp(-z));  // sigmoid
    std::printf("%.4f\n", y);
    return 0;
}
