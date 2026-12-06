public class Forward {
    public static void main(String[] args) {
        double[] x = {1.0, 2.0};
        double[][] w1 = {{0.1, 0.2}, {0.3, 0.4}, {0.5, 0.6}};
        double[] w2 = {0.7, 0.8, 0.9};

        double[] h = new double[3];
        for (int i = 0; i < 3; i++) {
            double z = w1[i][0] * x[0] + w1[i][1] * x[1];
            h[i] = Math.max(0, z);                 // ReLU
        }
        double z = 0;
        for (int i = 0; i < 3; i++) z += w2[i] * h[i];
        double y = 1.0 / (1.0 + Math.exp(-z));     // sigmoid
        System.out.printf("%.4f%n", y);
    }
}
