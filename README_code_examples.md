# Code examples in 40 languages

Each example computes the same tiny network with the same fixed weights, so the
results can be compared across languages.

Network: 2 inputs -> 3 hidden units (ReLU) -> 1 output (sigmoid)

- input x = [1.0, 2.0]
- W1 (3x2) = [[0.1,0.2],[0.3,0.4],[0.5,0.6]], b1 = 0
- W2 (1x3) = [[0.7,0.8,0.9]], b2 = 0
- **expected output: 0.9405**

Status key: **tested** = run in this project and output checked.
**written** = follows the language's standard syntax, not yet executed here.
**display** = HTML/CSS cannot compute, so these show the layout only.
**partial** = a building block, not the full network.

| Language | File | Status |
|---|---|---|
| Assembly (x86-64) | `forward.s` + `harness_forward.c` | tested: full network (uses libm exp) |
| Assembly (building block) | `dot2.s` + `harness.c` | tested: dot product, returns 0.5 |
| Bash | `forward_bash.sh` | tested (arithmetic via awk) |
| C | `forward.c` | tested |
| C# | `Forward.cs` | written |
| C++ | `forward.cpp` | tested |
| COBOL | `FORWARD.cob` | written (GnuCOBOL) |
| CSS | `network.css` | display |
| Dart | `forward.dart` | written |
| Elixir | `forward.exs` | written |
| Erlang | `forward.erl` | written |
| F# | `Forward.fsx` | written |
| Fortran | `forward.f90` | written |
| Go | `forward.go` | written |
| Groovy | `Forward.groovy` | written |
| Haskell | `Forward.hs` | written |
| HTML | `network.html` | display |
| Java | `Forward.java` | written |
| JavaScript | `forward.js` | tested |
| Julia | `forward.jl` | written |
| Kotlin | `Forward.kt` | written |
| Lisp (Common Lisp) | `forward.lisp` | written |
| Lua | `forward.lua` | written |
| MATLAB | `forward_matlab.m` | written (also runs in GNU Octave) |
| Objective-C | `forward_objc.m` | written |
| Perl | `forward_perl.pl` | tested |
| PHP | `forward.php` | written |
| PowerShell | `Forward.ps1` | written |
| Prolog | `forward_prolog.pl` | written (SWI-Prolog) |
| Python (NumPy) | `forward_numpy.py` | tested |
| Python (Keras) | `forward_keras.py` | written (needs TensorFlow) |
| Python (PyTorch) | `forward_pytorch.py` | written (needs PyTorch) |
| R | `forward.R` | written |
| Ruby | `forward.rb` | written |
| Rust | `forward.rs` | written |
| Scala | `Forward.scala` | written |
| Shell (POSIX sh) | `forward_shell.sh` | tested |
| Solidity | `Forward.sol` | written; fixed point, returns z = 27600 (2.76 at scale 1e4), no sigmoid |
| SQL (SQLite) | `forward.sql` | tested (needs an `exp` function registered) |
| Swift | `Forward.swift` | written |
| TypeScript | `forward.ts` | tested |
| Visual Basic | `Forward.vb` | written |

### Extra languages (beyond the list of 40)

| Language | File | Status |
|---|---|---|
| AWK | `forward.awk` | tested |
| bc | `forward.bc` | tested (`bc -l`) |
| Ada | `forward.adb` | written |
| Clojure | `forward.clj` | written |
| D | `forward.d` | written |
| Nim | `forward.nim` | written |
| Zig | `forward.zig` | written |
| OCaml | `forward.ml` | written |
| Pascal | `forward.pas` | written (Free Pascal) |
| Racket | `forward.rkt` | written |
| Scheme | `forward.scm` | written |
| Tcl | `forward.tcl` | written |
| Crystal | `forward.cr` | written |
| Raku | `forward.raku` | written |
| Gleam | `forward.gleam` | written |

## Notes

- The languages marked "written" were written but not run,
  because their compilers are not in this environment.
- Running `make test` does not cover these files. Run the examples for your
  language and confirm the output is 0.9405.
- Assembly now has the full network (`forward.s`), tested with `make examples`.
- Solidity has the full forward pass with sigmoid (`Forward.sol`). Its
  algorithm is verified by `emulate.py`; the contract itself is not compiled here.
