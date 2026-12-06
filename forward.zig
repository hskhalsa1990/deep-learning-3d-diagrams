const std = @import("std");

pub fn main() !void {
    const x = [_]f64{ 1.0, 2.0 };
    const w1 = [3][2]f64{ .{ 0.1, 0.2 }, .{ 0.3, 0.4 }, .{ 0.5, 0.6 } };
    const w2 = [_]f64{ 0.7, 0.8, 0.9 };

    var z: f64 = 0.0;
    for (w1, 0..) |row, i| {
        const h = @max(0.0, row[0] * x[0] + row[1] * x[1]);   // ReLU
        z += w2[i] * h;
    }
    const y = 1.0 / (1.0 + @exp(-z));
    const stdout = std.io.getStdOut().writer();
    try stdout.print("{d:.4}\n", .{y});
}
