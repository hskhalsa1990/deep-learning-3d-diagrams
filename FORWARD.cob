       IDENTIFICATION DIVISION.
       PROGRAM-ID. FORWARD.
       DATA DIVISION.
       WORKING-STORAGE SECTION.
       01 X1 PIC S9V9(4) VALUE 1.0.
       01 X2 PIC S9V9(4) VALUE 2.0.
       01 W1.
          05 W1-ROW OCCURS 3 TIMES.
             10 W1-A PIC S9V9(4).
             10 W1-B PIC S9V9(4).
       01 W2 OCCURS 3 TIMES PIC S9V9(4).
       01 H PIC S9(4)V9(6) OCCURS 3 TIMES.
       01 Z PIC S9(4)V9(6) VALUE 0.
       01 I PIC 9.
       01 Y PIC 9V9(4).
       PROCEDURE DIVISION.
           MOVE 0.1 TO W1-A(1)  MOVE 0.2 TO W1-B(1)
           MOVE 0.3 TO W1-A(2)  MOVE 0.4 TO W1-B(2)
           MOVE 0.5 TO W1-A(3)  MOVE 0.6 TO W1-B(3)
           MOVE 0.7 TO W2(1)  MOVE 0.8 TO W2(2)  MOVE 0.9 TO W2(3)
           PERFORM VARYING I FROM 1 BY 1 UNTIL I > 3
              COMPUTE H(I) = W1-A(I) * X1 + W1-B(I) * X2
              IF H(I) < 0 MOVE 0 TO H(I) END-IF
              COMPUTE Z = Z + W2(I) * H(I)
           END-PERFORM
           COMPUTE Y = 1 / (1 + FUNCTION EXP(-Z))
           DISPLAY Y
           STOP RUN.
