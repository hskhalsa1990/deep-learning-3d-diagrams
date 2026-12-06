-- Forward pass as SQL (SQLite). exp() is registered by the runner, see run.py.
WITH
x(j, v)      AS (VALUES (1, 1.0), (2, 2.0)),
w1(i, j, w)  AS (VALUES (1,1,0.1),(1,2,0.2),(2,1,0.3),(2,2,0.4),(3,1,0.5),(3,2,0.6)),
w2(i, w)     AS (VALUES (1,0.7),(2,0.8),(3,0.9)),
h(i, v)      AS (
  SELECT w1.i, MAX(0.0, SUM(w1.w * x.v))      -- ReLU hidden layer
  FROM w1 JOIN x ON x.j = w1.j
  GROUP BY w1.i
),
z(v)         AS (SELECT SUM(w2.w * h.v) FROM w2 JOIN h ON h.i = w2.i)
SELECT ROUND(1.0 / (1.0 + exp(-z.v)), 4) AS y FROM z;
