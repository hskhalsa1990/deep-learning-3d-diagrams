// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

/// Fixed-point forward pass with sigmoid. Scale S = 1e6 (so 1.0 == 1_000_000).
/// Integer maths only; division truncates toward zero, as in Solidity.
/// The same algorithm is emulated in Python in solidity/emulate.py and tested there.
contract Forward {
    int256 public constant S = 1_000_000;

    /// e^x for x >= 0, scaled by S. Taylor series with 40 terms.
    function expPos(int256 x) public pure returns (int256) {
        int256 total = S;
        int256 term = S;
        for (uint256 n = 1; n <= 40; n++) {
            term = (term * x) / (int256(n) * S);
            if (term == 0) break;
            total += term;
        }
        return total;
    }

    /// sigmoid(z) = 1 / (1 + e^-z), scaled by S.
    function sigmoid(int256 z) public pure returns (int256) {
        if (z >= 0) {
            int256 ez = expPos(z);
            return (S * ez) / (S + ez);
        }
        int256 e = expPos(-z);
        return (S * S) / (S + e);
    }

    /// Runs the network from the examples and returns the output scaled by S (940475 = 0.940475).
    function run() external pure returns (int256) {
        int256[2] memory x = [S, 2 * S];
        int256[2][3] memory w1 = [
            [int256(100000), int256(200000)],
            [int256(300000), int256(400000)],
            [int256(500000), int256(600000)]
        ];
        int256[3] memory w2 = [int256(700000), int256(800000), int256(900000)];

        int256 z = 0;
        for (uint256 i = 0; i < 3; i++) {
            int256 h = (w1[i][0] * x[0] + w1[i][1] * x[1]) / S;   // hidden pre-activation
            if (h < 0) h = 0;                                      // ReLU
            z += (w2[i] * h) / S;
        }
        return sigmoid(z);
    }
}
