with Ada.Text_IO;   use Ada.Text_IO;
with Ada.Numerics.Elementary_Functions; use Ada.Numerics.Elementary_Functions;

procedure Forward is
   type Vec is array (1 .. 2) of Float;
   type Mat is array (1 .. 3, 1 .. 2) of Float;
   type Vec3 is array (1 .. 3) of Float;
   X  : constant Vec  := (1.0, 2.0);
   W1 : constant Mat  := ((0.1, 0.2), (0.3, 0.4), (0.5, 0.6));
   W2 : constant Vec3 := (0.7, 0.8, 0.9);
   Z  : Float := 0.0;
   H  : Float;
begin
   for I in 1 .. 3 loop
      H := W1 (I, 1) * X (1) + W1 (I, 2) * X (2);
      if H < 0.0 then H := 0.0; end if;   -- ReLU
      Z := Z + W2 (I) * H;
   end loop;
   Put_Line (Float'Image (1.0 / (1.0 + Exp (-Z))));
end Forward;
