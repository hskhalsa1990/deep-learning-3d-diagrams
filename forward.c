#include <math.h>
#include <stdio.h>

int main(void) {
    const double x[2] = {1.0, 2.0};
    const double W1[3][2] = {{0.1, 0.2}, {0.3, 0.4}, {0.5, 0.6}};
    const double W2[3] = {0.7, 0.8, 0.9};

    double z = 0.0;
    for (int i = 0; i < 3; i++) {
        double h = W1[i][0] * x[0] + W1[i][1] * x[1];
        h = h > 0 ? h : 0.0;          /* ReLU */
        z += W2[i] * h;
    }
    printf("%.4f\n", 1.0 / (1.0 + exp(-z)));   /* sigmoid, link with -lm */
    return 0;
}
