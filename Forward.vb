Module Forward
    Function Dot(a As Double(), b As Double()) As Double
        Dim s As Double = 0
        For i As Integer = 0 To a.Length - 1
            s += a(i) * b(i)
        Next
        Return s
    End Function

    Sub Main()
        Dim x As Double() = {1.0, 2.0}
        Dim w1 As Double()() = {New Double() {0.1, 0.2}, New Double() {0.3, 0.4}, New Double() {0.5, 0.6}}
        Dim w2 As Double() = {0.7, 0.8, 0.9}
        Dim h(2) As Double
        For i As Integer = 0 To 2
            h(i) = Math.Max(0.0, Dot(w1(i), x))   ' ReLU
        Next
        Dim z As Double = Dot(w2, h)
        Console.WriteLine((1 / (1 + Math.Exp(-z))).ToString("F4"))
    End Sub
End Module
