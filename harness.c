#include <stdio.h>
double dot2(const double *x, const double *w);
int main(void) {
    double x[2] = {1.0, 2.0}, w[2] = {0.1, 0.2};
    printf("%.4f\n", dot2(x, w));   /* expected 0.5000 */
    return 0;
}
