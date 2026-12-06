#include <stdio.h>
double forward(const double *x, const double *w1, const double *w2);

int main(void) {
    const double x[2]  = {1.0, 2.0};
    const double w1[6] = {0.1, 0.2, 0.3, 0.4, 0.5, 0.6};   /* 3x2, row-major */
    const double w2[3] = {0.7, 0.8, 0.9};
    printf("%.4f\n", forward(x, w1, w2));
    return 0;
}
