program Forward;
uses Math;
var
  x: array[1..2] of Double = (1.0, 2.0);
  w1: array[1..3, 1..2] of Double = ((0.1, 0.2), (0.3, 0.4), (0.5, 0.6));
  w2: array[1..3] of Double = (0.7, 0.8, 0.9);
  h, z: Double;
  i: Integer;
begin
  z := 0.0;
  for i := 1 to 3 do
  begin
    h := MaxValue([0.0, w1[i,1]*x[1] + w1[i,2]*x[2]]);   { ReLU }
    z := z + w2[i]*h;
  end;
  WriteLn(FormatFloat('0.0000', 1.0 / (1.0 + Exp(-z))));
end.
