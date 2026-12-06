"""Python emulation of Forward.sol, using the same integer steps.

Solidity integer division truncates toward zero; tdiv reproduces that.
Run: python emulate.py   (prints 0.9405)
"""
from __future__ import annotations

S = 1_000_000


def tdiv(a: int, b: int) -> int:
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b >= 0) else -q


def exp_pos(x: int) -> int:
    total, term = S, S
    for n in range(1, 41):
        term = tdiv(tdiv(term * x, n), S)
        if term == 0:
            break
        total += term
    return total


def sigmoid(z: int) -> int:
    if z >= 0:
        ez = exp_pos(z)
        return tdiv(S * ez, S + ez)
    return tdiv(S * S, S + exp_pos(-z))


def run() -> int:
    x = [S, 2 * S]
    w1 = [[100_000, 200_000], [300_000, 400_000], [500_000, 600_000]]
    w2 = [700_000, 800_000, 900_000]
    z = 0
    for row, w in zip(w1, w2):
        h = tdiv(row[0] * x[0] + row[1] * x[1], S)
        h = h if h > 0 else 0          # ReLU
        z += tdiv(w * h, S)
    return sigmoid(z)


if __name__ == "__main__":
    print(f"{round(run() / S, 4):.4f}")
