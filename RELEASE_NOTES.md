# Release 3.0.0

## Summary
- 21 diagrams (new: Diffusion U-Net, Seq2Seq, Transformer decoder), each with PNG and GIF.
- Interactive viewer: zoom (buttons and mouse wheel), reset, full-screen mode, and tap to move between diagrams on phones.
- Chapter explanation pages cover chapters 2 to 18, linked to notebooks and diagrams.
- Python package 3.0.0, MIT license.

## Breaking changes
- `docs/scenes.json` now has 21 scenes. Code that assumed a fixed count must be updated.

## Verification (what was run)
- Python: 55 tests passing, measured coverage about 98 percent (`make coverage`).
- All 21 diagrams generate as PNG and GIF (`make check`).
- Viewer in headless Chromium: tabs, tap, zoom, full screen, no runtime errors.
- Runnable language examples (`make examples`): see the list in the section below.
- Solidity: algorithm verified by `solidity/emulate.py`; the contract is NOT compiled.
- Not run: most language examples (no compilers in the build environment).

## GitHub release notes (paste into the release page)
Version 3.0.0 adds three diagrams (Diffusion U-Net, Seq2Seq, Transformer decoder), a more usable
viewer with zoom, full screen and tap navigation, and chapter pages for every notebook from 2 to 18.
Note the breaking change in `docs/scenes.json` (21 scenes now).

# Release 2.2.1

## Verification status (what has and has not been run)

Verified by running:
- Python package: 49 tests, coverage 98.1 percent.
- All 18 diagrams generated as PNG and GIF.
- Viewer in headless Chromium: loads, switches tabs, drags, no errors.
- Runnable examples (`make examples`): C, C++, Python NumPy, JavaScript, Perl, Bash, POSIX sh, AWK, bc, SQL (SQLite), TypeScript, x86-64 Assembly (full network).
- Solidity: the integer algorithm is verified by `solidity/emulate.py` (gives 0.9405). The contract itself is NOT compiled.

Written but NOT run (no compiler in the release environment):
- COBOL, Haskell, Kotlin, Swift, Dart, Scala, Fortran, Go, Rust, Java, C#, Ruby, R, Julia, Groovy, Lisp, Lua, MATLAB, Objective-C, PHP, PowerShell, Prolog, VB, F#, Elixir, Erlang, and the extra languages (Ada, Clojure, D, Nim, Zig, OCaml, Pascal, Racket, Scheme, Tcl, Crystal, Raku, Gleam).
- Python Keras and PyTorch examples (need TensorFlow or PyTorch).

Run `make examples` on a machine with the toolchains to confirm the rest.

# Release 2.2.0

- 18 diagrams (new: Variational autoencoder, Multi-head attention).
- Full assembly forward pass, verified.
- Per-chapter explanation pages in `docs/chapters/`.
- Cleanup: unused imports removed.

# Release 2.1.0

- 16 diagrams (new: Mixture of Experts, CLIP, Graph neural network).
- Measured coverage 97.9 percent with `make coverage`.
- Solidity forward pass now includes sigmoid, verified through a Python emulator.
- Not yet compiled: the Solidity contract. Assembly still has only a dot-product building block.

# Release 2.0.0

## Highlights
- 13 diagrams with PNG and GIF output, including ResNet, ViT and Word2Vec.
- Chapter guide linking notebooks for chapters 2 to 18 to matching diagrams.
- ML pipeline with pandas, scikit-learn and a NumPy deep network.
- Code examples in 42 languages, with a runner that verifies the output.
- Strict TypeScript viewer, CLI, Docker image, and CI with lint, tests and coverage.

## Install
    pip install -e ".[dev]"
    dl3d-generate --gif

## Verify
    make test        # Python tests
    make check       # every diagram has a PNG and GIF
    make examples    # runs language examples whose toolchains are installed

## Known limits
- Code examples: most languages are written but not executed in the release environment.
  `make examples` shows which ones have been run.
- Coverage is enforced at 60 percent in CI; the exact figure depends on your run.
- License: MIT. Original notebooks are MIT, copyright François Chollet.
