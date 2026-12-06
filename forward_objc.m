#import <Foundation/Foundation.h>

static double dot(const double *a, const double *b, int n) {
    double s = 0; for (int i = 0; i < n; i++) s += a[i] * b[i]; return s;
}

int main(void) {
    @autoreleasepool {
        double x[2] = {1.0, 2.0};
        double w1[3][2] = {{0.1, 0.2}, {0.3, 0.4}, {0.5, 0.6}};
        double w2[3] = {0.7, 0.8, 0.9};
        double z = 0;
        for (int i = 0; i < 3; i++) {
            double h = fmax(0.0, dot(w1[i], x, 2));    // ReLU
            z += w2[i] * h;
        }
        printf("%.4f\n", 1.0 / (1.0 + exp(-z)));
    }
    return 0;
}
