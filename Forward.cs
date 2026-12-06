using System;

class Forward
{
    static void Main()
    {
        double[] x = { 1.0, 2.0 };
        double[,] w1 = { { 0.1, 0.2 }, { 0.3, 0.4 }, { 0.5, 0.6 } };
        double[] w2 = { 0.7, 0.8, 0.9 };

        double[] h = new double[3];
        for (int i = 0; i < 3; i++)
        {
            double z = w1[i, 0] * x[0] + w1[i, 1] * x[1];
            h[i] = Math.Max(0, z); // ReLU
        }
        double s = 0;
        for (int i = 0; i < 3; i++) s += w2[i] * h[i];
        double y = 1.0 / (1.0 + Math.Exp(-s)); // sigmoid
        Console.WriteLine(Math.Round(y, 4).ToString("F4"));
    }
}
